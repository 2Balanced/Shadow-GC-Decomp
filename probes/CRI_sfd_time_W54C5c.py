SCORE = ["fn_803FD578"]
OLD = "        d = hn->time_acc - hn->f_1000;\n"
G = "static inline s32 HnTimeOver(SfdHn *hn) {\n"
REPL = {"base": []}
REPL["g1"] = [(G, "static inline s32 HnTimeAcc(SfdHn *hn) {\n    return hn->time_acc;\n}\n\n" + G), (OLD, "        d = HnTimeAcc(hn) - hn->f_1000;\n")]
REPL["g2"] = [(G, "static inline s32 HnElapsed(SfdHn *hn) {\n    return hn->time_acc - hn->f_1000;\n}\n\n" + G), (OLD, "        d = HnElapsed(hn);\n")]
REPL["g3"] = [(G, "static inline s32 HnTimeAcc(SfdHn *hn) {\n    s32 v = hn->time_acc;\n    return v;\n}\n\n" + G), (OLD, "        d = HnTimeAcc(hn) - hn->f_1000;\n")]
REPL["g4"] = [(G, "static inline s32 HnSub(s32 a, s32 b) {\n    return a - b;\n}\n\n" + G), (OLD, "        d = HnSub(hn->time_acc, hn->f_1000);\n")]
O2 = "        d = hn->time_acc - hn->f_1000;\n        u = hn->time_unit;\n"
REPL["u1"] = [(O2, "        d = hn->time_acc;\n        u = hn->time_unit;\n        d -= hn->f_1000;\n")]
REPL["u2"] = [(O2, "        u = hn->time_unit;\n        d = hn->time_acc - hn->f_1000;\n")]
REPL["u3"] = [(O2, "        d = hn->time_acc;\n        u = hn->time_unit;\n        d = d - hn->f_1000;\n")]
F0 = "s32 fn_803FD578(SfdHn *hn) {\n"
F1 = "        return 1;\n    }\n    return 0;\n}\n\ns32 fn_803FD4D0("
def sc(ps):
    return [(F0, "".join("#pragma %s off\n" % p for p in ps) + F0), (F1, F1.replace("}\n\ns32 fn_803FD4D0(", "}\n" + "".join("#pragma %s reset\n" % p for p in ps) + "\ns32 fn_803FD4D0("))]
DL = "    s32 u;\n\n    if (fn_803FC0D8(hn, 6) == 0) {"
for nm, body in (("t1", "        a = hn->time_acc;\n        d = a - hn->f_1000;\n        u = hn->time_unit;\n"),
                 ("t2", "        a = hn->time_acc;\n        u = hn->time_unit;\n        d = a - hn->f_1000;\n"),
                 ("t3", "        a = hn->time_acc;\n        b = hn->f_1000;\n        d = a - b;\n        u = hn->time_unit;\n")):
    for pn, ps in (("n", []), ("p", ["opt_propagation"]), ("pl", ["opt_propagation", "opt_lifetimes"]), ("l", ["opt_lifetimes"])):
        REPL[nm + pn] = [(O2, body), (DL, "    s32 u;\n    s32 a;\n    s32 b;\n\n    if (fn_803FC0D8(hn, 6) == 0) {")] + sc(ps)
DH = "    SfdLib *lib;\n    s32 lim;\n    s32 d;\n    s32 u;\n"
import itertools
for nm in ("t1", "t2", "t3"):
    body = [r for r in REPL[nm + "p"] if r[0] == O2][0]
    names = ["lib", "lim", "d", "u", "a"] + (["b"] if nm == "t3" else [])
    for perm in itertools.permutations(names):
        dec = "".join("    %s %s;\n" % ("SfdLib *" if v == "lib" else "s32", v) for v in perm).replace("SfdLib * lib", "SfdLib *lib")
        REPL["%sd_%s" % (nm, "".join(perm))] = [body, (DH, dec)] + sc(["opt_propagation"])
for nm, body in (("v1", "        d = hn->time_acc;\n        b = hn->f_1000;\n        d -= b;\n        u = hn->time_unit;\n"),
                 ("v2", "        d = hn->time_acc;\n        b = hn->f_1000;\n        u = hn->time_unit;\n        d -= b;\n"),
                 ("v3", "        d = hn->time_acc;\n        u = hn->time_unit;\n        b = hn->f_1000;\n        d -= b;\n")):
    for dn, dec in (("bl", DH + "    s32 b;\n"), ("bf", "    s32 b;\n" + DH), ("bm", "    SfdLib *lib;\n    s32 lim;\n    s32 b;\n    s32 d;\n    s32 u;\n")):
        for pn, ps in (("n", []), ("p", ["opt_propagation"]), ("pl", ["opt_propagation", "opt_lifetimes"]), ("l", ["opt_lifetimes"])):
            REPL[nm + dn + pn] = [(O2, body), (DH, dec)] + sc(ps)
