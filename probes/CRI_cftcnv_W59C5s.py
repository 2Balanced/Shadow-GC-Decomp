"""cftcnv wave 59 (C5): fn_8040977C with every GPR of its asm statements a register variable (no
register named: GC/2.7 takes named registers out of the allocator's set), in declaration orders.
Retail's registers read as one colouring: volatile r0, r3.. upward, then r31 downward."""
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_8040977C"]
a = SRC.index("void fn_8040977C(CftDst *dst, CftArg *arg) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
DECL_OLD = F[F.index("    register Uint32 *out0;\n"):F.index("    Uint32 *c;\n")]
TEMPS = ["a8", "a10", "a12", "a15", "a16", "a17", "a23", "a24", "a25"]
body = F[F.index("    Uint32 *c;\n"):]
i0 = body.index("        for (x = 0; x < bw; x++) {\n")
i1 = body.index("        ys += ypw * 3;\n")
inner = body[i0:i1]
inner = re.sub(r"\br(8|10|12|15|16|17|23|24|25)\b", lambda m: "a" + m.group(1), inner)
body = body[:i0] + inner + body[i1:]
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
for t in TEMPS:
    TYPES[t] = "Sint32 "
CUR = ["out0", "out1", "ys", "pu0", "pv0", "pu1", "pv1", "u", "v", "ytab", "crr", "cbb", "crg", "cbg",
       "ystr", "ystr2", "zero", "y"]
MODEL = ["ystr2", "ystr", "cbg", "crg", "cbb", "a8", "crr", "a10", "ytab", "a12", "out0", "out1", "zero",
         "ys", "pu0", "pv0", "a25", "a24", "a23", "y", "u", "v", "pu1", "pv1", "a17", "a16", "a15"]
GQ = ["g", "q", "cp", "g2", "cp2"]


def decl(order):
    s = ""
    for n in order:
        s += "    register %s%s;\n" % (TYPES[n], n)
    return s + "    register Float32 alpha;\n"


def variant(order):
    return [(F, F[:F.index("    register Uint32 *out0;\n")] + decl(order) + body)]


REPL = {"base": []}
REPL["cur_t_gq"] = variant(CUR + TEMPS + GQ)
REPL["t_cur_gq"] = variant(TEMPS + CUR + GQ)
REPL["model_gq"] = variant(MODEL + GQ)
REPL["gq_model"] = variant(GQ + MODEL)
REPL["rmodel_gq"] = variant(list(reversed(MODEL)) + GQ)
REPL["gq_rmodel"] = variant(GQ + list(reversed(MODEL)))
