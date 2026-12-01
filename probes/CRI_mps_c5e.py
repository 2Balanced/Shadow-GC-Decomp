A = "    mps_InitHn(mps_work->hn, n);\n    fn_803D4870();"
def after(code):
    return [(A, "    mps_InitHn(mps_work->hn, n);\n" + code + "    fn_803D4870();")]
REPL = {
    "c1": after("    if (mps_work->count != n) {\n        return -1;\n    }\n"),
    "c2": after("    if (n < 0) {\n        return;\n    }\n"),
    "c3": after("    if (n != n) {\n        return 0;\n    }\n"),
    "c4": after("    if (0) {\n        return 0;\n    }\n"),
    "c5": after("    if (mps_work->count != n) {\n        return 0;\n    }\n"),
}
SCORE = ["fn_803D4F90"]
