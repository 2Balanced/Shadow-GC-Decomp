SCORE = ["fn_803F42F4"]
N0 = """        n1 = (si.c1.len < 3) ? si.c1.len : 3;
        n2 = (si.c2.len < 3) ? si.c2.len : 3;
"""
REPL = {
 "g1": [(N0, """        goto L1;
    L2:
        n2 = (si.c2.len < 3) ? si.c2.len : 3;
        goto L3;
    L1:
        n1 = (si.c1.len < 3) ? si.c1.len : 3;
        goto L2;
    L3:
""")],
 "g2": [(N0, """        n1 = (si.c1.len < 3) ? si.c1.len : 3;
        n2 = (si.c2.len < 3) ? si.c2.len : 3;
        n2 = n2;
""")],
 "g3": [(N0, """        n1 = (si.c1.len < 3) ? si.c1.len : 3;
        {
            s32 m = (si.c2.len < 3) ? si.c2.len : 3;
            n2 = m;
        }
""")],
 "g4": [(N0, """        {
            s32 m = (si.c1.len < 3) ? si.c1.len : 3;
            n1 = m;
        }
        n2 = (si.c2.len < 3) ? si.c2.len : 3;
""")],
}
INL = "static inline s32 SfdMpvMin3(SfdChunk *c) {\n    return (c->len < 3) ? c->len : 3;\n}\n\nstatic inline s32 SfdMpvMin3v(s32 v) {\n    return (v < 3) ? v : 3;\n}\n\n"
FH = "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"
T2 = "        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n"
REPL = {
 "i1": [(FH, INL + FH), (N0, "        n1 = SfdMpvMin3(&si.c1);\n" + T2)],
 "i2": [(FH, INL + FH), (N0, "        n1 = SfdMpvMin3v(si.c1.len);\n" + T2)],
}
REPL = {
 "j1": [(N0, "        n1 = si.c1.len;\n        n1 = (n1 < 3) ? n1 : 3;\n" + T2)],
 "j2": [(N0, "        n1 = si.c1.len;\n        if (n1 >= 3) {\n            n1 = 3;\n        }\n" + T2)],
 "j3": [(N0, "        n1 = si.c1.len;\n        n1 = (n1 >= 3) ? 3 : n1;\n" + T2)],
}
REPL = {
 "h1": [("    s32 n2;\n    s32 n1;\n", "    s32 n2 = 0;\n    s32 n1;\n")],
 "h2": [("        pos = NULL;\n    } else {\n        n1 =", "        pos = NULL;\n        n2 = 0;\n    } else {\n        n1 =")],
 "h3": [("    s32 n2;\n    s32 n1;\n", "    s32 n2 = 3;\n    s32 n1;\n")],
 "h4": [("    if (fn_803EF8B8(hn, hn->x1FC8, &si) != 0) {\n        return 0;\n    }\n    if (si.c1.len == 0) {", "    n2 = 0;\n    if (fn_803EF8B8(hn, hn->x1FC8, &si) != 0) {\n        return 0;\n    }\n    if (si.c1.len == 0) {")],
}
_T = open("src/CRI/sfd_mpv.c").read()
_a = _T.index("        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n        n2")
_b = _T.index("        pos = fn_803D7038(si.c2.data, si.c2.len, mask);", _a)
SEG = _T[_a:_b]
M1 = "((si.c1.len < 3) ? si.c1.len : 3)"
s = SEG.replace("        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n", "")
import re as _re
REPL = {"cse1": [(SEG, _re.sub(r"\bn1\b", M1, s))]}
REPL = {
 "j2": [(N0, "        n1 = si.c1.len;\n        if (n1 >= 3) {\n            n1 = 3;\n        }\n" + T2)],
 "j4": [(N0, "        n1 = si.c1.len;\n        if (n1 < 3) {\n        } else {\n            n1 = 3;\n        }\n" + T2)],
 "j5": [(N0, "        if ((n1 = si.c1.len) < 3) {\n        } else {\n            n1 = 3;\n        }\n" + T2)],
 "j6": [(N0, "        n1 = si.c1.len;\n        n1 = (n1 < 3) ? n1 : (n1 = 3);\n" + T2)],
 "j7": [(N0, "        n1 = si.c1.len;\n        if (n1 < 3) {\n            n1 = n1;\n        } else {\n            n1 = 3;\n        }\n" + T2)],
}
