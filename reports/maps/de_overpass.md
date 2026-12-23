# de_overpass — Pro Tactical Distillation Report

- **Source**: CounterStrike-25K (1k release)
- **Events Analyzed**: 41 matches / 723 rounds
- **64Hz States Sampled**: 10 matches / 169 rounds

## 1. Round Tempo & Bomb Site Splits

- **Total Plants**: 338 (46.7% of rounds) — **Bombsite A**: 155 (45.9%) vs **Bombsite B**: 183 (54.1%)
- **Plant Timing (from freeze end)**: p25 = `59.57s`, median = `80.18s`, p75 = `97.13s`
- **Tempo Buckets**: Fast (`<30s`) = `1.5%`, Mid (`30-65s`) = `31.7%`, Late (`>=65s`) = `66.9%`
- **First Blood Median**: `28.02s` | **T Win Rate**: `42.9%`
- **Utility / Round**: Smoke `5.85`, Flash `6.08`, Molotov `5.32`, HE `3.82`

## 2. Distilled Playbook Probabilities (Sum = 100)

### T Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `rush_a` | 5 | 13 |
| `rush_b` | 5 | 15 |
| `default_a` | 12 | 5 |
| `default_b` | 14 | 5 |
| `split_a` | 16 | 17 |
| `split_b` | 18 | 20 |
| `fake_a_to_b` | 8 | 7 |
| `fake_b_to_a` | 7 | 6 |
| `lurk_a` | 7 | 6 |
| `lurk_b` | 8 | 6 |

### CT Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `standard` | 26 | 18 |
| `push_a` | 14 | 8 |
| `push_mid` | 16 | 12 |
| `push_b` | 8 | 7 |
| `stack_a` | 8 | 20 |
| `stack_b` | 7 | 23 |
| `mid_contest` | 21 | 12 |

## 3. Top Pro Callouts (t=+15s)

### T Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `Tunnels` | 225 | 27.1% | `(-1731.8, -1902.7, 209.2)` |
| `Fountain` | 201 | 24.2% | `(-2323.6, -2280.2, 469.7)` |
| `Canal` | 148 | 17.8% | `(-431.0, -891.9, 41.7)` |
| `Alley` | 91 | 11.0% | `(-615.1, -1681.2, 155.2)` |
| `Pipe` | 54 | 6.5% | `(-940.0, -937.7, 17.8)` |
| `Playground` | 41 | 4.9% | `(-2556.4, -2692.5, 479.7)` |
| `Water` | 37 | 4.5% | `(-1309.5, -789.7, 17.0)` |
| `Connector` | 14 | 1.7% | `(-1817.4, -1085.8, 125.0)` |
| `TStairs` | 7 | 0.8% | `(-732.4, -2175.1, 274.2)` |
| `TSpawn` | 5 | 0.6% | `(-945.0, -2597.5, 206.8)` |

### CT Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `LowerPark` | 190 | 22.7% | `(-2460.2, -864.6, 425.9)` |
| `BombsiteB` | 147 | 17.6% | `(-860.8, 175.9, 90.2)` |
| `Walkway` | 142 | 17.0% | `(-1716.7, -173.6, 158.2)` |
| `Water` | 74 | 8.9% | `(-1327.8, -61.4, 80.0)` |
| `UpperPark` | 74 | 8.9% | `(-3466.6, -1157.1, 519.6)` |
| `Connector` | 54 | 6.5% | `(-1962.3, -1100.7, 213.2)` |
| `Canal` | 45 | 5.4% | `(-473.9, 14.0, 15.7)` |
| `Bridge` | 25 | 3.0% | `(-1267.8, -232.8, 127.2)` |
| `Restroom` | 24 | 2.9% | `(-3058.2, -910.0, 476.1)` |
| `SnipersNest` | 23 | 2.8% | `(-1815.3, 554.6, 270.5)` |

## 4. Clustered Pro Waypoint Variants

| Anchor Slot | Variant Coordinates | Pro Samples |
|---|---|---:|
| `t_a_split_1` | `-2168 -1278 396` | 24 |
| `t_mid_1` | `-1847 -1511 100` | 72 |
| `t_mid_2` | `-1834 -1063 115` | 62 |
| `t_mid_3` | `-1443 -988 37` | 17 |
| `t_b_main_1` | `-369 -785 36` | 88 |
| `t_b_main_2` | `-904 -912 27` | 63 |
| `t_b_main_3` | `-546 -1070 51` | 53 |
| `t_b_split_1` | `-1036 -945 14` | 48 |
| `t_b_split_2` | `-1310 -736 21` | 26 |
| `ct_push_a_1` | `-3637 -1419 503` | 17 |
| `ct_push_mid_1` | `-1926 -1314 244` | 45 |
| `ct_push_b_1` | `-1038 -498 90` | 55 |
| `ct_flank_1` | `-1778 -22 135` | 95 |
| `ct_flank_2` | `-1738 -303 160` | 92 |
| `ct_flank_3` | `-1463 -92 123` | 66 |
