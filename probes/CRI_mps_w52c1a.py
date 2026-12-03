A = "    mps_InitHn(mps_work->hn, n);\n    fn_803D4870();"
def after(code):
    return [(A, "    mps_InitHn(mps_work->hn, n);\n" + code + "    fn_803D4870();")]
REPL = {
    "g1": after("    goto next;\n    return;\nnext:\n"),
    "g2": after("    goto next;\n    return 0;\nnext:\n"),
    "g3": after("    goto next;\n    return -1;\nnext:\n"),
    "g4": after("    if (1) goto next;\n    return;\nnext:\n"),
}
SCORE = ["fn_803D4F90"]
