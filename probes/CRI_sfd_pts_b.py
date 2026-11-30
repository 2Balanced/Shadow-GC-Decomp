"""fn_803FBB88 bool test (sfd_pts.c, wave 46 c7)."""
OLD = "    if (TimeInfoHas(hn, 1)) {\n        ti->f_8A0 = 1;"
ALTS = {"b": (OLD, [
"    if ((fn_803FDCE8(hn, 1) != 0) != 0) {\n        ti->f_8A0 = 1;",
"    if ((fn_803FDCE8(hn, 1) != 0 ? 1 : 0) != 0) {\n        ti->f_8A0 = 1;",
"    if (TimeInfoHas(hn, 1) != 0) {\n        ti->f_8A0 = 1;",
"    if (TimeInfoHas(hn, 1) == 1) {\n        ti->f_8A0 = 1;",
"    on1 = fn_803FDCE8(hn, 1) != 0;\n    if (on1) {\n        ti->f_8A0 = 1;",
"    if (!!fn_803FDCE8(hn, 1)) {\n        ti->f_8A0 = 1;",
])}
ALTS["d"] = ("    s32 on3;\n    s32 on2;\n", ["    s32 on3;\n    s32 on2;\n    s32 on1;\n"])
