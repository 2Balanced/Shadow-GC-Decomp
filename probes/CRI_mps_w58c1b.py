# Wave 58 C1: literal always-true tests around the handle loop with the dead-code pragmas scoped to
# fn_803D4F90.
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
FN = "int fn_803D4F90(int n, MpsWork *work) {\n"
END = "    fn_803D4B20();\n    return 0;\n}\n"
def ve(cond):
    return [(OLD, "    if (%s) {\n        mps_InitHn(lbl_805C8CA0->hn, n);\n    } else {\n        return;\n    }\n    fn_803D4870();" % cond)]
def vr(cond):
    return [(OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n    if (%s) {\n        return;\n    }\n    fn_803D4870();" % cond)]
def pr(ps):
    return [(FN, "".join("#pragma %s off\n" % p for p in ps) + FN), (END, END + "".join("#pragma %s reset\n" % p for p in ps))]
REPL = {}
for pk, ps in {"dc": ["opt_dead_code"], "da": ["opt_dead_code", "opt_dead_assignments"], "pp": ["opt_dead_code", "opt_propagation"]}.items():
    REPL["e1_" + pk] = ve("1") + pr(ps)
    REPL["r0_" + pk] = vr("0") + pr(ps)
    REPL["en_" + pk] = ve("n ? 1 : 1") + pr(ps)
SCORE = ["fn_803D4F90"]
