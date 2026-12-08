"""Wave 59 (C3): fn_803C4ADC: forms that could keep histL/histR in a variable (an `MR v = r6` the
copy propagation leaves) combined with dead assignments under opt_dead_assignments off: the
pointer stepped between the two stores (the step then dead after the last store), dead steps after
the last use, a dead clear placed between the loads and the loop."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
END = "    histL[0] = s1L;\n    histL[1] = s2L;\n    histR[0] = s1R;\n    histR[1] = s2R;\n"
INI = "    s1L = histL[0];\n    s2L = histL[1];\n    s1R = histR[0];\n    s2R = histR[1];\n"
REPL = {"base": [(OFN, OFN)]}
def V(f, pr=("opt_dead_assignments",)):
    pre = "".join("#pragma %s off\n" % p for p in pr)
    post = "".join("#pragma %s reset\n" % p for p in pr)
    return [(OFN, pre + f + post)]
ADV = "    *histL++ = s1L;\n    *histL++ = s2L;\n    *histR++ = s1R;\n    *histR++ = s2R;\n"
REPL["adv"] = V(OFN.replace(END, ADV))
REPL["advnp"] = V(OFN.replace(END, ADV), ("opt_dead_assignments", "opt_propagation"))
REPL["advlt"] = V(OFN.replace(END, ADV), ("opt_dead_assignments", "opt_lifetimes"))
ADV2 = "    *histL = s1L;\n    histL++;\n    *histL = s2L;\n    histL++;\n    *histR = s1R;\n    histR++;\n    *histR = s2R;\n    histR++;\n"
REPL["adv2"] = V(OFN.replace(END, ADV2))
INI2 = "    s1L = *histL++;\n    s2L = *histL--;\n    s1R = *histR++;\n    s2R = *histR--;\n"
REPL["ini2"] = V(OFN.replace(INI, INI2))
REPL["ini2adv"] = V(OFN.replace(INI, INI2).replace(END, ADV))
REPL["deadtop"] = V(OFN.replace(END, END + "    histL = 0;\n    histR = 0;\n").replace(INI, INI + "    histL = histL;\n    histR = histR;\n"))
REPL["np"] = V(OFN, ("opt_propagation",))
REPL["npdead"] = V(OFN.replace(END, END + "    histL = 0;\n    histR = 0;\n"), ("opt_dead_assignments", "opt_propagation"))
