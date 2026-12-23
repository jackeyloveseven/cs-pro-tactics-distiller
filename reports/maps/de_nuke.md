# de_nuke — Pro Tactical Distillation Report

- **Source**: CounterStrike-25K (1k release)
- **Events Analyzed**: 37 matches / 802 rounds
- **64Hz States Sampled**: 10 matches / 220 rounds

## 1. Round Tempo & Bomb Site Splits

- **Total Plants**: 407 (50.7% of rounds) — **Bombsite A**: 206 (50.6%) vs **Bombsite B**: 201 (49.4%)
- **Plant Timing (from freeze end)**: p25 = `53.8s`, median = `76.23s`, p75 = `95.19s`
- **Tempo Buckets**: Fast (`<30s`) = `4.2%`, Mid (`30-65s`) = `35.4%`, Late (`>=65s`) = `60.4%`
- **First Blood Median**: `24.88s` | **T Win Rate**: `44.3%`
- **Utility / Round**: Smoke `6.11`, Flash `3.97`, Molotov `4.95`, HE `3.72`

## 2. Distilled Playbook Probabilities (Sum = 100)

### T Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `rush_a` | 5 | 14 |
| `rush_b` | 5 | 14 |
| `default_a` | 13 | 5 |
| `default_b` | 13 | 5 |
| `split_a` | 17 | 18 |
| `split_b` | 17 | 18 |
| `fake_a_to_b` | 9 | 8 |
| `fake_b_to_a` | 9 | 8 |
| `lurk_a` | 6 | 5 |
| `lurk_b` | 6 | 5 |

### CT Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `standard` | 17 | 12 |
| `push_a` | 21 | 14 |
| `push_mid` | 16 | 9 |
| `push_b` | 17 | 14 |
| `stack_a` | 7 | 18 |
| `stack_b` | 9 | 26 |
| `mid_contest` | 13 | 7 |

## 3. Top Pro Callouts (t=+15s)

### T Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `Outside` | 410 | 38.7% | `(-45.8, -1825.0, -407.2)` |
| `Lobby` | 244 | 23.0% | `(-175.0, -937.5, -411.0)` |
| `Vending` | 105 | 9.9% | `(-99.5, -496.8, -415.9)` |
| `Silo` | 77 | 7.3% | `(197.3, -1565.4, -70.2)` |
| `Roof` | 68 | 6.4% | `(-55.4, -848.6, -119.4)` |
| `Trophy` | 45 | 4.2% | `(91.4, -404.7, -415.0)` |
| `Squeaky` | 42 | 4.0% | `(4.1, -1292.3, -413.6)` |
| `TSpawn` | 26 | 2.5% | `(-1233.5, -1130.8, -395.9)` |
| `Control` | 18 | 1.7% | `(163.6, -72.3, -415.9)` |
| `BombsiteA` | 11 | 1.0% | `(583.1, -1247.6, -414.4)` |

### CT Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `BombsiteA` | 224 | 20.9% | `(687.1, -1021.8, -404.8)` |
| `Outside` | 202 | 18.9% | `(1230.4, -1406.3, -404.8)` |
| `Ramp` | 188 | 17.6% | `(563.7, 285.3, -423.5)` |
| `Rafters` | 94 | 8.8% | `(704.9, -523.5, -165.4)` |
| `Mini` | 53 | 4.9% | `(728.3, -1635.5, -415.9)` |
| `Garage` | 48 | 4.5% | `(1872.0, -1865.7, -414.9)` |
| `Heaven` | 43 | 4.0% | `(1078.0, -417.7, -125.3)` |
| `HutRoof` | 38 | 3.5% | `(415.6, -1068.8, -255.4)` |
| `Control` | 30 | 2.8% | `(183.7, 11.6, -415.9)` |
| `Observation` | 29 | 2.7% | `(1199.1, -607.9, -627.9)` |

## 4. Clustered Pro Waypoint Variants

| Anchor Slot | Variant Coordinates | Pro Samples |
|---|---|---:|
| `t_a_main_1` | `-312 -935 -416` | 179 |
| `t_a_main_2` | `123 -998 -412` | 141 |
| `t_a_main_3` | `-77 -1243 -415` | 98 |
| `t_a_split_1` | `-121 -1167 -415` | 110 |
| `t_a_split_2` | `75 -877 -413` | 88 |
| `t_mid_1` | `-72 -1960 -407` | 118 |
| `t_mid_2` | `93 -2064 -414` | 92 |
| `t_mid_3` | `-265 -1759 -415` | 44 |
| `t_b_main_1` | `-91 -515 -415` | 175 |
| `t_b_main_2` | `123 -409 -416` | 97 |
| `t_b_main_3` | `162 -30 -416` | 30 |
| `t_b_split_1` | `1173 -1736 -635` | 22 |
| `ct_push_a_1` | `780 -1169 -408` | 143 |
| `ct_push_a_2` | `540 -1376 -416` | 94 |
| `ct_push_a_3` | `537 -900 -398` | 94 |
| `ct_push_mid_1` | `997 -1380 -412` | 99 |
| `ct_push_mid_2` | `1383 -1491 -412` | 58 |
| `ct_push_mid_3` | `1352 -1149 -411` | 54 |
| `ct_push_b_1` | `1070 -20 -416` | 59 |
| `ct_push_b_2` | `1238 -430 -410` | 42 |
| `ct_push_b_3` | `796 -423 -413` | 20 |
| `ct_flank_1` | `399 -1650 -702` | 44 |
