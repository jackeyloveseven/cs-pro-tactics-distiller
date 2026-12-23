"""Schema and sanity validation for distilled per-map tactical artifacts."""

from __future__ import annotations

import math
from typing import Any

from .config import ANCHOR_KEYS, BASE_ANCHORS, CT_PLAYBOOK_KEYS, T_PLAYBOOK_KEYS


def validate_map_result(result: dict[str, Any]) -> list[str]:
    """Return a list of validation errors; empty list means valid."""
    errors: list[str] = []
    map_name = result.get("map")
    if not map_name or map_name not in BASE_ANCHORS:
        errors.append(f"Unknown map: {map_name!r}")
        return errors

    priors = result.get("priors", {})
    for key, expected_len in (
        ("t_weights_full", len(T_PLAYBOOK_KEYS)),
        ("t_weights_low", len(T_PLAYBOOK_KEYS)),
        ("ct_weights_full", len(CT_PLAYBOOK_KEYS)),
        ("ct_weights_low", len(CT_PLAYBOOK_KEYS)),
    ):
        vec = priors.get(key)
        if not isinstance(vec, list) or len(vec) != expected_len:
            errors.append(f"{map_name}: {key} must have length {expected_len}, got {vec!r}")
            continue
        if any((not isinstance(v, int) or v <= 0) for v in vec):
            errors.append(f"{map_name}: {key} has non-positive or non-int entries: {vec!r}")
        if sum(vec) != 100:
            errors.append(f"{map_name}: sum({key})={sum(vec)} != 100")

    dmin = priors.get("exec_delay_min")
    dmax = priors.get("exec_delay_max")
    if not isinstance(dmin, (int, float)) or not isinstance(dmax, (int, float)) or dmin >= dmax:
        errors.append(f"{map_name}: invalid exec_delay range ({dmin}, {dmax})")

    base = BASE_ANCHORS[map_name]
    variants = result.get("variants", {})
    for anchor_key, coords_list in variants.items():
        if anchor_key not in ANCHOR_KEYS:
            errors.append(f"{map_name}: unexpected variant anchor key {anchor_key!r}")
            continue
        bx, by, bz = base[anchor_key]
        for idx, entry in enumerate(coords_list):
            pos = entry.get("pos") if isinstance(entry, dict) else entry
            if not isinstance(pos, (list, tuple)) or len(pos) != 3:
                errors.append(f"{map_name}.{anchor_key}[{idx}]: invalid pos {pos!r}")
                continue
            vx, vy, vz = pos
            if not all(math.isfinite(float(c)) for c in (vx, vy, vz)):
                errors.append(f"{map_name}.{anchor_key}[{idx}]: non-finite pos {pos!r}")
                continue
            d_xy = math.hypot(vx - bx, vy - by)
            d_z = abs(vz - bz)
            if d_xy > 460.0 or d_z > 96.0:
                errors.append(
                    f"{map_name}.{anchor_key}[{idx}]: out of bounds (d_xy={d_xy:.1f}u, d_z={d_z:.1f}u)"
                )

    return errors
