import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxz.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline void sfxz_MakeZtbl(")
b = SRC.index("\n}\n", a) + 3
INL = SRC[a:b]
body = INL[INL.index("    if (hi == 0x80000000)"):INL.rindex("}")]
C1 = "    long i;\n    long k;\n    ztbl = out + 0x100;\n"
F2 = "void fn_803D22F4(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *tbl) {\n    sfxz_MakeZtbl(tbl, lo, hi);\n}\n"
REPL = {}
for jd in ["int j;", "long j;"]:
    for order in (0, 1):
        n = jd.split()[0] + str(order)
        d22 = ("    long i;\n    %s\n" % jd) if order == 0 else ("    %s\n    long i;\n" % jd)
        REPL[n] = [(C1, "    long i;\n    %s\n    long k;\n    ztbl = out + 0x100;\n" % jd),
                   ("    sfxz_MakeZtbl(ztbl, lo, hi);\n", body.replace("tbl[", "ztbl[")),
                   (F2, "void fn_803D22F4(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *tbl) {\n" + d22 + body + "}\n")]
REPL["src"] = []
SCORE = ["fn_803D22F4", "fn_803D1C04"]
