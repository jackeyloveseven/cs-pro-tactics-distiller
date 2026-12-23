"""Remote DuckDB + Hugging Face Parquet fetcher for CounterStrike-25K."""

from __future__ import annotations

import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import duckdb

from .config import DATASET_REPO_ID

STATE_COLUMNS = (
    "round_idx",
    "tick",
    "player_id",
    "team_num",
    "player_alive",
    "last_place_name",
    "pos_x",
    "pos_y",
    "pos_z",
    "balance",
    "has_bomb",
)

EVENT_COLUMNS = (
    "round_idx",
    "tick",
    "event",
    "site",
    "winner",
    "reason",
    "attacker_x",
    "attacker_y",
    "player_x",
    "player_y",
)


@dataclass(frozen=True)
class RemoteBackend:
    """Remote filesystem configuration for DuckDB Parquet reads."""

    scheme: str  # "https" or "hf"
    base_url: str
    ext_dir: str = ".cache/duckdb_ext"


def _setup_httpfs(con: duckdb.DuckDBPyConnection, ext_dir: str) -> None:
    p = Path(ext_dir).resolve()
    p.mkdir(parents=True, exist_ok=True)
    con.execute(f"SET extension_directory='{p.as_posix()}'; INSTALL httpfs; LOAD httpfs;")


def detect_backend() -> RemoteBackend:
    """Prefer DuckDB httpfs (direct resolve/main, no HF API rate limits); fall back to HfFileSystem."""
    con = duckdb.connect()
    try:
        ext_dir = str(Path(".cache/duckdb_ext").resolve())
        _setup_httpfs(con, ext_dir)
        https_base = f"https://huggingface.co/datasets/{DATASET_REPO_ID}/resolve/main"
        con.execute(f"SELECT 1 FROM read_parquet('{https_base}/metadata/matches.parquet') LIMIT 1").fetchone()
        return RemoteBackend(scheme="https", base_url=https_base, ext_dir=ext_dir)
    except Exception:
        from huggingface_hub import HfFileSystem

        con.register_filesystem(HfFileSystem(block_size=128 * 1024))
        hf_base = f"hf://datasets/{DATASET_REPO_ID}"
        con.execute(f"SELECT 1 FROM read_parquet('{hf_base}/metadata/matches.parquet') LIMIT 1").fetchone()
        return RemoteBackend(scheme="hf", base_url=hf_base)
    finally:
        con.close()


def _new_connection(backend: RemoteBackend) -> duckdb.DuckDBPyConnection:
    con = duckdb.connect()
    if backend.scheme == "https":
        _setup_httpfs(con, backend.ext_dir)
    else:
        from huggingface_hub import HfFileSystem

        con.register_filesystem(HfFileSystem(block_size=128 * 1024))
    return con


def load_manifest(release: str = "1k", backend: RemoteBackend | None = None) -> dict[str, list[dict[str, Any]]]:
    """Load match manifest grouped by map name."""
    backend = backend or detect_backend()
    con = _new_connection(backend)
    try:
        meta_p = f"{backend.base_url}/metadata/matches.parquet"
        rel_p = f"{backend.base_url}/releases/{release}/matches.parquet"
        rows = con.execute(
            f"""
            SELECT m.map, m.match_id, m.num_rounds, r.split
            FROM read_parquet('{meta_p}') m
            JOIN read_parquet('{rel_p}') r USING (match_id)
            ORDER BY m.map, r.split, m.match_id
            """
        ).fetchall()
    finally:
        con.close()

    by_map: dict[str, list[dict[str, Any]]] = {}
    for map_name, match_id, num_rounds, split in rows:
        by_map.setdefault(map_name, []).append(
            {"match_id": match_id, "num_rounds": int(num_rounds), "split": split}
        )
    return by_map


