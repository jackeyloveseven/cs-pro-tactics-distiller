# de_ancient — Pro Tactical Distillation Report

- **Source**: CounterStrike-25K (1k release)
- **Events Analyzed**: 45 matches / 938 rounds
- **64Hz States Sampled**: 10 matches / 179 rounds

## 1. Round Tempo & Bomb Site Splits

- **Total Plants**: 535 (57.0% of rounds) — **Bombsite A**: 239 (44.7%) vs **Bombsite B**: 296 (55.3%)
- **Plant Timing (from freeze end)**: p25 = `37.56s`, median = `53.06s`, p75 = `76.3s`
- **Tempo Buckets**: Fast (`<30s`) = `10.1%`, Mid (`30-65s`) = `53.8%`, Late (`>=65s`) = `36.1%`
- **First Blood Median**: `20.57s` | **T Win Rate**: `46.6%`
- **Utility / Round**: Smoke `6.07`, Flash `5.95`, Molotov `5.23`, HE `4.11`

## 2. Distilled Playbook Probabilities (Sum = 100)

### T Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `rush_a` | 6 | 15 |
| `rush_b` | 7 | 18 |
| `default_a` | 10 | 5 |
| `default_b` | 12 | 6 |
| `split_a` | 15 | 15 |
| `split_b` | 18 | 17 |
| `fake_a_to_b` | 8 | 6 |
| `fake_b_to_a` | 7 | 6 |
| `lurk_a` | 8 | 6 |
| `lurk_b` | 9 | 6 |

### CT Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `standard` | 20 | 16 |
| `push_a` | 11 | 11 |
| `push_mid` | 21 | 14 |
| `push_b` | 18 | 13 |
| `stack_a` | 6 | 14 |
| `stack_b` | 6 | 23 |
| `mid_contest` | 18 | 9 |

## 3. Top Pro Callouts (t=+15s)

### T Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `Outside` | 246 | 29.1% | `(-1298.8, -1133.4, 6.2)` |
| `TSideLower` | 118 | 14.0% | `(958.6, -740.4, 43.5)` |
| `Ruins` | 98 | 11.6% | `(1039.5, -1204.9, 7.1)` |
| `MainHall` | 85 | 10.1% | `(-1873.1, -259.1, 78.7)` |
| `Middle` | 82 | 9.7% | `(-665.1, -683.0, 46.8)` |
| `TSideUpper` | 66 | 7.8% | `(285.0, -791.2, 146.1)` |
| `Ramp` | 35 | 4.1% | `(1247.5, -582.0, 36.8)` |
| `TSpawn` | 35 | 4.1% | `(-652.4, -1919.0, -146.3)` |
| `BombsiteB` | 27 | 3.2% | `(1027.7, 1.6, 132.5)` |
| `Water` | 15 | 1.8% | `(591.5, -1747.7, -118.4)` |

### CT Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `BombsiteB` | 169 | 19.8% | `(942.0, 76.4, 132.2)` |
| `Middle` | 141 | 16.5% | `(-612.0, -415.8, 70.2)` |
| `SideEntrance` | 134 | 15.7% | `(396.6, -316.1, 175.6)` |
| `Alley` | 94 | 11.0% | `(751.7, 725.2, 118.3)` |
| `House` | 94 | 11.0% | `(-463.1, 612.5, 136.5)` |
| `BombsiteA` | 85 | 10.0% | `(-1716.2, 782.8, 79.2)` |
| `SideHall` | 62 | 7.3% | `(-1290.9, -75.1, 103.6)` |
| `MainHall` | 26 | 3.0% | `(-2023.5, -119.9, 79.7)` |
| `CTSpawn` | 21 | 2.5% | `(-469.2, 1184.0, 58.6)` |
| `TSideUpper` | 18 | 2.1% | `(102.2, -750.1, 154.4)` |

## 4. Clustered Pro Waypoint Variants

| Anchor Slot | Variant Coordinates | Pro Samples |
|---|---|---:|
| `t_a_main_1` | `-2056 150 80` | 44 |
| `t_a_main_2` | `-1818 -18 82` | 42 |
| `t_a_main_3` | `-1962 458 78` | 30 |
| `t_a_split_1` | `-787 -233 75` | 27 |
| `t_a_split_2` | `-933 -650 48` | 24 |
| `t_mid_1` | `-843 -750 40` | 82 |
| `t_mid_2` | `-1145 -913 40` | 81 |
| `t_mid_3` | `-1198 -1120 2` | 63 |
| `t_b_main_1` | `1064 -1028 8` | 117 |
| `t_b_main_2` | `1170 -704 17` | 90 |
| `t_b_main_3` | `918 -725 39` | 57 |
| `t_b_split_1` | `155 -473 172` | 36 |
| `ct_push_a_1` | `-1406 941 79` | 40 |
| `ct_push_a_2` | `-985 1123 73` | 32 |
| `ct_push_mid_1` | `-504 702 134` | 80 |
| `ct_push_mid_2` | `-507 351 168` | 45 |
| `ct_push_mid_3` | `-229 831 79` | 37 |
| `ct_push_b_1` | `581 148 148` | 95 |
| `ct_push_b_2` | `785 335 131` | 64 |
| `ct_push_b_3` | `661 710 120` | 48 |
| `ct_flank_1` | `685 173 140` | 94 |
| `ct_flank_2` | `704 513 129` | 52 |
| `ct_flank_3` | `476 40 161` | 51 |
