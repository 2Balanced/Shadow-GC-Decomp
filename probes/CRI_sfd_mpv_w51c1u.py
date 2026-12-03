import itertools
SCORE = ["fn_803F47F4"]
SW_OLD = """        switch (w->pic.x18) {
        case 2:
            a = w->x160->x040;
            b = w->x160->x044;
            break;
        case 3:
            a = w->x160->x040 + w->x164->x040;
            b = w->x160->x044 + w->x164->x044;
            break;
        default:
            a = 0;
            b = 0;
            break;
        }"""
C2 = """        case 2:
            a = w->x160->x040;
            b = w->x160->x044;
            break;
"""
C3 = """        case 3:
            a = w->x160->x040 + w->x164->x040;
            b = w->x160->x044 + w->x164->x044;
            break;
"""
SW = {
    "s0": SW_OLD,
    "s1": "        switch (w->pic.x18) {\n        case 1:\n        default:\n            a = 0;\n            b = 0;\n            break;\n" + C2 + C3 + "        }",
    "s2": "        switch (w->pic.x18) {\n        default:\n        case 1:\n            a = 0;\n            b = 0;\n            break;\n" + C2 + C3 + "        }",
    "s3": "        switch (w->pic.x18) {\n" + C2 + C3 + "        case 1:\n        default:\n            a = 0;\n            b = 0;\n            break;\n        }",
    "s4": "        switch (w->pic.x18) {\n        default:\n            a = 0;\n            b = 0;\n            break;\n" + C2 + C3 + "        }",
}
TI_OLD = """    ti = &hn->tm.tc118;
    if (ti->valid == 0) {
        f = 0;
        tc = hn->tm.tcC0.v;"""
TI_NEW = """    {
        SfdMpvTc *p0 = &hn->tm.tc118;
        SfdMpvTc *p1 = &hn->tm.tc3c;
        SfdMpvTc *p2 = &hn->tm.tcC0;
        ti = p0++;
        t3 = p1++;
        tc0 = p2++;
    }
    if (ti->valid == 0) {
        f = 0;
        tc = tc0->v;"""
TI2_OLD = "        ti->x24 = ta - hn->tm.tc3c.x24;"
TI2_NEW = "        ti->x24 = ta - t3->x24;"
DECL = ("    SfdMpvTc *ti;\n", "    SfdMpvTc *ti;\n    SfdMpvTc *t3;\n    SfdMpvTc *tc0;\n")
REPL = {}
for k, v in SW.items():
    REPL[k] = [(SW_OLD, v)]
    REPL[k + "t"] = [(SW_OLD, v), (TI_OLD, TI_NEW), (TI2_OLD, TI2_NEW), DECL]
base = [(SW_OLD, SW["s1"]), (TI2_OLD, TI2_NEW)]
PS = {"0": "        SfdMpvTc *p0 = &hn->tm.tc118;\n", "1": "        SfdMpvTc *p1 = &hn->tm.tc3c;\n", "2": "        SfdMpvTc *p2 = &hn->tm.tcC0;\n"}
AS = {"0": "        ti = p0++;\n", "1": "        t3 = p1++;\n", "2": "        tc0 = p2++;\n"}
DS = {"0": "    SfdMpvTc *ti;\n", "1": "    SfdMpvTc *t3;\n", "2": "    SfdMpvTc *tc0;\n"}
REPL = {}
for pp in itertools.permutations("012"):
    for dp in itertools.permutations("012"):
        for tab in (0, 1):
            new = "    {\n" + "".join(PS[c] for c in pp) + "".join(AS[c] for c in pp) + "    }\n    if (ti->valid == 0) {\n        f = 0;\n        tc = tc0->v;"
            r = base + [(TI_OLD, new), ("    SfdMpvTc *ti;\n", "".join(DS[c] for c in dp))]
            if tab:
                r.append(("    s32 ta;\n    s32 tb;\n", "    s32 tb;\n    s32 ta;\n"))
            REPL["p" + "".join(pp) + "d" + "".join(dp) + str(tab)] = r
