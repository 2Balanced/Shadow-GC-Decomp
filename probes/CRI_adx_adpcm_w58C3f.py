"""Wave 58 (C3): fn_803C4ADC: the history pointers kept as variables of their own (a coalesced
node live through the loop adds a neighbour to every value)."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
END = "    histL[0] = s1L;\n    histL[1] = s2L;\n    histR[0] = s1R;\n    histR[1] = s2R;\n"
REPL = {"base": [(OFN, OFN)]}
REPL["inc"] = [(OFN, OFN.replace(END, "    *histL++ = s1L;\n    *histL = s2L;\n    *histR++ = s1R;\n    *histR = s2R;\n"))]
REPL["incL"] = [(OFN, OFN.replace(END, "    *histL++ = s1L;\n    *histL = s2L;\n    histR[0] = s1R;\n    histR[1] = s2R;\n"))]
REPL["incR"] = [(OFN, OFN.replace(END, "    histL[0] = s1L;\n    histL[1] = s2L;\n    *histR++ = s1R;\n    *histR = s2R;\n"))]
INI = "    s1L = histL[0];\n    s2L = histL[1];\n    s1R = histR[0];\n    s2R = histR[1];\n"
REPL["inc2"] = [(OFN, OFN.replace(END, "    histL[1] = s2L;\n    histL[0] = s1L;\n    histR[1] = s2R;\n    histR[0] = s1R;\n").replace(INI, "    s1L = *histL++;\n    s2L = *histL--;\n    s1R = *histR++;\n    s2R = *histR--;\n"))]