def _fetch_one_events(map_name: str, match_id: str, backend: RemoteBackend) -> dict[str, Any]:
    ev_path = f"{backend.base_url}/labels/map={map_name}/match={match_id}/events.parquet"
    ev_cols = ", ".join(EVENT_COLUMNS)
    last_exc: Exception | None = None
    for attempt in range(3):
        con = _new_connection(backend)
        try:
            # Single remote read per match
            con.execute(f"CREATE TEMP TABLE ev AS SELECT {ev_cols} FROM read_parquet('{ev_path}')")

            freezes = con.execute(
                """
                SELECT round_idx, MIN(tick) AS freeze_tick
                FROM ev
                WHERE event = 'round_freeze_end' AND round_idx IS NOT NULL
                GROUP BY 1
                ORDER BY 1
                """
            ).fetchall()

            plants = con.execute(
                """
                WITH round_freezes AS (
                    SELECT round_idx, MIN(tick) AS freeze_tick
                    FROM ev
                    WHERE event = 'round_freeze_end' AND round_idx IS NOT NULL
                    GROUP BY 1
                )
                SELECT e.round_idx, e.site, (e.tick - f.freeze_tick) / 64.0 AS plant_sec
                FROM ev e
                JOIN round_freezes f USING (round_idx)
                WHERE e.event = 'bomb_planted' AND e.tick >= f.freeze_tick
                QUALIFY ROW_NUMBER() OVER (PARTITION BY e.round_idx ORDER BY e.tick) = 1
                """
            ).fetchall()

            first_bloods = con.execute(
                """
                WITH round_freezes AS (
                    SELECT round_idx, MIN(tick) AS freeze_tick
                    FROM ev
                    WHERE event = 'round_freeze_end' AND round_idx IS NOT NULL
                    GROUP BY 1
                )
                SELECT
                    e.round_idx,
                    (e.tick - f.freeze_tick) / 64.0 AS fb_sec,
                    e.attacker_x, e.attacker_y, e.player_x, e.player_y
                FROM ev e
                JOIN round_freezes f USING (round_idx)
                WHERE e.event = 'player_death' AND e.tick >= f.freeze_tick
                QUALIFY ROW_NUMBER() OVER (PARTITION BY e.round_idx ORDER BY e.tick) = 1
                """
            ).fetchall()

            round_ends = con.execute(
                """
                SELECT round_idx, winner, reason
                FROM ev
                WHERE event = 'round_end' AND round_idx IS NOT NULL AND reason IS NOT NULL
                QUALIFY ROW_NUMBER() OVER (PARTITION BY round_idx ORDER BY tick DESC) = 1
                """
            ).fetchall()

            utils = con.execute(
                """
                SELECT event, COUNT(*) AS cnt
                FROM ev
                WHERE event IN ('smokegrenade_detonate', 'inferno_startburn', 'flashbang_detonate', 'hegrenade_detonate')
                GROUP BY 1
                """
            ).fetchall()

            return {
                "match_id": match_id,
                "freeze_ticks": {int(r): int(t) for r, t in freezes},
                "plants": [
                    {"round_idx": int(r), "site": site, "plant_sec": float(ps)}
                    for r, site, ps in plants
                ],
                "first_bloods": [
                    {
                        "round_idx": int(r),
                        "fb_sec": float(fbs),
                        "attacker_xy": (float(ax), float(ay)) if ax is not None and ay is not None else None,
                        "victim_xy": (float(vx), float(vy)) if vx is not None and vy is not None else None,
                    }
                    for r, fbs, ax, ay, vx, vy in first_bloods
                ],
                "round_ends": [
                    {"round_idx": int(r), "winner": str(w), "reason": str(rs)}
                    for r, w, rs in round_ends
                ],
                "utility_counts": {str(ev): int(cnt) for ev, cnt in utils},
            }
        except Exception as exc:
            last_exc = exc
            time.sleep(1.5 * (attempt + 1))
        finally:
            con.close()
    raise RuntimeError(f"Failed events query for {map_name}/{match_id}: {last_exc}")


