# de_inferno — Pro Tactical Distillation Report

- **Source**: CounterStrike-25K (1k release)
- **Events Analyzed**: 39 matches / 759 rounds
- **64Hz States Sampled**: 10 matches / 186 rounds

## 1. Round Tempo & Bomb Site Splits

- **Total Plants**: 424 (55.9% of rounds) — **Bombsite A**: 193 (45.5%) vs **Bombsite B**: 231 (54.5%)
- **Plant Timing (from freeze end)**: p25 = `54.13s`, median = `74.49s`, p75 = `94.96s`
- **Tempo Buckets**: Fast (`<30s`) = `1.2%`, Mid (`30-65s`) = `38.0%`, Late (`>=65s`) = `60.8%`
- **First Blood Median**: `26.73s` | **T Win Rate**: `46.1%`
- **Utility / Round**: Smoke `5.86`, Flash `5.47`, Molotov `5.26`, HE `4.47`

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
| `fake_a_to_b` | 9 | 8 |
| `fake_b_to_a` | 8 | 7 |
| `lurk_a` | 6 | 5 |
| `lurk_b` | 7 | 5 |

### CT Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `standard` | 17 | 13 |
| `push_a` | 20 | 18 |
| `push_mid` | 15 | 12 |
| `push_b` | 20 | 16 |
| `stack_a` | 6 | 18 |
| `stack_b` | 6 | 11 |
| `mid_contest` | 16 | 12 |

## 3. Top Pro Callouts (t=+15s)

### T Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `SecondMid` | 216 | 24.1% | `(596.0, -39.7, 92.1)` |
| `Banana` | 181 | 20.2% | `(190.6, 1413.2, 112.3)` |
| `TRamp` | 171 | 19.1% | `(-143.5, 874.1, 49.5)` |
| `Middle` | 123 | 13.7% | `(376.7, 702.2, 86.0)` |
| `LowerMid` | 58 | 6.5% | `(-476.5, 653.7, -0.1)` |
| `BackAlley` | 50 | 5.6% | `(809.8, -524.4, 90.1)` |
| `Underpass` | 34 | 3.8% | `(292.0, 614.3, 17.2)` |
| `Bridge` | 29 | 3.2% | `(-362.2, -72.5, 199.8)` |
| `Apartments` | 25 | 2.8% | `(391.5, -573.7, 101.3)` |
| `TopofMid` | 5 | 0.6% | `(1384.2, 577.4, 129.4)` |

### CT Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `BombsiteB` | 209 | 23.0% | `(713.9, 2690.2, 158.3)` |
| `Banana` | 189 | 20.8% | `(641.7, 1976.5, 142.2)` |
| `TopofMid` | 143 | 15.8% | `(1417.8, 622.6, 142.5)` |
| `Apartments` | 110 | 12.1% | `(1606.3, -74.5, 223.4)` |
| `BombsiteA` | 86 | 9.5% | `(1873.3, 153.7, 163.2)` |
| `Arch` | 82 | 9.0% | `(1680.2, 1172.9, 168.9)` |
| `CTSpawn` | 22 | 2.4% | `(1883.8, 2184.2, 148.6)` |
| `Ruins` | 21 | 2.3% | `(1216.3, 2796.0, 131.8)` |
| `Quad` | 18 | 2.0% | `(1457.2, -50.7, 163.7)` |
| `Balcony` | 11 | 1.2% | `(2008.2, -196.1, 275.4)` |

## 4. Clustered Pro Waypoint Variants

| Anchor Slot | Variant Coordinates | Pro Samples |
|---|---|---:|
| `t_a_main_1` | `995 321 127` | 53 |
| `t_a_main_2` | `865 621 100` | 48 |
| `t_a_main_3` | `1288 586 125` | 43 |
| `t_a_split_1` | `1230 -320 249` | 54 |
| `t_a_split_2` | `1635 -324 257` | 17 |
| `t_mid_1` | `272 646 58` | 155 |
| `t_mid_2` | `687 631 96` | 51 |
| `t_mid_3` | `811 260 100` | 49 |
| `t_b_main_1` | `119 1381 110` | 135 |
| `t_b_main_2` | `413 1911 143` | 72 |
| `t_b_split_1` | `703 -55 83` | 79 |
| `t_b_split_2` | `825 205 110` | 68 |
| `t_b_split_3` | `778 522 96` | 45 |
| `ct_push_a_1` | `1535 -49 138` | 68 |
| `ct_push_a_2` | `1844 65 144` | 53 |
| `ct_push_a_3` | `1462 147 137` | 43 |
| `ct_push_mid_1` | `1402 380 134` | 64 |
| `ct_push_mid_2` | `1558 1073 162` | 57 |
| `ct_push_b_1` | `781 2362 139` | 136 |
| `ct_push_b_2` | `784 1996 142` | 134 |
| `ct_push_b_3` | `480 1963 151` | 95 |
| `ct_flank_1` | `1541 1157 171` | 146 |
| `ct_flank_2` | `1972 1102 173` | 21 |
