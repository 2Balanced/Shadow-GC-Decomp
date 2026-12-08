"""Wave 59 (C3): diagnostics (not candidate sources): which uses of a pointer parameter make GC/2.7
keep `MR v = r6` (a node coalesced into the argument register) for histL."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
END = "    histR[1] = s2R;\n"
INI = "    nblk = nsmpl / 2;\n"
REPL = {"base": [(OFN, OFN)]}
REPL["xret"] = [(OFN, OFN.replace("    return nsmpl;\n}", "    return (s32)histL;\n}"))]
REPL["xcmp"] = [(OFN, OFN.replace(INI, "    if (histL == histR) {\n        return 0;\n    }\n" + INI))]
REPL["xglob"] = [(OFN, OFN.replace(END, END + "    lbl_805A7EF8 = (s32)histL;\n"))]
REPL["xstep"] = [(OFN, OFN.replace("            dstR += 2;\n", "            dstR += 2;\n            histL += 0;\n"))]
REPL["xcond"] = [(OFN, OFN.replace("        src += 0x12;\n", "        src += 0x12;\n        if (scaleL == 0) {\n            histL = dstL;\n        }\n"))]
