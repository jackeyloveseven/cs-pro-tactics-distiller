"""Pure statistical distillation from CounterStrike-25K events & 64Hz states."""

from __future__ import annotations

import math
from collections import Counter, defaultdict
from typing import Any

import numpy as np

from .config import ANCHOR_KEYS, BASE_ANCHORS, CT_PLAYBOOK_KEYS, MID_CALLOUT_HINTS, T_PLAYBOOK_KEYS


def normalize_weights_to_100(raw: list[float], floor: int = 3) -> list[int]:
    """Normalize positive floats into integers summing to 100 with a minimum floor."""
    n = len(raw)
    if n == 0:
        return []
    if floor * n > 100:
        raise ValueError(f"Floor {floor} * {n} exceeds 100")

    clamped = [max(0.0, float(x)) for x in raw]
    total = sum(clamped)
    if total <= 0.0:
        clamped = [1.0] * n
        total = float(n)

    remaining = 100 - floor * n
    scaled = [x / total * remaining for x in clamped]
    ints = [floor + int(math.floor(s)) for s in scaled]
    rem = 100 - sum(ints)
    order = sorted(range(n), key=lambda i: (scaled[i] - math.floor(scaled[i]), clamped[i]), reverse=True)
    for idx in order[:rem]:
        ints[idx] += 1
    return ints


