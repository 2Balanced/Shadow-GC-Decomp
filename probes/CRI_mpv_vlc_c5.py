OFFS = [(0x280, 'lbl_805CA8F0', 'lbl_805C9D48', 0x20), (0x200, 'lbl_805CA8EC', 'lbl_805C9CC8', 0x20),
        (0x100, 'lbl_805CA8FC', 'lbl_805CA208', 0x40), (0xC0, 'lbl_805CA8F8', 'lbl_805CA1C8', 0x10),
        (0x80, 'lbl_805CA904', 'lbl_805CA388', 0x10), (0, 'lbl_805CA900', 'lbl_805CA308', 0x20)]


def mk(e, pre=""):
    s = pre
    for o, g, src, n in OFFS:
        s += "        %s = %s;\n        fn_80402208(%s, %s, 0x%X);\n" % (g, e(o), g, src, n)
    return s


OLD = mk(lambda o: "work + 0x%X" % o).replace("work + 0x0;", "work + 0x0;")
REPL = {
    "u32cast": [(OLD, mk(lambda o: "work + 0x280" if o == 0x280 else "(u8 *)((u32 *)(work + 0x300) - 0x%X)" % ((0x300 - o) // 4)))],
    "u32all": [(OLD, mk(lambda o: "(u8 *)((u32 *)(work + 0x300) - 0x%X)" % ((0x300 - o) // 4)))],
    "sub": [(OLD, mk(lambda o: "work + 0x300 - 0x%X" % (0x300 - o)))],
    "lbl": [(OLD, mk(lambda o: "(u8 *)lbl_805CA8E0 - 0x%X" % (0x300 - o)))],
}
SCORE = ["fn_803DE34C"]
SIZES = [0x80, 0x80, 0x100, 0x40, 0x40, 0x80]


def run(pre, step="p -= 0x%X; %s = p;", decl=""):
    s = pre
    for (o, g, src, n), sz in zip(OFFS, SIZES):
        s += "        " + (step % {"g": g, "z": sz} if "%(" in step else step % (sz, g)) + "\n        fn_80402208(%s, %s, 0x%X);\n" % (g, src, n)
    return s


P300 = "        lbl_805CA8E0 = work + 0x300;\n        fn_80402208(lbl_805CA8E0, lbl_80518480, 0x8);\n"
REPL.update({
    "run1": [(P300 + OLD, P300 + run("        p = work + 0x300;\n")), ("void fn_803DE34C(u8 *work) {\n", "void fn_803DE34C(u8 *work) {\n    u8 *p;\n")],
    "run2": [(P300 + OLD, "        p = work + 0x300;\n        lbl_805CA8E0 = p;\n        fn_80402208(lbl_805CA8E0, lbl_80518480, 0x8);\n" + run("")), ("void fn_803DE34C(u8 *work) {\n", "void fn_803DE34C(u8 *work) {\n    u8 *p;\n")],
    "run3": [(P300 + OLD, P300 + run("        p = work + 0x300;\n", "%s = (p -= 0x%X);".replace("%s = (p -= 0x%X)", "%(g)s = (p -= 0x%(z)X)"))), ("void fn_803DE34C(u8 *work) {\n", "void fn_803DE34C(u8 *work) {\n    u8 *p;\n")],
})
TOP = [(0x3B0, 'lbl_805CA8C8', 'lbl_805C92C8', 0x80, 0x200), (0x3A0, 'lbl_805CA8CC', 'lbl_80518520', 0x4, 0x10),
       (0x380, 'lbl_805CA8D0', 'lbl_80518500', 0x8, 0x20), (0x360, 'lbl_805CA8D4', 'lbl_805184E0', 0x8, 0x20),
       (0x340, 'lbl_805CA8D8', 'lbl_805184C0', 0x8, 0x20), (0x320, 'lbl_805CA8DC', 'lbl_805184A0', 0x8, 0x20),
       (0x300, 'lbl_805CA8E0', 'lbl_80518480', 0x8, 0x20)]
TOPOLD = "".join("        %s = work + 0x%X;\n        fn_80402208(%s, %s, 0x%X);\n" % (g, o, g, s, n) for o, g, s, n, z in TOP)
DECL = ("void fn_803DE34C(u8 *work) {\n", "void fn_803DE34C(u8 *work) {\n    u8 *p;\n")
def full(start, step, extra=""):
    s = "        p = work + 0x%X;\n" % start + extra
    for o, g, src, n, z in TOP:
        s += "        " + step % {"g": g, "z": z} + "\n        fn_80402208(%s, %s, 0x%X);\n" % (g, src, n)
    for (o, g, src, n), z in zip(OFFS, SIZES):
        s += "        " + step % {"g": g, "z": z} + "\n        fn_80402208(%s, %s, 0x%X);\n" % (g, src, n)
    return s
REPL.update({
    "f1": [(TOPOLD + OLD, full(0x5B0, "p -= 0x%(z)X; %(g)s = p;")), DECL],
    "f2": [(TOPOLD + OLD, full(0x5B0, "%(g)s = (p -= 0x%(z)X);")), DECL],
    "f3": [(TOPOLD + OLD, full(0x5B0, "%(g)s = p -= 0x%(z)X;")), DECL],
    "r4": [(P300 + OLD, P300 + run("")), ("    if (work != NULL) {\n", "    if (work != NULL) {\n        p = work + 0x300;\n"), DECL],
    "r5": [(P300 + OLD, P300 + run("")), ("    lbl_805CA8C8 = lbl_805C92C8;\n", "    lbl_805CA8C8 = lbl_805C92C8;\n    p = work + 0x300;\n"), DECL],
})
PK = mk(lambda o: "p - 0x%X" % (0x300 - o))
PKu = mk(lambda o: "(u8 *)(p - 0x%X)" % ((0x300 - o) // 4))
DECLU = ("void fn_803DE34C(u8 *work) {\n", "void fn_803DE34C(u8 *work) {\n    u32 *p;\n")
IFP = ("    if (work != NULL) {\n", "    if (work != NULL) {\n        p = work + 0x300;\n")
IFPU = ("    if (work != NULL) {\n", "    if (work != NULL) {\n        p = (u32 *)(work + 0x300);\n")
REPL.update({
    "v1": [(P300 + OLD, P300 + "        p = work + 0x300;\n" + PK), DECL],
    "v2": [(P300 + OLD, P300 + PK), IFP, DECL],
    "v3": [(P300 + OLD, P300.replace("work + 0x300", "p") + PK), IFP, DECL],
    "v1u": [(P300 + OLD, P300 + "        p = (u32 *)(work + 0x300);\n" + PKu), DECLU],
    "v2u": [(P300 + OLD, P300 + PKu), IFPU, DECLU],
    "v4": [(P300 + OLD, P300 + "        p = lbl_805CA8E0;\n" + PK), DECL],
})
DECLI = ("void fn_803DE34C(u8 *work) {\n", "void fn_803DE34C(u8 *work) {\n    u32 a;\n")
AK = mk(lambda o: "(void *)(a - 0x%X)" % (0x300 - o))
REPL.update({
    "i1": [(P300 + OLD, P300 + "        a = (u32)work + 0x300;\n" + AK), DECLI],
    "i2": [(P300 + OLD, P300 + "        a = (u32)lbl_805CA8E0;\n" + AK), DECLI],
    "i3": [(P300 + OLD, P300 + mk(lambda o: "(void *)((u32)work + 0x300 - 0x%X)" % (0x300 - o)))],
    "i4": [(P300 + OLD, P300 + run("        a = (u32)work + 0x300;\n", "a -= 0x%(z)X; %(g)s = (void *)a;")), DECLI],
})
F0 = "        lbl_805CA8F0 = work + 0x280;\n        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);\n"
PK5 = PK[len(mk(lambda o: "p - 0x%X" % (0x300 - o)).split("        lbl_805CA8EC")[0]):]
PRAG = lambda pr: ("/* Builds the VLC tables", "#pragma %s off\n/* Builds the VLC tables" % pr)
REPL.update({
    "w1": [(P300 + OLD, P300 + F0 + "        p = work + 0x300;\n" + PK5), DECL],
    "w2": [(P300 + OLD, P300 + "        p = work + 0x300;\n" + F0 + PK5), DECL],
    "w1p": [(P300 + OLD, P300 + F0 + "        p = work + 0x300;\n" + PK5), DECL, PRAG("opt_propagation")],
    "w2p": [(P300 + OLD, P300 + "        p = work + 0x300;\n" + F0 + PK5), DECL, PRAG("opt_propagation")],
    "v1p": [(P300 + OLD, P300 + "        p = work + 0x300;\n" + PK), DECL, PRAG("opt_propagation")],
    "w1c": [(P300 + OLD, P300 + F0 + "        p = work + 0x300;\n" + PK5), DECL, PRAG("opt_common_subs")],
})
DECLN = ("void fn_803DE34C(u8 *work) {\n", "void fn_803DE34C(u8 *work) {\n    s32 n;\n")
NK = mk(lambda o: "work + n - 0x%X" % (0x300 - o))
NK5 = NK[NK.index("        lbl_805CA8EC"):]
REPL.update({
    "n1": [(P300 + OLD, P300 + "        n = 0x300;\n" + NK), DECLN],
    "n2": [(P300 + OLD, P300 + "        n = 0x300;\n" + F0 + NK5), DECLN],
    "n3": [(OLD, F0 + NK5), DECLN, IFP[:1] + ("    if (work != NULL) {\n        n = 0x300;\n",)],
    "n4": [(P300 + OLD, "        n = 0x300;\n" + P300.replace("0x300", "n") + NK), DECLN],
    "n5": [(P300 + OLD, "        n = 0x300;\n" + P300.replace("0x300", "n") + F0 + NK5), DECLN],
})
def inl(body, arg, rest):
    return [(P300 + OLD, P300 + rest + "        MpvVlcCopyTail(%s);\n" % arg),
            ("/* Builds the VLC tables", "static void MpvVlcCopyTail(u8 *p) {\n" + body.replace("        ", "    ") + "}\n\n/* Builds the VLC tables")]
REPL.update({
    "in1": inl(PK5, "work + 0x300", F0),
    "in2": inl(PK, "work + 0x300", ""),
    "in3": inl(PK5.replace("p - 0x", "p + 0x").replace("0x100", "0x000"), "work + 0x200", F0),
})
PK5b = PK[PK.index("        lbl_805CA8EC"):]
REPL = {
    "x1": [(P300 + OLD, "        p = work + 0x300;\n        lbl_805CA8E0 = p;\n        fn_80402208(lbl_805CA8E0, lbl_80518480, 0x8);\n" + F0 + PK5b), DECL],
    "x2": [(P300 + OLD, "        p = work + 0x300;\n        lbl_805CA8E0 = work + 0x300;\n        fn_80402208(p, lbl_80518480, 0x8);\n" + F0 + PK5b), DECL],
    "x3": [(P300 + OLD, P300 + F0 + "        p = work + 0x300;\n" + PK5b.replace("p - 0x300", "p - 0x300")), DECL, PRAG("opt_propagation")],
    "x4": [(P300 + OLD, "        p = work + 0x300;\n        lbl_805CA8E0 = p;\n        fn_80402208(p, lbl_80518480, 0x8);\n" + F0 + PK5b), DECL],
    "x5": [(P300 + OLD, P300 + "        lbl_805CA8F0 = work + 0x280;\n        p = work + 0x300;\n        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);\n" + PK5b), DECL],
}
PE = ("}\n\n/* The decoder's own check", "}\n#pragma opt_common_subs reset\n\n/* The decoder's own check")
REPL = {
    "y1": REPL["x2"] + [PRAG("opt_common_subs"), PE],
    "y2": REPL["x1"] + [PRAG("opt_common_subs"), PE],
    "y3": [(P300 + OLD, P300 + "        p = work + 0x300;\n" + F0 + PK5b), DECL, PRAG("opt_common_subs"), PE],
    "y4": [(P300 + OLD, "        p = work + 0x300;\n" + P300 + F0 + PK5b), DECL, PRAG("opt_common_subs"), PE],
}
def z(pdef, e8):
    return [(P300 + OLD, pdef + P300.replace("lbl_805CA8E0 = work + 0x300;", "lbl_805CA8E0 = %s;" % e8) + F0 + PK5b), DECL]
REPL = {
    "z1": z("        p = work + 0x300;\n", "(void *)((u32)work + 0x300)"),
    "z2": z("        p = (u8 *)((u32 *)work + 0xC0);\n", "work + 0x300"),
    "z3": z("        p = work + 0x300;\n", "&work[0x300]"),
    "z4": z("        p = (u8 *)((u32)work + 0x300);\n", "work + 0x300"),
    "z5": z("        p = &work[0x300];\n", "work + 0x300"),
    "z6": z("        p = work + 0x300;\n", "(u8 *)((u32 *)work + 0xC0)"),
}
