SCORE = ["fn_803FD660"]
A = "    SfdHn **pp = lbl_805CABA8.hn;\n    SfdHn *hn;\n    s32 i;\n"
REPL = {}
REPL["base"] = []
REPL["a"] = [(A, "    SfdHn **pp = lbl_805CABA8.hn;\n    s32 i;\n    SfdHn *hn;\n")]
REPL["b"] = [(A, "    s32 i;\n    SfdHn **pp = lbl_805CABA8.hn;\n    SfdHn *hn;\n")]
REPL["c"] = [(A, "    SfdHn *hn;\n    SfdHn **pp = lbl_805CABA8.hn;\n    s32 i;\n")]
D = "    SfdTimeSrc src;\n    s32 st;\n    s32 t;\n    s32 unit;\n"
import itertools
for perm in itertools.permutations(["st", "t", "unit"]):
    REPL["a_" + "".join(x[0] for x in perm)] = REPL["a"] + [(D, "    SfdTimeSrc src;\n" + "".join("    s32 %s;\n" % x for x in perm))]
B = REPL["a_uts"]
S = "        src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];\n        if (src == NULL) {\n            src = fn_803FD330;\n        }\n        src(hn, &t, &unit);\n"
REPL["t1"] = B + [(S, "        src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];\n        if (src == NULL) {\n            src = (SfdTimeSrc)fn_803FD330;\n        }\n        src(hn, &t, &unit);\n")]
REPL["t2"] = B + [(S, "        src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];\n        src = (src != NULL) ? src : fn_803FD330;\n        src(hn, &t, &unit);\n")]
REPL["t3"] = B + [(S, "        src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];\n        if (src == NULL) {\n            src = &fn_803FD330;\n        }\n        (*src)(hn, &t, &unit);\n")]
REPL["t4"] = B + [(S, "        if ((src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)]) == NULL) {\n            src = fn_803FD330;\n        }\n        src(hn, &t, &unit);\n")]
REPL["t5"] = B + [(S, "        src = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];\n        if (src == NULL) {\n            src = fn_803FD330;\n            src(hn, &t, &unit);\n        } else {\n            src(hn, &t, &unit);\n        }\n")]
REPL["t6"] = B + [(S, "        {\n            SfdTimeSrc f = (SfdTimeSrc)hn->f_0D30[fn_803FC0D8(hn, 0xF)];\n            if (f == NULL) {\n                f = fn_803FD330;\n            }\n            f(hn, &t, &unit);\n        }\n")]
REPL["v1"] = B + [("    SfdTimeSrc src;\n", "    void (*src)(SfdHn *, s32 *, s32 *);\n"), ("        src = (SfdTimeSrc)hn->f_0D30", "        src = (void (*)(SfdHn *, s32 *, s32 *))hn->f_0D30"), ("            src = fn_803FD330;\n", "            src = (void (*)(SfdHn *, s32 *, s32 *))fn_803FD330;\n")]
REPL["v2"] = B + [("    SfdTimeSrc src;\n", "    void *src;\n"), ("        src = (SfdTimeSrc)hn->f_0D30", "        src = (void *)hn->f_0D30"), ("            src = fn_803FD330;\n", "            src = (void *)fn_803FD330;\n"), ("        src(hn, &t, &unit);\n", "        ((SfdTimeSrc)src)(hn, &t, &unit);\n")]
REPL["v3"] = B + [("    SfdTimeSrc src;\n", "    s32 src;\n"), ("        src = (SfdTimeSrc)hn->f_0D30", "        src = hn->f_0D30"), ("        if (src == NULL) {\n            src = fn_803FD330;\n", "        if (src == 0) {\n            src = (s32)fn_803FD330;\n"), ("        src(hn, &t, &unit);\n", "        ((SfdTimeSrc)src)(hn, &t, &unit);\n")]
REPL["v4"] = REPL["v3"] + [("        if (src == 0) {\n", "        if (src == NULL) {\n")]
