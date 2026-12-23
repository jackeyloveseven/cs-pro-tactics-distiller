# cs-pro-tactics-distiller

**Offline statistical tactical distillation from NeurIPS 2026 [CounterStrike-25K](https://huggingface.co/datasets/ArnieRamesh/CounterStrike-Dataset) pro matches into zero-overhead CS:GO Legacy / [CSGOBetterBots](https://github.com/jackeyloveseven/CSGOBetterBots) playbooks & waypoint clusters.**

Instead of running heavy neural inference inside a 32-bit Source 1 listen server, `cs-pro-tactics-distiller` streams only the lightweight structured Parquet tables (`events.parquet` + column-pruned `states.parquet`, skipping multi-terabyte video/pose shards) via DuckDB, extracts per-map CT/T tactical priors, economy-conditioned playbook distributions, execute timing windows, and K-Means pro micro-position clusters, and exports a drop-in SourceMod [`bot_tactics.cfg`](distilled/bot_tactics.cfg).

---

## Architecture

```mermaid
flowchart LR
    HF["CounterStrike-25K (Hugging Face)\nevents.parquet + states.parquet"] -->|DuckDB httpfs + column pruning| Fetch["fetcher.py\n318 matches / 6,508 rounds"]
    Fetch --> Analyze["analyzer.py\nEconomy Priors + Execute Tempo\n+ K-Means Waypoint Variants"]
    Analyze --> Validate["validation.py\nSum=100 & Spatial Bounds"]
    Validate --> Export["exporter.py"]
    Export --> CFG["distilled/bot_tactics.cfg\n(SourceMod KeyValues)"]
    Export --> MD["reports/ALL_MAPS_SUMMARY.md\n+ reports/maps/*.md"]
    CFG -->|TR_TraceRay ground snap| Bot["CS:GO Legacy / CSGOBetterBots\nbot_stuff.sp (0% extra runtime CPU)"]
```

---

## 8-Map Pro Distillation Summary (`CounterStrike-1K` Manifest)

Analyzed **318 professional matches (6,508 rounds)** of `events.parquet` and **80 matches (10/map)** of 64Hz `states.parquet`:

| Map | Matches | Rounds | Plant Rate | A / B Split | Plant Med (s) | First Blood Med (s) | Bot Exec Window (s) | Pro Variants |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [`de_ancient`](reports/maps/de_ancient.md) | 45 | 938 | 57.0% | 44.7% / 55.3% | 53.06s | 20.57s | 13.5–21.2s | 23 |
| [`de_anubis`](reports/maps/de_anubis.md) | 37 | 798 | 60.5% | 43.5% / 56.5% | 66.56s | 24.98s | 17.2–26.6s | 21 |
| [`de_cache`](reports/maps/de_cache.md) | 39 | 805 | 54.8% | 55.6% / 44.4% | 62.59s | 24.83s | 16.3–25.0s | 24 |
| [`de_dust2`](reports/maps/de_dust2.md) | 40 | 804 | 54.2% | 58.9% / 41.1% | 70.81s | 24.09s | 18.4–28.0s | 23 |
| [`de_inferno`](reports/maps/de_inferno.md) | 39 | 759 | 55.9% | 45.5% / 54.5% | 74.49s | 26.73s | 19.5–28.0s | 23 |
| [`de_mirage`](reports/maps/de_mirage.md) | 40 | 879 | 45.1% | 62.4% / 37.6% | 63.57s | 24.14s | 14.8–25.4s | 20 |
| [`de_nuke`](reports/maps/de_nuke.md) | 37 | 802 | 50.7% | 50.6% / 49.4% | 76.23s | 24.88s | 19.4–28.0s | 22 |
| [`de_overpass`](reports/maps/de_overpass.md) | 41 | 723 | 46.7% | 45.9% / 54.1% | 80.18s | 28.02s | 21.4–28.0s | 15 |

*`de_vertigo` and `de_train` are preserved in [`distilled/bot_tactics.cfg`](distilled/bot_tactics.cfg) with verified CS:GO Legacy ground anchors as fallbacks.*

---

## Quickstart

Requires Python `>=3.11` and [`uv`](https://docs.astral.sh/uv/):

```bash
git clone https://github.com/jackeyloveseven/cs-pro-tactics-distiller.git
cd cs-pro-tactics-distiller
uv sync --dev
uv run pytest -v
```

Run distillation for a single map or all 8 maps:

```bash
# Single map
uv run cs-distill run --map de_mirage --release 1k --events-matches 0 --states-matches 10

# All 8 maps (resumable per-map JSON)
uv run cs-distill run --all-maps --release 1k --events-matches 0 --states-matches 10 --workers 4 --resume

# Re-export cfg & Markdown reports offline from saved distilled/maps/*.json
uv run cs-distill export
```

---

## CS:GO Legacy / CSGOBetterBots Integration

1. Copy [`distilled/bot_tactics.cfg`](distilled/bot_tactics.cfg) to `csgo/addons/sourcemod/configs/bot_tactics.cfg`.
2. Use the updated Round Tactical Director in [`jackeyloveseven/CSGOBetterBots` (`perf-fixes-and-improvements`)](https://github.com/jackeyloveseven/CSGOBetterBots/tree/perf-fixes-and-improvements):
   - Reads per-map `pro_priors` (`t_weights_full`, `t_weights_low`, `ct_weights_full`, `ct_weights_low`, `exec_delay_min`, `exec_delay_max`).
   - Validates every CS2-distilled `variants` coordinate at map load via `!TR_PointOutsideWorld()` and `GetGroundHeightNative()` (`|dz| <= 64u`), discarding any spot affected by CS2 ↔ CS:GO map geometry differences.
   - Check live status in server console with `sm_tactics_status all`.

---

## Repository Layout

```text
cs-pro-tactics-distiller/
├── src/cs_pro_tactics_distiller/
│   ├── config.py        # Map list, verified CS:GO Legacy base anchors, playbook keys
│   ├── fetcher.py       # DuckDB httpfs / HfFileSystem Parquet streaming (events + states)
│   ├── analyzer.py      # Economy-conditioned priors, execute tempo & K-Means variants
│   ├── validation.py    # Sum=100, finite & spatial-bounds checks
│   ├── exporter.py      # SourceMod KeyValues + Markdown report generator
│   └── cli.py           # cs-distill CLI
├── tests/               # Pytest suite
├── distilled/
│   ├── bot_tactics.cfg  # Ready-to-use SourceMod config (10 maps, 171 pro variants)
│   └── maps/*.json      # Per-map distilled statistics & clusters
└── reports/
    ├── ALL_MAPS_SUMMARY.md
    └── maps/*.md
```

---

## License & Attribution

- **Code**: [MIT License](LICENSE).
- **Dataset Attribution**: Distilled statistical artifacts in `distilled/` and `reports/` are derived from **CounterStrike-25K** (Anirudhh Ramesh, ETH Zürich, NeurIPS 2026 Datasets & Benchmarks Track; [`ArnieRamesh/CounterStrike-Dataset`](https://huggingface.co/datasets/ArnieRamesh/CounterStrike-Dataset), [`AnirudhhRamesh/CounterStrike-Dataset`](https://github.com/AnirudhhRamesh/CounterStrike-Dataset)) under **CC-BY-NC-4.0**.
