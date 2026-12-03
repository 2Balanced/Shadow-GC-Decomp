import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxz.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline void sfxz_MakeZtbl(")
b = SRC.index("\n}\n", a) + 3
INL = SRC[a:b]
body = INL[INL.index("    if (hi == 0x80000000)"):INL.rindex("}")]
F2 = "void fn_803D22F4(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *tbl) {\n    sfxz_MakeZtbl(tbl, lo, hi);\n}\n"
f = SRC.index("void fn_803D1C04(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *out) {")
g = SRC.index("\n}\n", f) + 3
F1 = SRC[f:g]
def loops(c):
    return ("    for (%s = 0; %s <= 15; %s++) {\n        ytbl[%s] = 0;\n    }\n" % ((c[0],) * 4) +
            "    for (%s = 16; %s <= 235; %s++) {\n        ytbl[%s] = (%s - 16) * 1.164f;\n    }\n" % ((c[1],) * 5) +
            "    for (%s = 236; %s <= 255; %s++) {\n        ytbl[%s] = 0xFF;\n    }\n" % ((c[2],) * 4) +
            body.replace("tbl[", "ztbl[") +
            "    for (%s = 0; %s <= 255; %s++) {\n        out[%s] = ztbl[ytbl[%s]];\n    }\n" % ((c[3],) * 5))
D = {"i": "    long i;\n", "j": "    int j;\n", "k": "    long k;\n"}
REPL = {}
for c in itertools.product("ik", repeat=4):
    for order in itertools.permutations("ijk"):
        name = "".join(c) + "_" + "".join(order)
        new = ("void fn_803D1C04(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *out) {\n"
               "    unsigned char *ytbl;\n    unsigned long *ztbl;\n" + "".join(D[o] for o in order) +
               "    ztbl = out + 0x100;\n    ytbl = (unsigned char *)(ztbl + 0x100);\n" + loops(c) + "}\n")
        REPL[name] = [(F1, new), (F2, "void fn_803D22F4(SfxZHn *hn, unsigned long lo, unsigned long hi, unsigned long *tbl) {\n    long i;\n    int j;\n" + body + "}\n")]
SCORE = ["fn_803D22F4", "fn_803D1C04"]
