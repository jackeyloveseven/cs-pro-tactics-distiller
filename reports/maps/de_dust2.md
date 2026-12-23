# de_dust2 — Pro Tactical Distillation Report

- **Source**: CounterStrike-25K (1k release)
- **Events Analyzed**: 40 matches / 804 rounds
- **64Hz States Sampled**: 10 matches / 183 rounds

## 1. Round Tempo & Bomb Site Splits

- **Total Plants**: 436 (54.2% of rounds) — **Bombsite A**: 257 (58.9%) vs **Bombsite B**: 179 (41.1%)
- **Plant Timing (from freeze end)**: p25 = `51.14s`, median = `70.81s`, p75 = `90.55s`
- **Tempo Buckets**: Fast (`<30s`) = `3.9%`, Mid (`30-65s`) = `40.4%`, Late (`>=65s`) = `55.7%`
- **First Blood Median**: `24.09s` | **T Win Rate**: `50.2%`
- **Utility / Round**: Smoke `5.61`, Flash `6.62`, Molotov `4.34`, HE `3.06`

## 2. Distilled Playbook Probabilities (Sum = 100)

### T Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `rush_a` | 5 | 17 |
| `rush_b` | 5 | 13 |
| `default_a` | 15 | 6 |
| `default_b` | 12 | 5 |
| `split_a` | 18 | 19 |
| `split_b` | 13 | 14 |
| `fake_a_to_b` | 8 | 7 |
| `fake_b_to_a` | 10 | 8 |
| `lurk_a` | 8 | 6 |
| `lurk_b` | 6 | 5 |

### CT Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `standard` | 20 | 16 |
| `push_a` | 21 | 16 |
| `push_mid` | 19 | 14 |
| `push_b` | 11 | 10 |
| `stack_a` | 7 | 20 |
| `stack_b` | 6 | 13 |
| `mid_contest` | 16 | 11 |

## 3. Top Pro Callouts (t=+15s)

### T Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `OutsideLong` | 192 | 22.2% | `(362.6, -17.3, 8.3)` |
| `UpperTunnel` | 182 | 21.0% | `(-1644.5, 1147.3, 45.0)` |
| `LongDoors` | 158 | 18.2% | `(739.7, 752.2, 5.0)` |
| `TopofMid` | 148 | 17.1% | `(-335.8, 36.5, 7.4)` |
| `TunnelStairs` | 51 | 5.9% | `(-1142.1, 1155.9, -36.3)` |
| `LowerTunnel` | 41 | 4.7% | `(-910.9, 1382.2, -108.5)` |
| `TSpawn` | 25 | 2.9% | `(-367.8, -647.0, 87.5)` |
| `OutsideTunnel` | 24 | 2.8% | `(-1717.9, 445.2, 29.6)` |
| `Middle` | 15 | 1.7% | `(-383.3, 1186.8, -68.2)` |
| `Catwalk` | 12 | 1.4% | `(-132.4, 1119.1, 3.8)` |

### CT Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `BombsiteB` | 195 | 22.2% | `(-1785.3, 2347.9, 26.2)` |
| `LongA` | 162 | 18.5% | `(1393.5, 1481.3, -0.3)` |
| `MidDoors` | 115 | 13.1% | `(-550.8, 2127.6, -105.4)` |
| `UnderA` | 69 | 7.9% | `(901.4, 2219.3, 14.2)` |
| `Catwalk` | 55 | 6.3% | `(-39.8, 1376.6, 3.5)` |
| `ShortStairs` | 54 | 6.2% | `(328.8, 1565.4, 32.8)` |
| `LongDoors` | 39 | 4.4% | `(930.1, 960.8, 4.7)` |
| `BDoors` | 30 | 3.4% | `(-1098.2, 2348.2, 5.4)` |
| `LowerTunnel` | 25 | 2.8% | `(-800.3, 1414.9, -106.0)` |
| `CTSpawn` | 21 | 2.4% | `(82.7, 2160.5, -121.7)` |

## 4. Clustered Pro Waypoint Variants

| Anchor Slot | Variant Coordinates | Pro Samples |
|---|---|---:|
| `t_a_main_1` | `1015 981 12` | 82 |
| `t_a_main_2` | `638 579 3` | 80 |
| `t_a_main_3` | `692 983 5` | 53 |
| `t_a_split_1` | `-69 1357 0` | 45 |
| `t_mid_1` | `-337 1238 -84` | 43 |
| `t_mid_2` | `-529 1424 -112` | 38 |
| `t_mid_3` | `-379 1628 -118` | 35 |
| `t_b_main_1` | `-1662 942 36` | 110 |
| `t_b_main_2` | `-1711 1245 38` | 58 |
| `t_b_main_3` | `-2000 1229 36` | 40 |
| `t_b_split_1` | `-459 1514 -115` | 66 |
| `t_b_split_2` | `-867 1405 -108` | 49 |
| `t_b_split_3` | `-346 1228 -85` | 44 |
| `ct_push_a_1` | `1216 2084 3` | 67 |
| `ct_push_a_2` | `1458 1478 -2` | 49 |
| `ct_push_a_3` | `1447 1824 6` | 26 |
| `ct_push_mid_1` | `748 912 5` | 47 |
| `ct_push_b_1` | `-1088 2308 -6` | 55 |
| `ct_push_b_2` | `-1517 2102 2` | 43 |
| `ct_push_b_3` | `-1572 2515 9` | 17 |
| `ct_flank_1` | `-420 1646 -121` | 48 |
| `ct_flank_2` | `-568 1431 -114` | 24 |
| `ct_flank_3` | `-353 1182 -89` | 18 |
