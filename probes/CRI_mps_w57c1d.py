# Wave 57 C1: the dead `return;` behind a second test of the byte-order probe (or a flag set on the
# never-returning path), which only a dominating-test pass could fold.  Measured: the byte kept in a
# local is tested again (c_ret 45, c_else 36 rows: no such pass); the flags fold early (4 rows).
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
DECL_OLD = """    MpsHn *hn;
    int i;
"""
TEST_OLD = """    if (*(const unsigned char *)&lbl_805182C4 != 1) {
        for (;;) {
            ((void (*)(void))-1)();
        }
    }
"""
def v(decl, test, mid, ifelse=False):
    r = [(DECL_OLD, DECL_OLD + decl), (TEST_OLD, test)]
    if ifelse:
        r.append((OLD, "    if (%s) {\n        mps_InitHn(lbl_805C8CA0->hn, n);\n    } else {\n        return;\n    }\n    fn_803D4870();" % mid))
    else:
        r.append((OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n" + mid + "    fn_803D4870();"))
    return r
T_C = """    c = *(const unsigned char *)&lbl_805182C4;
    if (c != 1) {
        for (;;) {
            ((void (*)(void))-1)();
        }
    }
"""
T_OK = """    ok = 1;
    if (*(const unsigned char *)&lbl_805182C4 != 1) {
        ok = 0;
        for (;;) {
            ((void (*)(void))-1)();
        }
    }
"""
T_OK2 = """    ok = 0;
    if (*(const unsigned char *)&lbl_805182C4 == 1) {
        ok = 1;
    } else {
        for (;;) {
            ((void (*)(void))-1)();
        }
    }
"""
REPL = {
    "c_ret": v("    unsigned char c;\n", T_C, "    if (c != 1) {\n        return;\n    }\n"),
    "c_ret_int": v("    int c;\n", T_C, "    if (c != 1) {\n        return;\n    }\n"),
    "c_else": v("    unsigned char c;\n", T_C, "c == 1", True),
    "ok_ret": v("    int ok;\n", T_OK, "    if (!ok) {\n        return;\n    }\n"),
    "ok_else": v("    int ok;\n", T_OK, "ok", True),
    "ok2_ret": v("    int ok;\n", T_OK2, "    if (!ok) {\n        return;\n    }\n"),
    "ok2_else": v("    int ok;\n", T_OK2, "ok", True),
}
SCORE = ["fn_803D4F90"]
