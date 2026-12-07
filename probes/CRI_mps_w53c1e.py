B = "    mps_InitHn(mps_work->hn, n);\n"
def ee(c):
    return [(B, "    if (%s) {\n        mps_InitHn(mps_work->hn, n);\n    } else {\n        return;\n    }\n" % c)]
def ir(c):
    return [(B, B + "    if (%s) {\n        return;\n    }\n" % c)]
REPL = {
 "u1": ee("(unsigned int)n >= 0"),
 "u2": ir("(unsigned int)n < 0"),
 "u3": ir("(unsigned int)n < 0U"),
 "u4": ee("(unsigned int)mps_work >= 0"),
 "u5": ir("(unsigned int)mps_work->count < 0"),
 "u6": ir("(unsigned char)n > 255"),
}
SCORE = ["fn_803D4F90"]
