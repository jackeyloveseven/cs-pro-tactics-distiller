# de_mirage — Pro Tactical Distillation Report

- **Source**: CounterStrike-25K (1k release)
- **Events Analyzed**: 40 matches / 879 rounds
- **64Hz States Sampled**: 10 matches / 201 rounds

## 1. Round Tempo & Bomb Site Splits

- **Total Plants**: 396 (45.1% of rounds) — **Bombsite A**: 247 (62.4%) vs **Bombsite B**: 149 (37.6%)
- **Plant Timing (from freeze end)**: p25 = `41.19s`, median = `63.57s`, p75 = `83.18s`
- **Tempo Buckets**: Fast (`<30s`) = `4.3%`, Mid (`30-65s`) = `47.2%`, Late (`>=65s`) = `48.5%`
- **First Blood Median**: `24.14s` | **T Win Rate**: `41.2%`
- **Utility / Round**: Smoke `5.87`, Flash `5.46`, Molotov `4.82`, HE `3.15`

## 2. Distilled Playbook Probabilities (Sum = 100)

### T Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `rush_a` | 6 | 18 |
| `rush_b` | 5 | 12 |
| `default_a` | 15 | 6 |
| `default_b` | 10 | 5 |
| `split_a` | 20 | 20 |
| `split_b` | 13 | 14 |
| `fake_a_to_b` | 6 | 6 |
| `fake_b_to_a` | 8 | 7 |
| `lurk_a` | 10 | 7 |
| `lurk_b` | 7 | 5 |

### CT Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `standard` | 21 | 18 |
| `push_a` | 9 | 10 |
| `push_mid` | 21 | 17 |
| `push_b` | 11 | 10 |
| `stack_a` | 7 | 14 |
| `stack_b` | 6 | 14 |
| `mid_contest` | 25 | 17 |

## 3. Top Pro Callouts (t=+15s)

### T Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `TopofMid` | 177 | 18.4% | `(295.6, -375.9, -161.1)` |
| `BackAlley` | 162 | 16.8% | `(-570.5, 580.8, -96.6)` |
| `PalaceAlley` | 132 | 13.7% | `(781.1, -1353.7, -210.5)` |
| `PalaceInterior` | 126 | 13.1% | `(601.8, -2073.3, -56.4)` |
| `SideAlley` | 106 | 11.0% | `(388.7, 295.0, -236.7)` |
| `Underpass` | 84 | 8.7% | `(-842.6, 372.1, -320.7)` |
| `TRamp` | 51 | 5.3% | `(377.8, -1636.4, -202.5)` |
| `Apartments` | 34 | 3.5% | `(-1241.7, 678.6, -66.2)` |
| `Catwalk` | 21 | 2.2% | `(-421.1, -319.2, -165.7)` |
| `Middle` | 20 | 2.1% | `(-328.2, -752.7, -225.8)` |

### CT Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `BombsiteA` | 207 | 21.3% | `(-412.4, -1878.3, -162.7)` |
| `Catwalk` | 96 | 9.9% | `(-870.2, -37.1, -168.5)` |
| `SnipersNest` | 96 | 9.9% | `(-1193.3, -744.7, -160.3)` |
| `Truck` | 94 | 9.7% | `(-2186.6, 737.2, -101.0)` |
| `BombsiteB` | 85 | 8.8% | `(-1911.7, 389.4, -155.1)` |
| `CTSpawn` | 85 | 8.8% | `(-1166.7, -1618.9, -168.8)` |
| `Underpass` | 50 | 5.1% | `(-932.5, -28.3, -248.6)` |
| `Middle` | 50 | 5.1% | `(-545.7, -716.5, -240.1)` |
| `Connector` | 47 | 4.8% | `(-656.3, -1070.5, -186.4)` |
| `Stairs` | 47 | 4.8% | `(-509.1, -1505.1, -58.6)` |

## 4. Clustered Pro Waypoint Variants

| Anchor Slot | Variant Coordinates | Pro Samples |
|---|---|---:|
| `t_a_main_1` | `1188 -1077 -232` | 51 |
| `t_a_main_2` | `829 -1115 -258` | 22 |
| `t_a_split_1` | `350 -2183 -40` | 43 |
| `t_a_split_2` | `547 -2196 -39` | 38 |
| `t_a_split_3` | `74 -2248 -40` | 37 |
| `t_mid_1` | `386 -397 -162` | 51 |
| `t_mid_2` | `145 -745 -167` | 42 |
| `t_b_main_1` | `-1094 619 -76` | 38 |
| `t_b_main_2` | `-1694 725 -55` | 19 |
| `t_b_split_1` | `-832 588 -80` | 93 |
| `t_b_split_2` | `-251 558 -79` | 63 |
| `t_b_split_3` | `-523 538 -91` | 51 |
| `ct_push_a_1` | `-789 -2212 -175` | 64 |
| `ct_push_a_2` | `-314 -2168 -174` | 34 |
| `ct_push_a_3` | `-418 -2364 -165` | 31 |
| `ct_push_mid_1` | `-591 -1242 -163` | 100 |
| `ct_push_mid_2` | `-494 -1523 -78` | 88 |
| `ct_push_mid_3` | `-779 -1388 -165` | 84 |
| `ct_push_b_1` | `-1961 -485 -153` | 38 |
| `ct_push_b_2` | `-2105 -44 -162` | 26 |
