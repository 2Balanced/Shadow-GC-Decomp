# Wave 58 C1: always-true conditions that leave the constant to code generation's condition
# branches (`x || 1`): the else block `return;` is emitted but never reached.
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
def ve(cond):
    return [(OLD, "    if (%s) {\n        mps_InitHn(lbl_805C8CA0->hn, n);\n    } else {\n        return;\n    }\n    fn_803D4870();" % cond)]
def vr(cond):
    return [(OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n    if (%s) {\n        return;\n    }\n    fn_803D4870();" % cond)]
REPL = {
    "o_n1": ve("n || 1"), "o_1n": ve("1 || n"), "o_nn1": ve("!n || 1"), "o_w1": ve("work || 1"),
    "o_g1": ve("lbl_805C8CA0 || 1"), "c_n1": ve("(n, 1)"), "a_n0": vr("n && 0"), "a_0n": vr("0 && n"),
    "o_n1x": ve("n > 0 || 1"),
}
SCORE = ["fn_803D4F90"]
