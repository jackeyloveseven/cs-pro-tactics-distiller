# de_cache — Pro Tactical Distillation Report

- **Source**: CounterStrike-25K (1k release)
- **Events Analyzed**: 39 matches / 805 rounds
- **64Hz States Sampled**: 10 matches / 191 rounds

## 1. Round Tempo & Bomb Site Splits

- **Total Plants**: 441 (54.8% of rounds) — **Bombsite A**: 245 (55.6%) vs **Bombsite B**: 196 (44.4%)
- **Plant Timing (from freeze end)**: p25 = `45.28s`, median = `62.59s`, p75 = `87.48s`
- **Tempo Buckets**: Fast (`<30s`) = `3.4%`, Mid (`30-65s`) = `50.1%`, Late (`>=65s`) = `46.5%`
- **First Blood Median**: `24.83s` | **T Win Rate**: `47.7%`
- **Utility / Round**: Smoke `6.2`, Flash `5.33`, Molotov `4.55`, HE `3.25`

## 2. Distilled Playbook Probabilities (Sum = 100)

### T Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `rush_a` | 5 | 16 |
| `rush_b` | 5 | 13 |
| `default_a` | 13 | 6 |
| `default_b` | 11 | 5 |
| `split_a` | 19 | 19 |
| `split_b` | 15 | 16 |
| `fake_a_to_b` | 8 | 7 |
| `fake_b_to_a` | 9 | 7 |
| `lurk_a` | 8 | 6 |
| `lurk_b` | 7 | 5 |

### CT Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `standard` | 19 | 16 |
| `push_a` | 14 | 15 |
| `push_mid` | 22 | 15 |
| `push_b` | 13 | 14 |
| `stack_a` | 6 | 19 |
| `stack_b` | 6 | 13 |
| `mid_contest` | 20 | 8 |

## 3. Top Pro Callouts (t=+15s)

### T Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `BHalls` | 174 | 18.9% | `(993.3, -885.8, 1613.7)` |
| `OutsideA` | 157 | 17.0% | `(1262.2, 620.7, 1631.7)` |
| `Garage` | 109 | 11.8% | `(1239.7, 204.4, 1622.3)` |
| `AMain` | 85 | 9.2% | `(609.9, 1145.6, 1702.0)` |
| `AHalls` | 69 | 7.5% | `(988.4, 1877.5, 1701.9)` |
| `AStairs` | 64 | 6.9% | `(765.3, 698.5, 1690.8)` |
| `SunRoom` | 59 | 6.4% | `(895.8, -1282.4, 1616.2)` |
| `LongA` | 52 | 5.6% | `(1250.8, 1378.0, 1689.2)` |
| `Mid` | 32 | 3.5% | `(568.0, 186.1, 1655.8)` |
| `BMain` | 22 | 2.4% | `(427.1, -901.6, 1611.3)` |

### CT Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `BombsiteB` | 135 | 14.5% | `(-117.5, -933.2, 1637.3)` |
| `Highway` | 99 | 10.7% | `(-159.1, 667.6, 1661.8)` |
| `Mid` | 98 | 10.5% | `(-17.6, 289.3, 1629.4)` |
| `BombsiteA` | 88 | 9.5% | `(-30.1, 1717.6, 1701.5)` |
| `Checkers` | 84 | 9.0% | `(105.2, -344.4, 1620.8)` |
| `Connector` | 44 | 4.7% | `(-520.8, 83.6, 1661.2)` |
| `Sandbags` | 39 | 4.2% | `(32.5, -93.0, 1630.9)` |
| `Quad` | 39 | 4.2% | `(-324.3, 2197.7, 1698.3)` |
| `ForkLift` | 37 | 4.0% | `(256.6, 1371.8, 1686.9)` |
| `Headshot` | 32 | 3.4% | `(-374.9, -1174.9, 1620.5)` |

## 4. Clustered Pro Waypoint Variants

| Anchor Slot | Variant Coordinates | Pro Samples |
|---|---|---:|
| `t_a_main_1` | `574 1270 1704` | 70 |
| `t_a_main_2` | `468 1639 1701` | 34 |
| `t_a_main_3` | `798 1555 1703` | 29 |
| `t_a_split_1` | `393 237 1608` | 24 |
| `t_mid_1` | `1173 -10 1613` | 119 |
| `t_mid_2` | `1012 457 1623` | 75 |
| `t_mid_3` | `742 -49 1646` | 37 |
| `t_b_main_1` | `998 -1192 1618` | 83 |
| `t_b_main_2` | `837 -1355 1623` | 62 |
| `t_b_main_3` | `686 -1158 1612` | 36 |
| `t_b_split_1` | `874 -1233 1616` | 147 |
| `t_b_split_2` | `833 -880 1612` | 70 |
| `t_b_split_3` | `439 -888 1615` | 61 |
| `ct_push_a_1` | `251 1438 1688` | 93 |
| `ct_push_a_2` | `-253 1303 1687` | 70 |
| `ct_push_a_3` | `-199 1722 1689` | 23 |
| `ct_push_mid_1` | `-158 496 1641` | 174 |
| `ct_push_mid_2` | `-214 782 1666` | 65 |
| `ct_push_mid_3` | `-321 228 1636` | 30 |
| `ct_push_b_1` | `-162 -1297 1662` | 62 |
| `ct_push_b_2` | `-535 -892 1614` | 56 |
| `ct_flank_1` | `-94 512 1650` | 121 |
| `ct_flank_2` | `-253 302 1622` | 74 |
| `ct_flank_3` | `-238 679 1650` | 66 |
