"""Wave 60 (C3): fn_803C4ADC, direct-index form: colsim's second solution, one history pointer
with a single node live through the function (no partial restored node) plus `add` numbered above
the declared locals.  A single live-everywhere node from an identity inline at the entry
(histL = SameHist(histL), G3's fork, before the initial loads), and `add` read through a local
copy declared first (a declared local: index above the others)."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_adpcm_W60C3.py"), encoding="utf-8").read())
INL = "static inline s16 *SameHist(s16 *h) {\n    return h;\n}\n\n"
NB = "    nblk = nsmpl / 2;\n"
D["a"] = "    s32 a = add;\n"
def P(text, pr):
    return "".join("#pragma %s off\n" % p for p in pr) + text + "".join("#pragma %s reset\n" % p for p in pr)
def ident(ws, useA):
    def f(rest):
        for w in ws:
            rest = rest.replace("        hist%s = h%s;\n" % (w, w), "", 1)
            rest = rest.replace(NB, "    hist%s = SameHist(hist%s);\n" % (w, w) + NB, 1)
        if useA:
            rest = rest.replace("*key * mul + add", "*key * mul + a")
        return rest
    return f
REPL = {"base": [(OFN, OFN)]}
for ws in ("L", "R", "LR"):
    for useA in (0, 1):
        for pk, pr in (("", ()), ("np", ("opt_propagation",))):
            o = [n for n in O1 if n not in ["h" + w for w in ws]]
            if useA:
                o = ["a"] + o
            REPL["id%s_a%d_%s" % (ws, useA, pk)] = [(OFN, INL + P(make(o, "direct", None, ident(ws, useA)), pr))]
# RESULTS (wave 60): 113+ rows.
