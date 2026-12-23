"""CLI entry point for cs-pro-tactics-distiller."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .analyzer import distill_map
from .config import BASE_ANCHORS, DEFAULT_RELEASE, SUPPORTED_MAPS
from .exporter import export_bot_tactics_cfg, export_markdown_reports
from .fetcher import detect_backend, fetch_map_data, load_manifest
from .validation import validate_map_result


def _load_existing_maps(maps_dir: Path) -> dict[str, dict]:
    results: dict[str, dict] = {}
    if not maps_dir.exists():
        return results
    for p in sorted(maps_dir.glob("de_*.json")):
        data = json.loads(p.read_text(encoding="utf-8"))
        results[data["map"]] = data
    return results


def cmd_run(args: argparse.Namespace) -> int:
    out_dir = Path(args.out_dir).resolve()
    maps_dir = out_dir / "distilled" / "maps"
    maps_dir.mkdir(parents=True, exist_ok=True)
    cfg_path = out_dir / "distilled" / "bot_tactics.cfg"
    reports_dir = out_dir / "reports"

    target_maps = list(SUPPORTED_MAPS) if args.all_maps else [args.map]
    for m in target_maps:
        if m not in SUPPORTED_MAPS:
            print(f"[error] Unsupported map: {m}. Supported: {', '.join(SUPPORTED_MAPS)}", file=sys.stderr)
            return 2

    backend = detect_backend()
    print(f"[backend] {backend.scheme} -> {backend.base_url}")
    manifest = load_manifest(release=args.release, backend=backend)

    results = _load_existing_maps(maps_dir)
    for map_name in target_maps:
        json_path = maps_dir / f"{map_name}.json"
        if args.resume and json_path.exists():
            print(f"[skip] {map_name} already exists at {json_path}")
            continue

        matches = manifest.get(map_name, [])
        if not matches:
            print(f"[warn] No matches found for {map_name} in release {args.release}")
            continue

        print(f"[distill] {map_name}: fetching {len(matches) if args.events_matches <= 0 else min(args.events_matches, len(matches))} events / {min(args.states_matches, len(matches)) if args.states_matches > 0 else len(matches)} states...")
        events_rec, states_rec = fetch_map_data(
            map_name,
            matches,
            events_limit=args.events_matches,
            states_limit=args.states_matches,
            workers=args.workers,
            backend=backend,
        )
        res = distill_map(map_name, events_rec, states_rec, BASE_ANCHORS[map_name])
        errs = validate_map_result(res)
        if errs:
            print(f"[error] Validation failed for {map_name}: {errs}", file=sys.stderr)
            return 1

        json_path.write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        results[map_name] = res
        ev = res["events_summary"]
        n_vars = sum(len(v) for v in res["variants"].values())
        print(
            f"[done] {map_name}: {res['rounds_events']} rounds | A:{ev['site_a_pct']}% B:{ev['site_b_pct']}% | "
            f"med={ev['plant_sec_median']}s | variants={n_vars}"
        )

    export_bot_tactics_cfg(results, cfg_path)
    export_markdown_reports(results, reports_dir)
    print(f"[export] Wrote {cfg_path} and {reports_dir / 'ALL_MAPS_SUMMARY.md'}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    results = _load_existing_maps(Path(args.data_dir))
    if not results:
        print(f"[error] No map JSON files found in {args.data_dir}", file=sys.stderr)
        return 1
    for m, res in results.items():
        errs = validate_map_result(res)
        if errs:
            print(f"[error] Validation failed for {m}: {errs}", file=sys.stderr)
            return 1
    export_bot_tactics_cfg(results, Path(args.cfg))
    export_markdown_reports(results, Path(args.reports))
    print(f"[export] Exported {len(results)} maps to {args.cfg} and {args.reports}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cs-distill", description="CounterStrike-25K Pro Tactics Distiller")
    sub = parser.add_subparsers(dest="command", required=True)

    p_run = sub.add_parser("run", help="Fetch remote Parquet data and distill per-map tactics")
    grp = p_run.add_mutually_exclusive_group(required=True)
    grp.add_argument("--map", help="Single map name (e.g. de_mirage)")
    grp.add_argument("--all-maps", action="store_true", help="Distill all 8 supported competitive maps")
    p_run.add_argument("--release", default=DEFAULT_RELEASE, help="Dataset release manifest (default: 1k)")
    p_run.add_argument("--events-matches", type=int, default=0, help="Max matches for events (0 = all)")
    p_run.add_argument("--states-matches", type=int, default=10, help="Max matches for 64Hz states (0 = all)")
    p_run.add_argument("--workers", type=int, default=6, help="Parallel DuckDB worker threads")
    p_run.add_argument("--resume", action="store_true", help="Skip maps with existing JSON output")
    p_run.add_argument("--out-dir", default=".", help="Output root directory (default: .)")
    p_run.set_defaults(func=cmd_run)

    p_exp = sub.add_parser("export", help="Re-export bot_tactics.cfg and reports from saved JSONs")
    p_exp.add_argument("--data-dir", default="distilled/maps")
    p_exp.add_argument("--cfg", default="distilled/bot_tactics.cfg")
    p_exp.add_argument("--reports", default="reports")
    p_exp.set_defaults(func=cmd_export)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
