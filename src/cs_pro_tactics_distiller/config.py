"""Map metadata, verified CS:GO Legacy base anchors, and tactical playbook keys."""

from __future__ import annotations

DATASET_REPO_ID = "ArnieRamesh/CounterStrike-Dataset"
DEFAULT_RELEASE = "1k"

SUPPORTED_MAPS: tuple[str, ...] = (
    "de_ancient",
    "de_anubis",
    "de_cache",
    "de_dust2",
    "de_inferno",
    "de_mirage",
    "de_nuke",
    "de_overpass",
)

FALLBACK_MAPS: tuple[str, ...] = (
    "de_vertigo",
    "de_train",
)

ANCHOR_KEYS: tuple[str, ...] = (
    "t_a_main",
    "t_a_split",
    "t_mid",
    "t_b_main",
    "t_b_split",
    "ct_push_a",
    "ct_push_mid",
    "ct_push_b",
    "ct_flank",
)

T_PLAYBOOK_KEYS: tuple[str, ...] = (
    "rush_a",
    "rush_b",
    "default_a",
    "default_b",
    "split_a",
    "split_b",
    "fake_a_to_b",
    "fake_b_to_a",
    "lurk_a",
    "lurk_b",
)

CT_PLAYBOOK_KEYS: tuple[str, ...] = (
    "standard",
    "push_a",
    "push_mid",
    "push_b",
    "stack_a",
    "stack_b",
    "mid_contest",
)

