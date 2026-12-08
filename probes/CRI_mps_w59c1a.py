# Wave 59 C1: long-typed always-true conditions (wave 58 C4: GC/2.7 never folds a compare of
# long values; the branch is resolved at pcode level).  Does the resolved branch leave the
# `else { return; }` block in place (retail's b; b tail) and does the compare go away?
# Measured: the long local declared at the top stays a saved register and a test (e_okne etc. 29,
# r_okne 42, r_oklt 91); `if (ok)`, unsigned long and literal forms fold (4).
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
DECL = "    MpsHn *hn;\n    int i;\n"
def ve(cond, decl=""):
    r = [(OLD, "    if (%s) {\n        mps_InitHn(lbl_805C8CA0->hn, n);\n    } else {\n        return;\n    }\n    fn_803D4870();" % cond)]
    if decl:
        r.append((DECL, DECL + decl))
    return r
def vr(cond, decl=""):
    r = [(OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n    if (%s) {\n        return;\n    }\n    fn_803D4870();" % cond)]
    if decl:
        r.append((DECL, DECL + decl))
    return r
REPL = {
    "e_ok": ve("ok", "    long ok = 1;\n"),
    "e_okne": ve("ok != 0", "    long ok = 1;\n"),
    "e_okeq": ve("ok == 1", "    long ok = 1;\n"),
    "e_okgt": ve("ok > 0", "    long ok = 1;\n"),
    "r_okne": vr("ok != 1", "    long ok = 1;\n"),
    "r_ok0": vr("ok", "    long ok = 0;\n"),
    "r_oklt": vr("ok < 0", "    long ok = 0;\n"),
    "e_ul": ve("ok != 0", "    unsigned long ok = 1;\n"),
    "r_ul": vr("ok != 0", "    unsigned long ok = 0;\n"),
    "e_lit": ve("1L != 0L"),
    "r_lit": vr("0L != 0L"),
}
SCORE = ["fn_803D4F90"]
