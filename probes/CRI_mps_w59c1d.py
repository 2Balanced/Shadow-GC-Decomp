# Wave 59 C1: which spellings of an always-false long test with a value return after the handle
# loop give retail's `b calls; b epilogue` (probes/CRI_mps_w59c1c.py: `long ok = 0; if (ok != 0)
# return 0;` gives 0 rows; the same with `return;` 36, an int local folds).
# Measured: sz_ne and err 0 rows (sz_ne applied); sz_gt, szu_gt, sz_lit 4; err_top* 14-17.
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
DECL = "    MpsHn *hn;\n    int i;\n"
def vr(stmts, top=""):
    r = [(OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n" + stmts + "    fn_803D4870();")]
    if top:
        r.append((DECL, DECL + top))
    return r
REPL = {
    "sz_ne": vr("    {\n        long size = sizeof(MpsHn);\n        if (size != 0x100) {\n            return -1;\n        }\n    }\n"),
    "sz_gt": vr("    {\n        long size = sizeof(MpsHn);\n        if (size > 0x100) {\n            return -1;\n        }\n    }\n"),
    "szu_gt": vr("    {\n        unsigned long size = sizeof(MpsHn);\n        if (size > 0x100) {\n            return -1;\n        }\n    }\n"),
    "sz_lit": vr("    if (sizeof(MpsHn) != 0x100) {\n        return -1;\n    }\n"),
    "err": vr("    {\n        long err = 0;\n        if (err != 0) {\n            return err;\n        }\n    }\n"),
    "err_top": vr("    if (err != 0) {\n        return err;\n    }\n", "    long err;\n"),
    "err_top0": [(OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n    if (err != 0) {\n        return err;\n    }\n    fn_803D4870();"),
                 (DECL, DECL + "    long err;\n"), ("    lbl_805C8CA0 = work;\n", "    lbl_805C8CA0 = work;\n    err = 0;\n")],
    "err_init": [(OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n    if (err != 0) {\n        return err;\n    }\n    fn_803D4870();"),
                 (DECL, DECL + "    long err = 0;\n")],
}
SCORE = ["fn_803D4F90"]
