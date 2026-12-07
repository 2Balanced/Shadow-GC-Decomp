# Wave 57 C1: an always-true test that only code generation folds (wave 56 R3's 64-bit shift lever),
# in wave 53's `if (c) { loop } else { return; }` shape.  Measured: c1..c8 26-34 rows (the test and
# the 64-bit arithmetic stay; the source keeps 4).
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
def shape(c):
    return [(OLD, "    if (%s) {\n        mps_InitHn(lbl_805C8CA0->hn, n);\n    } else {\n        return;\n    }\n    fn_803D4870();" % c)]
REPL = {
    "c1": shape("(int)((Sint64)n << 32) == 0"),
    "c2": shape("(int)((unsigned long long)(unsigned int)n << 32) == 0"),
    "c3": shape("(int)((Sint64)n << 32) + 1 != 0"),
    "c4": shape("!(int)((Sint64)n << 32)"),
    "c5": shape("(int)((Sint64)n << 32) >= 0"),
    "c6": shape("(int)((Sint64)(int)work << 32) == 0"),
    "c7": shape("(unsigned int)((Sint64)n << 32) < 1"),
    "c8": shape("(int)(((Sint64)n << 32) & 0xFFFFFFFF) == 0"),
}
SCORE = ["fn_803D4F90"]