# Exact verified ground coordinates from CS:GO Legacy bot_tactics.cfg
BASE_ANCHORS: dict[str, dict[str, tuple[float, float, float]]] = {
    "de_mirage": {
        "t_a_main": (1087.0, -1017.0, -258.0),
        "t_a_split": (222.0, -2342.0, -40.0),
        "t_mid": (503.0, -665.0, -160.0),
        "t_b_main": (-1368.0, 816.0, -80.0),
        "t_b_split": (-606.0, 616.0, -79.0),
        "ct_push_a": (-529.0, -2304.0, -172.0),
        "ct_push_mid": (-496.0, -1428.0, -87.0),
        "ct_push_b": (-2000.0, -247.0, -159.0),
        "ct_flank": (360.0, -692.0, -162.0),
    },
    "de_inferno": {
        "t_a_main": (1126.0, 590.0, 119.0),
        "t_a_split": (1501.0, -366.0, 256.0),
        "t_mid": (476.0, 467.0, 84.0),
        "t_b_main": (271.0, 1668.0, 122.0),
        "t_b_split": (726.0, 216.0, 94.0),
        "ct_push_a": (1654.0, -109.0, 131.0),
        "ct_push_mid": (1471.0, 722.0, 138.0),
        "ct_push_b": (720.0, 2135.0, 136.0),
        "ct_flank": (1768.0, 1274.0, 160.0),
    },
    "de_dust2": {
        "t_a_main": (860.0, 790.0, 4.0),
        "t_a_split": (253.0, 1516.0, 2.0),
        "t_mid": (-275.0, 1345.0, -123.0),
        "t_b_main": (-1838.0, 982.0, 41.0),
        "t_b_split": (-556.0, 1368.0, -111.0),
        "ct_push_a": (1293.0, 1802.0, 1.0),
        "ct_push_mid": (516.0, 984.0, 1.0),
        "ct_push_b": (-1327.0, 2224.0, 2.0),
        "ct_flank": (-275.0, 1345.0, -122.0),
    },
    "de_nuke": {
        "t_a_main": (-54.0, -1131.0, -416.0),
        "t_a_split": (160.0, -1120.0, -416.0),
        "t_mid": (-246.0, -2018.0, -416.0),
        "t_b_main": (91.0, -292.0, -416.0),
        "t_b_split": (1326.0, -1900.0, -640.0),
        "ct_push_a": (655.0, -1071.0, -416.0),
        "ct_push_mid": (1282.0, -1310.0, -416.0),
        "ct_push_b": (1102.0, -196.0, -416.0),
        "ct_flank": (694.0, -1552.0, -640.0),
    },
    "de_overpass": {
        "t_a_main": (-3321.0, -359.0, 536.0),
        "t_a_split": (-2238.0, -886.0, 386.0),
        "t_mid": (-1731.0, -1186.0, 96.0),
        "t_b_main": (-628.0, -882.0, 17.0),
        "t_b_split": (-1319.0, -1080.0, 0.0),
        "ct_push_a": (-3846.0, -1221.0, 509.0),
        "ct_push_mid": (-2034.0, -1328.0, 303.0),
        "ct_push_b": (-856.0, -639.0, 96.0),
        "ct_flank": (-1716.0, -189.0, 128.0),
    },
    "de_ancient": {
        "t_a_main": (-1948.0, 217.0, 79.0),
        "t_a_split": (-965.0, -246.0, 91.0),
        "t_mid": (-1002.0, -852.0, 36.0),
        "t_b_main": (1160.0, -919.0, 8.0),
        "t_b_split": (320.0, -184.0, 162.0),
        "ct_push_a": (-1171.0, 993.0, 53.0),
        "ct_push_mid": (-521.0, 606.0, 162.0),
        "ct_push_b": (626.0, 400.0, 122.0),
        "ct_flank": (540.0, 293.0, 161.0),
    },
    "de_anubis": {
        "t_a_main": (1489.0, 939.0, -146.0),
        "t_a_split": (668.0, 1244.0, -88.0),
        "t_mid": (-200.0, 109.0, 0.0),
        "t_b_main": (-1552.0, -147.0, 32.0),
        "t_b_split": (-167.0, 292.0, -192.0),
        "ct_push_a": (1021.0, 2010.0, -192.0),
        "ct_push_mid": (166.0, 703.0, -29.0),
        "ct_push_b": (-838.0, 947.0, 41.0),
        "ct_flank": (-750.0, 403.0, -56.0),
    },
    "de_cache": {
        "t_a_main": (558.0, 1520.0, 1702.0),
        "t_a_split": (52.0, 267.0, 1613.0),
        "t_mid": (980.0, 121.0, 1613.0),
        "t_b_main": (794.0, -1465.0, 1615.0),
        "t_b_split": (623.0, -1040.0, 1614.0),
        "ct_push_a": (22.0, 1441.0, 1687.0),
        "ct_push_mid": (-321.0, 536.0, 1627.0),
        "ct_push_b": (-385.0, -1175.0, 1613.0),
        "ct_flank": (-161.0, 437.0, 1613.0),
    },
    "de_vertigo": {
        "t_a_main": (-1082.0, -12.0, 11488.0),
        "t_a_split": (-1002.0, -983.0, 11675.0),
        "t_mid": (-1691.0, -88.0, 11776.0),
        "t_b_main": (-2353.0, -625.0, 11488.0),
        "t_b_split": (-1716.0, -296.0, 11791.0),
        "ct_push_a": (-587.0, -528.0, 11799.0),
        "ct_push_mid": (-1188.0, 359.0, 11776.0),
        "ct_push_b": (-2231.0, 536.0, 11751.0),
        "ct_flank": (-1408.0, 919.0, 11776.0),
    },
    "de_train": {
        "t_a_main": (-684.0, 1390.0, -220.0),
        "t_a_split": (1175.0, 1536.0, -227.0),
        "t_mid": (-611.0, -204.0, 16.0),
        "t_b_main": (-1160.0, -1136.0, -96.0),
        "t_b_split": (-944.0, 302.0, 16.0),
        "ct_push_a": (838.0, 64.0, -152.0),
        "ct_push_mid": (-507.0, -362.0, -216.0),
        "ct_push_b": (-344.0, -1063.0, -352.0),
        "ct_flank": (1241.0, 412.0, -216.0),
    },
}

# Mid / contested zone callout substring hints (case-insensitive)
MID_CALLOUT_HINTS: tuple[str, ...] = (
    "mid",
    "cat",
    "conn",
    "short",
    "underpass",
    "window",
    "sniper",
    "outside",
    "secret",
    "water",
    "canal",
    "donut",
    "jaguar",
    "bridge",
    "fountain",
    "playground",
    "banana",
    "topofmid",
)
