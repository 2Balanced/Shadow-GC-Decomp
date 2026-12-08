"""Wave 58 (C3): fn_803C4ADC: which parameters keep a variable of their own (an MR'd parameter
coalesced into its argument register still counts as a neighbour of every value live with it).
Tracing: src/nsmpl/dstL/dstR are such nodes in ours, histL/histR/k0/k1 are read straight from
their registers; retail's graph behaves as if two or three more such nodes were live everywhere."""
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
DECL = "    s32 v1R;\n"
REPL = {"base": [(OFN, OFN)]}
def cp(f, names, where="top"):
    d = "".join("    s16 *%s;\n" % n for n, _ in names)
    a = "".join("    %s = %s;\n" % (n, p) for n, p in names)
    f = f.replace(DECL, DECL + d)
    f = f.replace("    nblk = nsmpl / 2;\n", a + "    nblk = nsmpl / 2;\n")
    for n, p in names:
        if where in ("top", "both"):
            f = f.replace("= %s[" % p, "= %s[" % n)
        if where in ("end", "both"):
            f = f.replace("    %s[" % p, "    %s[" % n)
    return f
REPL["hcopy"] = [(OFN, cp(OFN, [("hL", "histL"), ("hR", "histR")], "both"))]
REPL["hcopyend"] = [(OFN, cp(OFN, [("hL", "histL"), ("hR", "histR")], "end"))]
REPL["hcopytop"] = [(OFN, cp(OFN, [("hL", "histL"), ("hR", "histR")], "top"))]
# hist pointers advanced at the end, so the parameter itself is written
REPL["hadv"] = [(OFN, OFN.replace(END, "    *histL = s1L;\n    histL++;\n    *histL = s2L;\n    *histR = s1R;\n    histR++;\n    *histR = s2R;\n"))]
# values read through a pointer that walks
REPL["hwalk"] = [(OFN, OFN.replace(INI, "    s1L = *histL++;\n    s2L = *histL;\n    s1R = *histR++;\n    s2R = *histR;\n").replace(END, "    *histL-- = s2L;\n    *histL = s1L;\n    *histR-- = s2R;\n    *histR = s1R;\n"))]
# Diagnostics (not candidate sources): what keeps a parameter in a variable of its own.
REPL["xret"] = [(OFN, OFN.replace("    return nsmpl;\n}", "    return nblk * 2;\n}"))]
REPL["xhval"] = [(OFN, OFN.replace(END, "    if (histL != histR) {\n" + END.replace("    ", "        ") + "    }\n"))]
REPL["xhidx"] = [(OFN, OFN.replace(END, "    histL[0] = s1L;\n    histL[1] = s2L;\n    histR[nblk - nblk] = s1R;\n    histR[1] = s2R;\n"))]
