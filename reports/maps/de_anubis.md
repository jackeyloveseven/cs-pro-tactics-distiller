# de_anubis — Pro Tactical Distillation Report

- **Source**: CounterStrike-25K (1k release)
- **Events Analyzed**: 37 matches / 798 rounds
- **64Hz States Sampled**: 10 matches / 222 rounds

## 1. Round Tempo & Bomb Site Splits

- **Total Plants**: 483 (60.5% of rounds) — **Bombsite A**: 210 (43.5%) vs **Bombsite B**: 273 (56.5%)
- **Plant Timing (from freeze end)**: p25 = `47.7s`, median = `66.56s`, p75 = `86.89s`
- **Tempo Buckets**: Fast (`<30s`) = `3.9%`, Mid (`30-65s`) = `43.5%`, Late (`>=65s`) = `52.6%`
- **First Blood Median**: `24.98s` | **T Win Rate**: `54.1%`
- **Utility / Round**: Smoke `5.89`, Flash `5.18`, Molotov `5.09`, HE `3.81`

## 2. Distilled Playbook Probabilities (Sum = 100)

### T Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `rush_a` | 5 | 13 |
| `rush_b` | 5 | 16 |
| `default_a` | 11 | 5 |
| `default_b` | 13 | 6 |
| `split_a` | 14 | 15 |
| `split_b` | 17 | 18 |
| `fake_a_to_b` | 10 | 9 |
| `fake_b_to_a` | 9 | 7 |
| `lurk_a` | 7 | 5 |
| `lurk_b` | 9 | 6 |

### CT Side Playbooks
| Playbook | Full-Buy Weight | Low-Buy Weight |
|---|---:|---:|
| `standard` | 18 | 12 |
| `push_a` | 16 | 12 |
| `push_mid` | 19 | 15 |
| `push_b` | 17 | 13 |
| `stack_a` | 7 | 19 |
| `stack_b` | 6 | 18 |
| `mid_contest` | 17 | 11 |

## 3. Top Pro Callouts (t=+15s)

### T Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `Canal` | 229 | 21.0% | `(681.4, 369.4, -159.0)` |
| `Bridge` | 194 | 17.8% | `(-207.1, -178.8, 6.3)` |
| `OutsideLong` | 164 | 15.0% | `(-1425.0, -47.7, 14.5)` |
| `Ruins` | 164 | 15.0% | `(-967.9, -662.0, 78.9)` |
| `TSideUpper` | 127 | 11.6% | `(1364.2, 335.6, -0.5)` |
| `Street` | 88 | 8.1% | `(638.2, -467.8, -13.5)` |
| `TStairs` | 70 | 6.4% | `(791.0, -121.8, -87.5)` |
| `Middle` | 19 | 1.7% | `(207.1, 914.3, -16.9)` |
| `Main` | 15 | 1.4% | `(1487.6, 902.5, -150.0)` |
| `BombsiteB` | 9 | 0.8% | `(-1222.3, 488.1, 1.1)` |

### CT Opening Positions @ t=+15s
| Callout | Samples | Share | Mean XYZ |
|---|---:|---:|---|
| `BombsiteB` | 240 | 22.7% | `(-1093.1, 552.9, -2.4)` |
| `Middle` | 190 | 17.9% | `(198.2, 1036.7, -14.4)` |
| `Main` | 144 | 13.6% | `(1604.8, 1259.1, -147.1)` |
| `Connector` | 109 | 10.3% | `(-749.9, 238.5, -71.0)` |
| `BombsiteA` | 62 | 5.9% | `(1277.0, 1693.2, -146.8)` |
| `Walkway` | 55 | 5.2% | `(801.9, 1442.4, -75.4)` |
| `Canal` | 54 | 5.1% | `(240.9, 252.7, -153.9)` |
| `BackofB` | 42 | 4.0% | `(-661.1, 590.5, 37.9)` |
| `MidDoors` | 42 | 4.0% | `(184.0, 515.0, -21.2)` |
| `PalaceInterior` | 27 | 2.5% | `(-406.4, 1311.5, 50.5)` |

## 4. Clustered Pro Waypoint Variants

| Anchor Slot | Variant Coordinates | Pro Samples |
|---|---|---:|
| `t_a_main_1` | `1177 769 -141` | 61 |
| `t_a_main_2` | `1620 1130 -142` | 31 |
| `t_a_split_1` | `284 1188 -29` | 27 |
| `t_mid_1` | `-369 -146 1` | 96 |
| `t_mid_2` | `-53 -137 -1` | 67 |
| `t_mid_3` | `-76 317 0` | 42 |
| `t_b_main_1` | `-1443 10 12` | 78 |
| `t_b_main_2` | `-1283 -276 33` | 77 |
| `t_b_main_3` | `-1724 48 20` | 69 |
| `t_b_split_1` | `-372 220 -123` | 35 |
| `t_b_split_2` | `164 262 -157` | 34 |
| `ct_push_a_1` | `928 1742 -128` | 47 |
| `ct_push_mid_1` | `231 873 -18` | 107 |
| `ct_push_mid_2` | `14 823 1` | 91 |
| `ct_push_mid_3` | `183 479 -25` | 69 |
| `ct_push_b_1` | `-1071 921 11` | 136 |
| `ct_push_b_2` | `-819 674 19` | 135 |
| `ct_push_b_3` | `-714 1129 42` | 49 |
| `ct_flank_1` | `-754 256 -71` | 216 |
| `ct_flank_2` | `-940 514 -9` | 181 |
| `ct_flank_3` | `-658 596 32` | 78 |
