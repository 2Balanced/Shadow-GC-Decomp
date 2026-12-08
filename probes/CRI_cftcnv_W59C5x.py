"""cftcnv wave 59 (C5): fn_8040977C with the GQR save's registers as variables (W59C5q v1, the inner
asm keeps its named registers): declaration orders and the skip * 16 step."""
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_8040977C"]
a = SRC.index("void fn_8040977C(CftDst *dst, CftArg *arg) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
body = F[F.index("    Uint32 *c;\n"):]
body = body.replace("""    asm {
        mfspr r0, GQR4
        li r6, 4
        lwz r5, c
        oris r6, r6, 4
        stw r0, 0(r5)
        mtspr GQR4, r6
    }
""", """    asm {
        mfspr g, GQR4
        li q, 4
        lwz cp, c
        oris q, q, 4
        stw g, 0(cp)
        mtspr GQR4, q
    }
""").replace("""    asm {
        lwz r3, c
        lwz r0, 0(r3)
        mtspr GQR4, r0
    }
""", """    asm {
        lwz cp2, c
        lwz g2, 0(cp2)
        mtspr GQR4, g2
    }
""")
TYPES = {"out0": "Uint32 *", "out1": "Uint32 *", "ys": "Uint32 *", "pu0": "Uint16 *", "pv0": "Uint16 *",
         "pu1": "Uint16 *", "pv1": "Uint16 *", "u": "Uint16 *", "v": "Uint16 *", "ytab": "Float32 *",
         "crr": "Float32 *", "cbb": "Float32 *", "crg": "Float32 *", "cbg": "Float32 *", "ystr": "Sint32 ",
         "ystr2": "Sint32 ", "zero": "Sint32 ", "y": "Sint32 ", "g": "Uint32 ", "q": "Uint32 ",
         "cp": "Uint32 *", "g2": "Uint32 ", "cp2": "Uint32 *"}
CUR = ["out0", "out1", "ys", "pu0", "pv0", "pu1", "pv1", "u", "v", "ytab", "crr", "cbb", "crg", "cbg",
       "ystr", "ystr2", "zero", "y"]
MODEL = ["ystr2", "ystr", "cbg", "crg", "cbb", "crr", "ytab", "out0", "out1", "zero",
         "ys", "pu0", "pv0", "y", "u", "v", "pu1", "pv1"]
GQ = ["g", "q", "cp", "g2", "cp2"]
SK = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;\n"
SK16 = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n"
STEP = "        out0 += skip * 16;\n        out1 += skip * 16;\n"
STEP1 = "        out0 += skip;\n        out1 += skip;\n"


def variant(order, sk=False):
    s = ""
    for n in order:
        s += "    register %s%s;\n" % (TYPES[n], n)
    s += "    register Float32 alpha;\n"
    b = body
    if sk:
        b = b.replace(SK, SK16).replace(STEP, STEP1)
    return [(F, F[:F.index("    register Uint32 *out0;\n")] + s + b)]


REPL = {"base": []}
for k, o in {"cur": CUR, "model": MODEL, "rmodel": list(reversed(MODEL))}.items():
    for gk, go in {"gq_": GQ + o, "_gq": o + GQ}.items():
        REPL[k + gk] = variant(go)
        REPL[k + gk + "_sk"] = variant(go, True)
