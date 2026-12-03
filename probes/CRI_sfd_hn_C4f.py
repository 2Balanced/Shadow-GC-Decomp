SCORE = ["fn_803FB090"]
OLD = """    switch (n) {
    case 0:
        n = hn->f_0048;
        break;
    case 1:
        n = SfdHnStepWait(hn, n);
        break;
    case 2:
        n = fn_803FACE0(hn);
        break;
    case 3:
        n = SfdHnStepReady(hn, n);
        break;
    case 4:
        n = fn_803FA700(hn);
        break;
    case 5:
        n = hn->f_0048;
        break;
    case 6:
        n = hn->f_0048;
        break;
    default:
        n = hn->f_0048;
        break;
    }"""
C0 = "    case 0:\n        n = hn->f_0048;\n        break;\n"
C1 = "    case 1:\n        n = SfdHnStepWait(hn, n);\n        break;\n"
C2 = "    case 2:\n        n = fn_803FACE0(hn);\n        break;\n"
C3 = "    case 3:\n        n = SfdHnStepReady(hn, n);\n        break;\n"
C4 = "    case 4:\n        n = fn_803FA700(hn);\n        break;\n"
C5 = "    case 5:\n        n = hn->f_0048;\n        break;\n"
C6 = "    case 6:\n        n = hn->f_0048;\n        break;\n"
D = "    default:\n        n = hn->f_0048;\n        break;\n"
def S(*parts):
    return [(OLD, "    switch (n) {\n" + "".join(parts) + "    }")]
REPL = {
 "base": [],
 "c0end": S(C1, C2, C3, C4, C0, C5, C6, D),
 "c0after5": S(C1, C2, C3, C4, C5, C0, C6, D),
 "c0last": S(C1, C2, C3, C4, C5, C6, D, C0),
 "c056": S(C1, C2, C3, C4, "    case 0:\n    case 5:\n    case 6:\n        n = hn->f_0048;\n        break;\n", D),
 "c0d": S("    default:\n    case 0:\n        n = hn->f_0048;\n        break;\n", C1, C2, C3, C4, C5, C6),
 "dfirst": S(D, C0, C1, C2, C3, C4, C5, C6),
 "c0first_d": S(C0, D, C1, C2, C3, C4, C5, C6),
}
E0 = "    case 0:\n        break;\n"
E5 = "    case 5:\n        break;\n"
E6 = "    case 6:\n        break;\n"
ED = "    default:\n        break;\n"
N0 = "    case 0:\n        n = n;\n        break;\n"
REPL = {
 "e_nodef": S(E0, C1, C2, C3, C4, E5, E6),
 "e_def": S(E0, C1, C2, C3, C4, E5, E6, ED),
 "e0_only": S(E0, C1, C2, C3, C4, C5, C6, D),
 "nn": S(N0, C1, C2, C3, C4, C5, C6, D),
 "c0_dflt_end": S(C1, C2, C3, C4, C5, C6, "    default:\n    case 0:\n        n = hn->f_0048;\n        break;\n"),
 "e0end": S(C1, C2, C3, C4, E0, C5, C6, D),
}
SW = "    switch (hn->f_0048) {\n"
def S2(*parts, pre="    n = hn->f_0048;\n    switch (n) {\n"):
    return [(OLD, "".join(parts) + "    }"), ("    n = hn->f_0048;\n    switch (n) {\n", "")] if False else [("    n = hn->f_0048;\n" + OLD[:0], ""), (OLD.replace("    switch (n) {\n", "", 1), "".join(parts) + "    }")]
REPL = {}
REPL["sw_hn"] = [("    n = hn->f_0048;\n    switch (n) {\n", SW)]
REPL["sw_hn_st"] = [("    n = hn->f_0048;\n    switch (n) {\n", SW), ("SfdHnStepWait(hn, n)", "SfdHnStepWait(hn, hn->f_0048)"), ("SfdHnStepReady(hn, n)", "SfdHnStepReady(hn, hn->f_0048)")]
REPL["sw_hn_nopre"] = [("    n = hn->f_0048;\n    switch (n) {\n", SW), ("SfdHnStepWait(hn, n)", "SfdHnStepWait(hn, hn->f_0048)"), ("SfdHnStepReady(hn, n)", "SfdHnStepReady(hn, hn->f_0048)")]
