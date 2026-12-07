B = "    mps_InitHn(mps_work->hn, n);\n"
def ee(c, ret="return;"):
    return [(B, "    if (%s) {\n        mps_InitHn(mps_work->hn, n);\n    } else {\n        %s\n    }\n" % (c, ret))]
REPL = {
 "w1": [(B, "    switch (1) {\n    case 1:\n        mps_InitHn(mps_work->hn, n);\n        break;\n    default:\n        return;\n    }\n")],
 "w2": [(B, "    switch (0) {\n    case 0:\n        mps_InitHn(mps_work->hn, n);\n        break;\n    default:\n        return 0;\n    }\n")],
 "w3": [(B, "    switch (n & 0) {\n    case 0:\n        mps_InitHn(mps_work->hn, n);\n        break;\n    default:\n        return;\n    }\n")],
 "g1": ee("&mps_work != &mps_version"),
 "g2": ee("(void *)&mps_work != (void *)&mps_version"),
 "g3": ee("&mps_work"),
 "g4": ee("fn_803D4870"),
 "g5": ee("(int)sizeof(MpsHn) > 0"),
 "t1": [(B, "    (1) ? mps_InitHn(mps_work->hn, n) : (void)0;\n")],
}
SCORE = ["fn_803D4F90"]