def _dist2d(a: tuple[float, float, float] | tuple[float, float], b: tuple[float, float, float] | tuple[float, float]) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _dist3d(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def _is_mid_callout(place: str) -> bool:
    low = place.lower()
    return any(h in low for h in MID_CALLOUT_HINTS)


def kmeans_variants(
    points: list[tuple[float, float, float]],
    base_anchor: tuple[float, float, float],
    *,
    max_variants: int = 3,
    min_cluster_samples: int = 15,
    min_sep: float = 90.0,
    seed: int = 42,
) -> list[dict[str, Any]]:
    """Cluster nearby pro coordinates into distinct micro-position variants."""
    if len(points) < min_cluster_samples:
        return []

    arr = np.asarray(points, dtype=np.float64)
    k = min(max_variants, max(1, len(arr) // 25))
    if k <= 0:
        return []

    rng = np.random.default_rng(seed)
    # Deterministic k-means++ style init
    centers = [arr[int(rng.integers(0, len(arr)))]]
    for _ in range(1, k):
        dists = np.min([np.sum((arr - c) ** 2, axis=1) for c in centers], axis=0)
        probs = dists / np.sum(dists) if np.sum(dists) > 0 else np.full(len(arr), 1.0 / len(arr))
        centers.append(arr[int(rng.choice(len(arr), p=probs))])
    centers_arr = np.vstack(centers)

    labels = np.zeros(len(arr), dtype=np.int64)
    for _ in range(25):
        dmat = np.linalg.norm(arr[:, None, :] - centers_arr[None, :, :], axis=2)
        new_labels = np.argmin(dmat, axis=1)
        if np.array_equal(new_labels, labels):
            break
        labels = new_labels
        for ci in range(k):
            mask = labels == ci
            if np.any(mask):
                centers_arr[ci] = np.mean(arr[mask], axis=0)

    candidates: list[tuple[int, tuple[float, float, float]]] = []
    for ci in range(k):
        cnt = int(np.sum(labels == ci))
        if cnt >= min_cluster_samples:
            c = centers_arr[ci]
            candidates.append((cnt, (round(float(c[0]), 1), round(float(c[1]), 1), round(float(c[2]), 1))))

    candidates.sort(key=lambda item: item[0], reverse=True)

    accepted: list[dict[str, Any]] = []
    for cnt, pos in candidates:
        if _dist3d(pos, base_anchor) < min_sep:
            continue
        if any(_dist3d(pos, tuple(a["pos"])) < min_sep for a in accepted):
            continue
        accepted.append({"pos": [int(round(pos[0])), int(round(pos[1])), int(round(pos[2]))], "samples": cnt})
        if len(accepted) >= max_variants:
            break
    return accepted


def distill_map(
    map_name: str,
    events_records: list[dict[str, Any]],
    states_records: list[dict[str, Any]],
    base_anchors: dict[str, tuple[float, float, float]] | None = None,
) -> dict[str, Any]:
    """Distill events & states into per-map tactical priors, timings, callouts, and waypoint variants."""
    anchors = base_anchors or BASE_ANCHORS[map_name]

    # 1. Aggregate Events across all matches
    total_rounds = 0
    plant_secs: list[float] = []
    plant_a_secs: list[float] = []
    plant_b_secs: list[float] = []
    fb_secs: list[float] = []
    util_totals: Counter[str] = Counter()
    t_wins = 0
    ct_wins = 0

    plant_by_mr: dict[tuple[str, int], str] = {}
    plant_sec_by_mr: dict[tuple[str, int], float] = {}
    fb_by_mr: dict[tuple[str, int], dict[str, Any]] = {}

    for ev in events_records:
        mid = ev["match_id"]
        total_rounds += len(ev.get("freeze_ticks", {}))
        for p in ev.get("plants", []):
            key = (mid, p["round_idx"])
            plant_by_mr[key] = p["site"]
            plant_sec_by_mr[key] = p["plant_sec"]
            plant_secs.append(p["plant_sec"])
            if p["site"] == "BombsiteA":
                plant_a_secs.append(p["plant_sec"])
            elif p["site"] == "BombsiteB":
                plant_b_secs.append(p["plant_sec"])
        for fb in ev.get("first_bloods", []):
            fb_secs.append(fb["fb_sec"])
            fb_by_mr[(mid, fb["round_idx"])] = fb
        for re_item in ev.get("round_ends", []):
            w = re_item["winner"].upper()
            if w in ("T", "2", "TERRORIST"):
                t_wins += 1
            elif w in ("CT", "3", "COUNTERTERRORIST"):
                ct_wins += 1
        for u_name, u_cnt in ev.get("utility_counts", {}).items():
            util_totals[u_name] += u_cnt

    total_plants = len(plant_secs)
    n_a = len(plant_a_secs)
    n_b = len(plant_b_secs)
    raw_site_a = (n_a / total_plants) if total_plants > 0 else 0.5
    site_a_ratio = min(0.70, max(0.30, raw_site_a))

    fast_cnt = sum(1 for s in plant_secs if s < 30.0)
    mid_cnt = sum(1 for s in plant_secs if 30.0 <= s < 65.0)
    late_cnt = sum(1 for s in plant_secs if s >= 65.0)
    fast_rate = (fast_cnt / total_plants) if total_plants > 0 else 0.15
    late_rate = (late_cnt / total_plants) if total_plants > 0 else 0.45

    p25_plant = float(np.percentile(plant_secs, 25)) if plant_secs else 36.0
    med_plant = float(np.percentile(plant_secs, 50)) if plant_secs else 56.0
    p75_plant = float(np.percentile(plant_secs, 75)) if plant_secs else 76.0
    med_fb = float(np.percentile(fb_secs, 50)) if fb_secs else 25.0

    # Map pro execute window (p25..median) to CS:GO Bot round execute delay window [9..28s]
    exec_min = round(min(22.0, max(9.0, p25_plant * 0.36)), 1)
    exec_max = round(min(28.0, max(exec_min + 5.0, med_plant * 0.40)), 1)

    # 2. Aggregate States (economy, t=+15s/+30s callouts, tactical signals, variants)
    econ_map: dict[tuple[str, int, int], float] = {}
    snaps_by_round: dict[tuple[str, int, int], list[dict[str, Any]]] = defaultdict(list)

    callout_samples: dict[tuple[int, int, str], list[tuple[float, float, float]]] = defaultdict(list)
    team_snap_totals: Counter[tuple[int, int]] = Counter()
    variant_pools: dict[str, list[tuple[float, float, float]]] = {k: [] for k in ANCHOR_KEYS}

    # Approximate Site A and Site B centroids from t_a_main / t_a_split and t_b_main / t_b_split
    site_a_ref = (
        0.5 * (anchors["t_a_main"][0] + anchors["t_a_split"][0]),
        0.5 * (anchors["t_a_main"][1] + anchors["t_a_split"][1]),
        anchors["t_a_main"][2],
    )
    site_b_ref = (
        0.5 * (anchors["t_b_main"][0] + anchors["t_b_split"][0]),
        0.5 * (anchors["t_b_main"][1] + anchors["t_b_split"][1]),
        anchors["t_b_main"][2],
    )

    for st in states_records:
        mid = st["match_id"]
        for ec in st.get("economies", []):
            econ_map[(mid, ec["round_idx"], ec["team_num"])] = ec["avg_balance"]
        for sn in st.get("snapshots", []):
            sec = sn["sec"]
            ridx = sn["round_idx"]
            tm = sn["team_num"]
            pos = sn["pos"]
            place = sn["place"] or "<UNKNOWN>"
            snaps_by_round[(mid, ridx, sec)].append(sn)
            callout_samples[(sec, tm, place)].append(pos)
            team_snap_totals[(sec, tm)] += 1

            # Collect candidate samples for pro waypoint variants (around verified base anchors)
            for ak in ANCHOR_KEYS:
                if ak.startswith("t_") and tm != 2:
                    continue
                if ak.startswith("ct_") and tm != 3:
                    continue
                bx, by, bz = anchors[ak]
                if _dist2d(pos, (bx, by)) <= 450.0 and abs(pos[2] - bz) <= 96.0:
                    variant_pools[ak].append(pos)

    # Compute tactical behavioral signals from t=+15s & t=+30s round snapshots
    state_round_keys = sorted({(mid, ridx) for (mid, ridx, _) in snaps_by_round})
    n_st_rounds = max(1, len(state_round_keys))

    t_mid_split_rounds = 0
    t_lurk_rounds = 0
    t_fake_rounds = 0
    t_low_fast_rounds = 0
    t_low_rounds = 0

    ct_push_counts = {"full": Counter(), "low": Counter()}
    ct_mid_contest_counts = Counter()
    ct_stack_counts = {"full": Counter(), "low": Counter()}
    ct_econ_totals = Counter()

    for mid, ridx in state_round_keys:
        t_bal = econ_map.get((mid, ridx, 2), 4500.0)
        ct_bal = econ_map.get((mid, ridx, 3), 4500.0)
        t_low = (ridx == 0 or t_bal < 2500.0)
        ct_low = (ridx == 0 or ct_bal < 2800.0)
        ct_bucket = "low" if ct_low else "full"
        ct_econ_totals[ct_bucket] += 1

        s15 = snaps_by_round.get((mid, ridx, 15), [])
        s30 = snaps_by_round.get((mid, ridx, 30), [])

        t15 = [p for p in s15 if p["team_num"] == 2]
        t30 = [p for p in s30 if p["team_num"] == 2]
        ct15 = [p for p in s15 if p["team_num"] == 3]

        # T split / mid presence
        mid_t_cnt = sum(
            1
            for p in t15
            if _is_mid_callout(p["place"])
            or _dist2d(p["pos"], anchors["t_mid"]) <= 550.0
            or _dist2d(p["pos"], anchors["t_a_split"]) <= 500.0
            or _dist2d(p["pos"], anchors["t_b_split"]) <= 500.0
        )
        if mid_t_cnt >= 2:
            t_mid_split_rounds += 1

        # T lurk: at t=+30s, any alive T >= 1100u from nearest teammate
        if len(t30) >= 3:
            has_lurk = any(
                min(_dist2d(p["pos"], q["pos"]) for j, q in enumerate(t30) if j != i) >= 1100.0
                for i, p in enumerate(t30)
            )
            if has_lurk:
                t_lurk_rounds += 1

        # T fake / rotate: opening majority side != planted site
        plant_site = plant_by_mr.get((mid, ridx))
        if plant_site and t15:
            a_side = sum(1 for p in t15 if _dist2d(p["pos"], site_a_ref) < _dist2d(p["pos"], site_b_ref))
            b_side = len(t15) - a_side
            if (plant_site == "BombsiteA" and b_side > a_side) or (plant_site == "BombsiteB" and a_side > b_side):
                t_fake_rounds += 1

        if t_low:
            t_low_rounds += 1
            ps = plant_sec_by_mr.get((mid, ridx))
            if ps is not None and ps < 32.0:
                t_low_fast_rounds += 1

        # CT early push & mid contest @ t=+15s
        pa = any(_dist2d(p["pos"], anchors["t_a_main"]) <= 650.0 or _dist2d(p["pos"], anchors["ct_push_a"]) <= 450.0 for p in ct15)
        pm = any(_dist2d(p["pos"], anchors["t_mid"]) <= 650.0 or _dist2d(p["pos"], anchors["ct_push_mid"]) <= 450.0 for p in ct15)
        pb = any(_dist2d(p["pos"], anchors["t_b_main"]) <= 650.0 or _dist2d(p["pos"], anchors["ct_push_b"]) <= 450.0 for p in ct15)
        if pa:
            ct_push_counts[ct_bucket]["push_a"] += 1
        if pm:
            ct_push_counts[ct_bucket]["push_mid"] += 1
        if pb:
            ct_push_counts[ct_bucket]["push_b"] += 1

        ct_mid_cnt = sum(1 for p in ct15 if _is_mid_callout(p["place"]) or _dist2d(p["pos"], anchors["ct_push_mid"]) <= 500.0)
        if ct_mid_cnt >= 2:
            ct_mid_contest_counts[ct_bucket] += 1

        ct_a_cnt = sum(1 for p in ct15 if _dist2d(p["pos"], site_a_ref) <= 1050.0)
        ct_b_cnt = sum(1 for p in ct15 if _dist2d(p["pos"], site_b_ref) <= 1050.0)
        if ct_a_cnt >= 3:
            ct_stack_counts[ct_bucket]["stack_a"] += 1
        elif ct_b_cnt >= 3:
            ct_stack_counts[ct_bucket]["stack_b"] += 1

    split_rate = t_mid_split_rounds / n_st_rounds
    lurk_rate = t_lurk_rounds / n_st_rounds
    planted_st_rounds = max(1, sum(1 for k in state_round_keys if k in plant_by_mr))
    fake_rate = min(0.45, t_fake_rounds / planted_st_rounds)

    # T Full-Buy Priors (10 playbooks)
    rush_w = max(0.08, fast_rate * 1.15)
    default_w = max(0.18, late_rate * 0.70)
    split_w = max(0.16, split_rate * 0.65)
    fake_w = max(0.10, fake_rate * 0.60)
    lurk_w = max(0.10, lurk_rate * 0.45)

    t_raw_full = [
        rush_w * site_a_ratio,
        rush_w * (1.0 - site_a_ratio),
        default_w * site_a_ratio,
        default_w * (1.0 - site_a_ratio),
        split_w * site_a_ratio,
        split_w * (1.0 - site_a_ratio),
        fake_w * (1.0 - site_a_ratio),  # fake A -> hit B
        fake_w * site_a_ratio,          # fake B -> hit A
        lurk_w * site_a_ratio,
        lurk_w * (1.0 - site_a_ratio),
    ]
    t_weights_full = normalize_weights_to_100(t_raw_full, floor=3)

    # T Low-Buy / Eco Priors: higher rush & split aggression
    low_fast_boost = (t_low_fast_rounds / max(1, t_low_rounds)) if t_low_rounds > 0 else 0.35
    rush_low_w = max(0.38, rush_w + 0.25 + low_fast_boost * 0.25)
    split_low_w = max(0.20, split_w * 0.90)
    fake_low_w = max(0.08, fake_w * 0.65)
    lurk_low_w = max(0.06, lurk_w * 0.50)
    default_low_w = 0.08

    t_raw_low = [
        rush_low_w * site_a_ratio,
        rush_low_w * (1.0 - site_a_ratio),
        default_low_w * site_a_ratio,
        default_low_w * (1.0 - site_a_ratio),
        split_low_w * site_a_ratio,
        split_low_w * (1.0 - site_a_ratio),
        fake_low_w * (1.0 - site_a_ratio),
        fake_low_w * site_a_ratio,
        lurk_low_w * site_a_ratio,
        lurk_low_w * (1.0 - site_a_ratio),
    ]
    t_weights_low = normalize_weights_to_100(t_raw_low, floor=3)

    def _ct_weights_for_bucket(bucket: str, is_low: bool) -> list[int]:
        denom = max(1, ct_econ_totals[bucket])
        pa_r = ct_push_counts[bucket]["push_a"] / denom
        pm_r = ct_push_counts[bucket]["push_mid"] / denom
        pb_r = ct_push_counts[bucket]["push_b"] / denom
        mc_r = ct_mid_contest_counts[bucket] / denom
        sa_r = ct_stack_counts[bucket]["stack_a"] / denom
        sb_r = ct_stack_counts[bucket]["stack_b"] / denom

        if is_low:
            # Low buy / eco favors stacking or calculated aggression
            raw = [
                0.24,
                max(0.06, pa_r * 0.35),
                max(0.06, pm_r * 0.35),
                max(0.06, pb_r * 0.35),
                max(0.18, sa_r * 0.90 + 0.12),
                max(0.18, sb_r * 0.90 + 0.12),
                max(0.08, mc_r * 0.30),
            ]
        else:
            raw = [
                0.32,
                max(0.06, pa_r * 0.45),
                max(0.06, pm_r * 0.45),
                max(0.06, pb_r * 0.45),
                max(0.06, sa_r * 0.25),
                max(0.06, sb_r * 0.25),
                max(0.16, mc_r * 0.50),
            ]
        return normalize_weights_to_100(raw, floor=3)

    ct_weights_full = _ct_weights_for_bucket("full", is_low=False)
    ct_weights_low = _ct_weights_for_bucket("low", is_low=True)

    # 3. Top Callouts summary
    top_callouts: dict[str, list[dict[str, Any]]] = {}
    for sec in (15, 30):
        for tm, label in ((2, "T"), (3, "CT")):
            tot_samples = max(1, team_snap_totals[(sec, tm)])
            items = [
                (place, pts)
                for (s, t, place), pts in callout_samples.items()
                if s == sec and t == tm and place != "<UNKNOWN>"
            ]
            items.sort(key=lambda x: len(x[1]), reverse=True)
            top_callouts[f"{label}_t{sec}"] = [
                {
                    "place": place,
                    "samples": len(pts),
                    "pct": round(len(pts) * 100.0 / tot_samples, 1),
                    "mean_xyz": [
                        round(float(np.mean([p[0] for p in pts])), 1),
                        round(float(np.mean([p[1] for p in pts])), 1),
                        round(float(np.mean([p[2] for p in pts])), 1),
                    ],
                }
                for place, pts in items[:10]
            ]

    # 4. Pro Waypoint Variants via K-Means
    variants: dict[str, list[dict[str, Any]]] = {}
    for ak in ANCHOR_KEYS:
        clusters = kmeans_variants(variant_pools[ak], anchors[ak])
        if clusters:
            variants[ak] = clusters

    return {
        "map": map_name,
        "source": "CounterStrike-25K (1k release)",
        "matches_events": len(events_records),
        "matches_states": len(states_records),
        "rounds_events": total_rounds,
        "rounds_states": len(state_round_keys),
        "events_summary": {
            "total_plants": total_plants,
            "plant_rate_pct": round(total_plants * 100.0 / max(1, total_rounds), 1),
            "site_a_plants": n_a,
            "site_b_plants": n_b,
            "site_a_pct": round(raw_site_a * 100.0, 1),
            "site_b_pct": round((1.0 - raw_site_a) * 100.0, 1),
            "plant_sec_p25": round(p25_plant, 2),
            "plant_sec_median": round(med_plant, 2),
            "plant_sec_p75": round(p75_plant, 2),
            "fast_lt30_pct": round(fast_rate * 100.0, 1),
            "mid_30_65_pct": round((mid_cnt / total_plants * 100.0) if total_plants > 0 else 0.0, 1),
            "late_ge65_pct": round(late_rate * 100.0, 1),
            "first_blood_median_sec": round(med_fb, 2),
            "t_win_pct": round(t_wins * 100.0 / max(1, t_wins + ct_wins), 1),
            "utility_per_round": {
                k: round(util_totals[k] / max(1, total_rounds), 2)
                for k in ("smokegrenade_detonate", "flashbang_detonate", "inferno_startburn", "hegrenade_detonate")
            },
        },
        "behavioral_signals": {
            "t_mid_split_rate": round(split_rate, 3),
            "t_lurk_rate": round(lurk_rate, 3),
            "t_fake_rotate_rate": round(fake_rate, 3),
            "ct_early_push_full_rate": round(
                sum(ct_push_counts["full"].values()) / max(1, ct_econ_totals["full"]), 3
            ),
            "ct_mid_contest_full_rate": round(
                ct_mid_contest_counts["full"] / max(1, ct_econ_totals["full"]), 3
            ),
        },
        "priors": {
            "t_playbook_keys": list(T_PLAYBOOK_KEYS),
            "t_weights_full": t_weights_full,
            "t_weights_low": t_weights_low,
            "ct_playbook_keys": list(CT_PLAYBOOK_KEYS),
            "ct_weights_full": ct_weights_full,
            "ct_weights_low": ct_weights_low,
            "exec_delay_min": exec_min,
            "exec_delay_max": exec_max,
        },
        "top_callouts": top_callouts,
        "variants": variants,
    }
