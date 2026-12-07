# Wave 57 C1: a dead `return;` kept between the handle loop and the calls by a label or an
# always-false test the front end cannot drop.  Measured: every variant 4 rows (the source's): a
# labelled or if (0)/while (0)/switch (0) return is removed with its block before layout.
OLD = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
def tail(mid):
    return [(OLD, "    mps_InitHn(lbl_805C8CA0->hn, n);\n" + mid + "    fn_803D4870();")]
REPL = {
    "lab_if0": tail("    if (0) {\n    fail:\n        return;\n    }\n"),
    "lab_goto": tail("    goto ok;\nfail:\n    return;\nok:\n"),
    "lab_goto2": tail("    goto ok;\n    return;\nok:\n"),
    "if0": tail("    if (0) {\n        return;\n    }\n"),
    "while0": tail("    while (0) {\n        return;\n    }\n"),
    "do0": tail("    do {\n    } while (0);\n"),
    "sw": tail("    switch (0) {\n    case 1:\n        return;\n    }\n"),
}
SCORE = ["fn_803D4F90"]
