"""Unit tests for cs_pro_tactics_distiller."""

from __future__ import annotations

from pathlib import Path

from cs_pro_tactics_distiller.analyzer import distill_map, kmeans_variants, normalize_weights_to_100
from cs_pro_tactics_distiller.config import BASE_ANCHORS, CT_PLAYBOOK_KEYS, T_PLAYBOOK_KEYS
from cs_pro_tactics_distiller.exporter import export_bot_tactics_cfg, export_markdown_reports
from cs_pro_tactics_distiller.validation import validate_map_result


def test_normalize_weights_exact_sum_and_floor():
    for raw in (
        [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        [100.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6],
        [1.0] * 10,
        [10.0, 20.0, 30.0, 15.0, 5.0, 2.0, 8.0, 3.0, 4.0, 3.0],
    ):
        out = normalize_weights_to_100(raw, floor=3)
        assert sum(out) == 100
        assert all(w >= 3 for w in out)


def test_kmeans_variants_bounds_and_determinism():
    base = BASE_ANCHORS["de_mirage"]["t_mid"]
    bx, by, bz = base
    pts = (
        [(bx + 150.0, by + 40.0, bz) for _ in range(30)]
        + [(bx - 160.0, by - 50.0, bz + 5.0) for _ in range(25)]
    )
    c1 = kmeans_variants(pts, base, seed=42)
    c2 = kmeans_variants(pts, base, seed=42)
    assert c1 == c2
    assert len(c1) == 2
    for item in c1:
        px, py, pz = item["pos"]
        assert ((px - bx) ** 2 + (py - by) ** 2) ** 0.5 <= 450.0
        assert abs(pz - bz) <= 96.0


def test_distill_export_and_validate(tmp_path: Path):
    base = BASE_ANCHORS["de_mirage"]
    events_rec = [
        {
            "match_id": "m1",
            "freeze_ticks": {0: 1000, 1: 5000, 2: 9000},
            "plants": [
                {"round_idx": 0, "site": "BombsiteA", "plant_sec": 24.0},
                {"round_idx": 1, "site": "BombsiteB", "plant_sec": 55.0},
                {"round_idx": 2, "site": "BombsiteA", "plant_sec": 72.0},
            ],
            "first_bloods": [
                {"round_idx": 0, "fb_sec": 18.0, "attacker_xy": (0.0, 0.0), "victim_xy": (10.0, 10.0)},
                {"round_idx": 1, "fb_sec": 28.0, "attacker_xy": (0.0, 0.0), "victim_xy": (10.0, 10.0)},
            ],
            "round_ends": [
                {"round_idx": 0, "winner": "T", "reason": "target_bombed"},
                {"round_idx": 1, "winner": "CT", "reason": "bomb_defused"},
            ],
            "utility_counts": {"smokegrenade_detonate": 15, "flashbang_detonate": 12},
        }
    ]
    snaps = []
    for r in (0, 1, 2):
        for i in range(5):
            snaps.append({
                "sec": 15, "round_idx": r, "player_id": i, "team_num": 2,
                "place": "TopofMid", "pos": base["t_mid"], "has_bomb": (i == 0),
            })
            snaps.append({
                "sec": 15, "round_idx": r, "player_id": i + 5, "team_num": 3,
                "place": "Stairs", "pos": base["ct_push_mid"], "has_bomb": False,
            })
            snaps.append({
                "sec": 30, "round_idx": r, "player_id": i, "team_num": 2,
                "place": "BackAlley", "pos": base["t_b_split"], "has_bomb": (i == 0),
            })
    states_rec = [{
        "match_id": "m1",
        "economies": [{"round_idx": 1, "team_num": 2, "avg_balance": 4500.0}, {"round_idx": 1, "team_num": 3, "avg_balance": 4500.0}],
        "snapshots": snaps,
    }]

    res = distill_map("de_mirage", events_rec, states_rec, base)
    assert validate_map_result(res) == []
    assert len(res["priors"]["t_weights_full"]) == len(T_PLAYBOOK_KEYS)
    assert len(res["priors"]["ct_weights_full"]) == len(CT_PLAYBOOK_KEYS)

    cfg_out = tmp_path / "bot_tactics.cfg"
    export_bot_tactics_cfg({"de_mirage": res}, cfg_out)
    txt = cfg_out.read_text(encoding="utf-8")
    assert txt.count("{") == txt.count("}")
    assert '"pro_priors"' in txt
    assert '"de_vertigo"' in txt

    rep_dir = tmp_path / "reports"
    export_markdown_reports({"de_mirage": res}, rep_dir)
    assert (rep_dir / "ALL_MAPS_SUMMARY.md").exists()
    assert (rep_dir / "maps" / "de_mirage.md").exists()
