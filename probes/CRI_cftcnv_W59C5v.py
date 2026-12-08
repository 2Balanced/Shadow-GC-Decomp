"""cftcnv wave 59 (C5): on W59C5u's sk16: zero = 0 is rematerialisable (spill cost 15, spilled first);
retail keeps zero in r29 and spills the products instead.  Forms of zero's definition."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_cftcnv_W59C5s as S
SCORE = ["fn_8040977C"]
F2 = S.variant(S.MODEL + S.GQ)[0][1]
SK = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;\n"
SK16 = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n"
STEP = "        out0 += skip * 16;\n        out1 += skip * 16;\n"
STEP1 = "        out0 += skip;\n        out1 += skip;\n"
F2 = F2.replace(SK, SK16).replace(STEP, STEP1)


def v(*pairs):
    f = F2
    for o, n in pairs:
        assert o in f, o
        f = f.replace(o, n, 1)
    return [(S.F, f)]


ZY = "    zero = 0;\n    y = 0;\n"
ZD = "    register Sint32 zero;\n"
LOOP = "    for (; y < bh; y++) {\n"
A1E = "        mtspr GQR4, q\n    }\n"
REPL = {"base": [], "sk16": v()}
for tk, t in {"u32p": "Uint32 *", "vp": "void *", "u8p": "Uint8 *", "u32": "Uint32 ", "s16": "Sint16 ", "u8": "Uint8 "}.items():
    REPL["zt_" + tk] = v((ZD, "    register %szero;\n" % t))
REPL["z_twice"] = v((LOOP, "    zero = 0;\n" + LOOP))
REPL["z_copy"] = v((ZY, "    y = 0;\n    zero = y;\n"))
REPL["z_chain"] = v((ZY, "    zero = y = 0;\n"))
REPL["z_chain2"] = v((ZY, "    y = zero = 0;\n"))
REPL["z_asm_in"] = v((ZY, "    y = 0;\n"), (A1E, "        mtspr GQR4, q\n        li zero, 0\n    }\n"))
REPL["z_asm_sep"] = v((ZY, "    asm { li zero, 0 }\n    y = 0;\n"))
REPL["z_x"] = v((ZY, "    zero = x = 0;\n    y = 0;\n"))
