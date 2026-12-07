SCORE = ["fn_803F42F4"]
L0 = """        p = tmp;
        for (i = 0; i < lim; p++, i++) {
            if (fn_803D7224(p) & mask) {
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found;
            }
        }
"""
V = {
 "r1": L0.replace("for (i = 0;", "for (i = SfdMpvResult(0);"),
 "r2": """        {
            s32 j;
            p = tmp;
            for (j = 0; j < lim; p++, j++) {
                if (fn_803D7224(p) & mask) {
                    pos = si.c1.data + si.c1.len - n1 + j;
                    goto found;
                }
            }
        }
""",
 "r3": L0.replace("p = tmp;\n        for (i = 0;", "i = 0;\n        p = tmp;\n        for (;"),
 "r4": L0.replace("p = tmp;\n        for (i = 0;", "for (p = tmp, i = 0;"),
 "r5": L0.replace("for (i = 0; i < lim; p++, i++)", "for (i = 0; lim > i; p++, i++)"),
 "r6": L0.replace("- n1 + i;", "+ (i - n1);"),
 "r7": L0.replace("- n1 + i;", "+ i - n1;"),
}
REPL = {k: [(L0, v)] for k, v in V.items()}
# n1/n2 assigned in the other order or the lim sum spelled otherwise
N0 = """        n1 = (si.c1.len < 3) ? si.c1.len : 3;
        n2 = (si.c2.len < 3) ? si.c2.len : 3;
"""
REPL["n1"] = [(N0, "        n1 = (si.c1.len >= 3) ? 3 : si.c1.len;\n        n2 = (si.c2.len >= 3) ? 3 : si.c2.len;\n")]
REPL["n2"] = [("        lim = n1 + n2 - 3;\n", "        lim = n1 + (n2 - 3);\n")]
REPL["n3"] = [("        lim = n1 + n2 - 3;\n", "        lim = n2 + n1 - 3;\n")]
REPL["n4"] = [("        lim = n1 + n2 - 3;\n", "        lim = n2 - 3 + n1;\n")]
N3 = REPL["n3"]
REPL = {
 "o1": N3 + [("    s32 n2;\n    s32 n1;\n", "    s32 n1;\n    s32 n2;\n")],
 "o2": N3 + [(N0, "        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n")],
 "o3": N3 + [(N0, "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n        n2 = (si.c2.len >= 3) ? 3 : si.c2.len;\n")],
 "o4": N3 + [(N0, "        n1 = (si.c1.len >= 3) ? 3 : si.c1.len;\n        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n")],
 "o5": N3 + [(N0, "        n1 = (3 > si.c1.len) ? si.c1.len : 3;\n        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n")],
 "o6": N3 + [(N0, "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n        n2 = (3 > si.c2.len) ? si.c2.len : 3;\n")],
}
INL = "static inline s32 SfdMpvMin3(SfdChunk *c) {\n    return (c->len < 3) ? c->len : 3;\n}\n\n"
FH = "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {\n"
REPL = {
 "q1": N3 + [(FH, INL + FH), (N0, "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n        n2 = SfdMpvMin3(&si.c2);\n")],
 "q2": N3 + [(FH, INL + FH), (N0, "        n1 = SfdMpvMin3(&si.c1);\n        n2 = SfdMpvMin3(&si.c2);\n")],
 "q3": N3 + [(FH, INL + FH), (N0, "        n1 = SfdMpvMin3(&si.c1);\n        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n")],
 "q4": N3 + [(N0, "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n        n2 = SfdMpvResult((si.c2.len < 3) ? si.c2.len : 3);\n")],
 "q5": N3 + [(N0, "        n1 = SfdMpvResult((si.c1.len < 3) ? si.c1.len : 3);\n        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n")],
}
_T = open("src/CRI/sfd_mpv.c").read()
_a = _T.index("s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {")
_b = _T.index("found:", _a)
SEG = _T[_a:_b]
import re as _re
def ren(old, new):
    s = SEG.replace("        lim = n1 + n2 - 3;\n", "        lim = n2 + n1 - 3;\n")
    body_start = s.index("    if (fn_803EF8B8")
    return [(SEG, s[:body_start] + _re.sub(r"\b%s\b" % old, new, s[body_start:]))]
REPL = {}
for v in ["k", "nz", "skip", "q"]:
    REPL["n1_" + v] = ren("n1", v) if v != "q" else None
    REPL["n2_" + v] = ren("n2", v) if v != "q" else None
del REPL["n1_q"], REPL["n2_q"]
IF1 = "        if (si.c1.len < 3) {\n            n1 = si.c1.len;\n        } else {\n            n1 = 3;\n        }\n"
IF2 = "        if (si.c2.len < 3) {\n            n2 = si.c2.len;\n        } else {\n            n2 = 3;\n        }\n"
T1 = "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n"
T2 = "        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n"
REPL = {
 "f1": N3 + [(N0, IF1 + T2)],
 "f2": N3 + [(N0, T1 + IF2)],
 "f3": N3 + [(N0, IF1 + IF2)],
}
REPL = {"keepn3": N3 + [("    s32 nz;\n    u8 *q;\n    s32 skip;\n", "    s32 nz;\n    s32 skip;\n")]}
