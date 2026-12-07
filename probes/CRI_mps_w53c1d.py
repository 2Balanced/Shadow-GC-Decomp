B = "    mps_InitHn(mps_work->hn, n);\n"
def ee(c):
    return [(B, "    if (%s) {\n        mps_InitHn(mps_work->hn, n);\n    } else {\n        return;\n    }\n" % c)]
REPL = {
 "a1": ee("&mps_work != 0"),
 "a2": ee("fn_803D4870 != 0"),
 "a3": ee("n == n"),
 "a4": ee("work == mps_work"),
 "a5": ee("mps_work == work"),
 "a6": ee("work != 0"),
 "a7": ee("mps_work->count == n"),
 "a8": ee("*(const unsigned char *)&mps_endian == 1"),
}
SCORE = ["fn_803D4F90"]
