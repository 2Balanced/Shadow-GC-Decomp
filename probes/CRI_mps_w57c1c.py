# Wave 57 C1: the dead `return;` behind a test of a local flag holding a constant.  Measured: every
# variant 4 rows - the flag is propagated and the block removed before layout, as wave 53's constants.
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
DECL_OLD = """    MpsHn *hn;
    int i;
"""
def v(decl, mid, pre=None):
    r = [(DECL_OLD, DECL_OLD + decl), (OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n" + mid + "    fn_803D4870();")]
    if pre:
        r.append(("    lbl_805C8CA0 = work;\n", "    lbl_805C8CA0 = work;\n" + pre))
    return r
def ve(decl, cond, pre=None):
    r = [(DECL_OLD, DECL_OLD + decl), (OLD, "    if (%s) {\n        mps_InitHn(lbl_805C8CA0->hn, n);\n    } else {\n        return;\n    }\n    fn_803D4870();" % cond)]
    if pre:
        r.append(("    lbl_805C8CA0 = work;\n", "    lbl_805C8CA0 = work;\n" + pre))
    return r
REPL = {
    "ok1": v("    int ok = 1;\n", "    if (!ok) {\n        return;\n    }\n"),
    "ok0": v("    int err = 0;\n", "    if (err) {\n        return;\n    }\n"),
    "ok0b": v("    int err;\n", "    if (err != 0) {\n        return;\n    }\n", "    err = 0;\n"),
    "okne": v("    int ok = 1;\n", "    if (ok != 1) {\n        return;\n    }\n"),
    "e_ok1": ve("    int ok = 1;\n", "ok"),
    "e_ok1b": ve("    int ok;\n", "ok != 0", "    ok = 1;\n"),
    "e_err": ve("    int err = 0;\n", "err == 0"),
    "e_ptr": ve("    MpsWork *w = 0;\n", "w == 0"),
}
SCORE = ["fn_803D4F90"]
