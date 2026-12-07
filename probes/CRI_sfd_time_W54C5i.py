SCORE = ["fn_803FC4F0", "fn_803FC728", "fn_803FD660"]
REPL = {"base": []}
REPL["v"] = [("        } else if (hn->f_0FFC < 0) {\n", "        } else if (*(volatile s32 *)&hn->f_0FFC < 0) {\n")]
HDR = {"h": {"CRI/c7.h": [("    s32 f_0FFC;                   /* +0xFFC */", "    volatile s32 f_0FFC;          /* +0xFFC */")]}}
REPL["h"] = []
REPL["v2"] = [("        } else if (fn_804021BC(t, unit, hn->f_0FFC, lib->f_190[10]) != 0) {\n", "        } else if (fn_804021BC(t, unit, *(volatile s32 *)&hn->f_0FFC, lib->f_190[10]) != 0) {\n")]
REPL["v3"] = REPL["v"] + REPL["v2"]
REPL["v4"] = [("        } else if (fn_804021BC(t, unit, hn->f_0FFC, lib->f_190[10]) != 0) {\n", "        } else if (fn_804021BC(t, unit, hn->f_0FFC, *(volatile s32 *)&lib->f_190[10]) != 0) {\n")] + REPL["v"]
for k in ("v", "v2", "v4"):
    REPL[k + "x"] = REPL[k] + REPL[k]
REPL["v3x"] = REPL["vx"] + REPL["v2x"]
C0 = "        } else if (hn->f_0FFC < 0) {\n"
A0 = "        } else if (fn_804021BC(t, unit, hn->f_0FFC, lib->f_190[10]) != 0) {\n"
FD = "s32 fn_803FC4F0(SfdHn *hn, s32 t, s32 unit) {\n"
def two(o, n):
    return [(o, n), (o, n)]
G1 = "static inline s32 HnCnt(SfdHn *hn) {\n    return hn->f_0FFC;\n}\n\n"
P1 = "static inline s32 HnCntNeg(SfdHn *hn) {\n    return hn->f_0FFC < 0;\n}\n\n"
# FC728 is defined above FC4F0: put helpers ahead of the first function that uses them
FIRST = "static inline s32 HnTimeOver(SfdHn *hn) {\n"
REPL["c1"] = [(FIRST, G1 + FIRST)] + two(A0, A0.replace("hn->f_0FFC,", "HnCnt(hn),"))
REPL["c2"] = [(FIRST, G1 + FIRST)] + two(C0, C0.replace("hn->f_0FFC", "HnCnt(hn)"))
REPL["c3"] = [(FIRST, P1 + FIRST)] + two(C0, C0.replace("hn->f_0FFC < 0", "HnCntNeg(hn)"))
REPL["c4"] = two(C0, C0.replace("hn->f_0FFC < 0", "(u32)hn->f_0FFC >> 31"))
REPL["c5"] = two(C0, C0.replace("hn->f_0FFC < 0", "hn->f_0FFC <= -1"))
REPL["c6"] = two(A0, A0.replace("hn->f_0FFC,", "(&hn->f_0FFC)[0],"))
import itertools
NX = "s32 fn_803FC468(SfdHn *hn) {\n"
def sc(ps):
    return [(FD, "".join("#pragma %s off\n" % p for p in ps) + FD), (NX, "".join("#pragma %s reset\n" % p for p in ps) + NX)]
for r in (1, 2):
    for c in itertools.combinations(["opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments", "opt_loop_invariants", "opt_strength_reduction"], r):
        REPL["p_" + "_".join(x[4:8] for x in c)] = sc(c)
REPL["c12"] = [(FIRST, G1 + FIRST)] + two(A0, A0.replace("hn->f_0FFC,", "HnCnt(hn),")) + two(C0, C0.replace("hn->f_0FFC", "HnCnt(hn)"))
G2 = "static inline s32 HnCnt2(SfdHn *hn) {\n    s32 c = hn->f_0FFC;\n    return c;\n}\n\n"
REPL["c7"] = [(FIRST, G2 + FIRST)] + two(A0, A0.replace("hn->f_0FFC,", "HnCnt2(hn),"))
REPL["c8"] = [(FIRST, G2 + FIRST)] + two(A0, A0.replace("hn->f_0FFC,", "HnCnt2(hn),")) + two(C0, C0.replace("hn->f_0FFC", "HnCnt2(hn)"))
REPL["u1"] = two(A0, A0.replace("hn->f_0FFC,", "*(u32 *)&hn->f_0FFC,"))
REPL["u2"] = two(C0, C0.replace("hn->f_0FFC < 0", "*(s32 *)&hn->f_0FFC < 0"))
REPL["u3"] = two(A0, A0.replace("hn->f_0FFC,", "*(s32 *)&hn->f_0FFC,"))
REPL["u4"] = two(C0, C0.replace("hn->f_0FFC < 0", "*(u32 *)&hn->f_0FFC < 0x80000000"))
