# Wave 58 C1: the dead `return;` behind a test that only code generation folds: a conditional
# expression with equal arms (wave 57 C4: `a ? 5 : 5` survives the optimizer).
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
def ve(cond):
    return [(OLD, "    if (%s) {\n        mps_InitHn(lbl_805C8CA0->hn, n);\n    } else {\n        return;\n    }\n    fn_803D4870();" % cond)]
def vr(cond):
    return [(OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n    if (%s) {\n        return;\n    }\n    fn_803D4870();" % cond)]
REPL = {
    "e_n11": ve("n ? 1 : 1"),
    "e_w11": ve("work ? 1 : 1"),
    "e_g11": ve("lbl_805C8CA0 ? 1 : 1"),
    "e_n22": ve("(n ? 2 : 2) == 2"),
    "e_nz": ve("(n > 0 ? 0 : 0) == 0"),
    "r_n00": vr("n ? 0 : 0"),
    "r_w00": vr("work ? 0 : 0"),
    "r_g00": vr("lbl_805C8CA0 ? 0 : 0"),
    "r_n55": vr("(n ? 5 : 5) != 5"),
}
SCORE = ["fn_803D4F90"]