def _fetch_one_states(
    map_name: str,
    match_id: str,
    freeze_ticks: dict[int, int],
    backend: RemoteBackend,
) -> dict[str, Any]:
    if not freeze_ticks:
        return {"match_id": match_id, "economies": [], "snapshots": []}

    st_path = f"{backend.base_url}/labels/map={map_name}/match={match_id}/states.parquet"
    cols = ", ".join(STATE_COLUMNS)
    freeze_rows = [(r, t) for r, t in freeze_ticks.items()]
    last_exc: Exception | None = None
    for attempt in range(3):
        con = _new_connection(backend)
        try:
            con.execute("CREATE TEMP TABLE round_freezes (round_idx INT, freeze_tick BIGINT)")
            con.executemany("INSERT INTO round_freezes VALUES (?, ?)", freeze_rows)

            # Single filtered read from states.parquet covering t=+1s, +15s, +30s windows
            con.execute(
                f"""
                CREATE TEMP TABLE st_win AS
                WITH targets AS (
                    SELECT round_idx, 1 AS sec, freeze_tick + 64 AS target_tick FROM round_freezes
                    UNION ALL
                    SELECT round_idx, 15 AS sec, freeze_tick + 960 AS target_tick FROM round_freezes
                    UNION ALL
                    SELECT round_idx, 30 AS sec, freeze_tick + 1920 AS target_tick FROM round_freezes
                )
                SELECT
                    t.sec,
                    t.target_tick,
                    s.round_idx,
                    s.tick,
                    s.player_id,
                    s.team_num,
                    s.player_alive,
                    COALESCE(s.last_place_name, '') AS last_place_name,
                    s.pos_x,
                    s.pos_y,
                    s.pos_z,
                    s.balance,
                    COALESCE(s.has_bomb, FALSE) AS has_bomb
                FROM (SELECT {cols} FROM read_parquet('{st_path}')) s
                JOIN targets t ON s.round_idx = t.round_idx
                WHERE s.team_num IN (2, 3)
                  AND s.tick BETWEEN t.target_tick - 4 AND t.target_tick + 4
                """
            )

            econ_rows = con.execute(
                """
                WITH start_snap AS (
                    SELECT round_idx, player_id, team_num, balance
                    FROM st_win
                    WHERE sec = 1
                    QUALIFY ROW_NUMBER() OVER (
                        PARTITION BY round_idx, player_id
                        ORDER BY ABS(tick - target_tick)
                    ) = 1
                )
                SELECT round_idx, team_num, AVG(balance) AS avg_bal
                FROM start_snap
                GROUP BY 1, 2
                """
            ).fetchall()

            snap_rows = con.execute(
                """
                SELECT
                    sec,
                    round_idx,
                    player_id,
                    team_num,
                    last_place_name,
                    pos_x,
                    pos_y,
                    pos_z,
                    has_bomb
                FROM st_win
                WHERE sec IN (15, 30) AND player_alive = TRUE
                QUALIFY ROW_NUMBER() OVER (
                    PARTITION BY sec, round_idx, player_id
                    ORDER BY ABS(tick - target_tick)
                ) = 1
                """
            ).fetchall()

            return {
                "match_id": match_id,
                "economies": [
                    {"round_idx": int(r), "team_num": int(tm), "avg_balance": float(bal or 0.0)}
                    for r, tm, bal in econ_rows
                ],
                "snapshots": [
                    {
                        "sec": int(sec),
                        "round_idx": int(r),
                        "player_id": int(pid),
                        "team_num": int(tm),
                        "place": str(pl),
                        "pos": (float(x), float(y), float(z)),
                        "has_bomb": bool(hb),
                    }
                    for sec, r, pid, tm, pl, x, y, z, hb in snap_rows
                ],
            }
        except Exception as exc:
            last_exc = exc
            time.sleep(1.5 * (attempt + 1))
        finally:
            con.close()
    raise RuntimeError(f"Failed states query for {map_name}/{match_id}: {last_exc}")


def fetch_map_data(
    map_name: str,
    matches: list[dict[str, Any]],
    *,
    events_limit: int = 0,
    states_limit: int = 10,
    workers: int = 6,
    backend: RemoteBackend | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Fetch events (all or limited) and states (sampled matches) for one map."""
    backend = backend or detect_backend()
    ev_matches = matches if events_limit <= 0 else matches[:events_limit]
    ev_ids = [m["match_id"] for m in ev_matches]

    events_records: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        futs = {pool.submit(_fetch_one_events, map_name, mid, backend): mid for mid in ev_ids}
        for fut in as_completed(futs):
            events_records.append(fut.result())

    events_by_id = {r["match_id"]: r for r in events_records}
    st_matches = matches if states_limit <= 0 else matches[:states_limit]
    st_ids = [m["match_id"] for m in st_matches if m["match_id"] in events_by_id]

    states_records: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=max(1, min(workers, len(st_ids) or 1))) as pool:
        futs = {
            pool.submit(_fetch_one_states, map_name, mid, events_by_id[mid]["freeze_ticks"], backend): mid
            for mid in st_ids
        }
        for fut in as_completed(futs):
            states_records.append(fut.result())

    return events_records, states_records
