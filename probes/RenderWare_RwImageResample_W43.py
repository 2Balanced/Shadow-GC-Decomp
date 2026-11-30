# Wave 43: RwImageResample (fn_8048A790) with its body in an inline helper (the helper's parameters
# are locals of their own, coloured ahead of the row locals), and the pragmas.
import os
NL = chr(10)
SCORE = ["fn_8048A790", "fn_8048A96C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImageResample.c"), encoding="utf-8").read()
HEAD = "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {"
_a = _src.index(HEAD)
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_a:_b]
BODY = OLD[len(HEAD):]
REPL = {}
for kind in ("inline", "static"):
    helper = ("static inline " if kind == "inline" else "static ") + "RwImage *ImageResample(RwImage *destImage, const RwImage *sourceImage) {" + BODY
    wrapper = NL + HEAD + NL + "    return ImageResample(destImage, sourceImage);" + NL + "}" + NL
    REPL["wrap_" + kind] = [(OLD, helper + wrapper)]
    for pk, (pn, pv) in {"life": ("opt_lifetimes", "off"), "prop": ("opt_propagation", "off"), "cse": ("opt_common_subs", "off")}.items():
        REPL["wrap_%s_%s" % (kind, pk)] = [(OLD, "#pragma %s %s%s" % (pn, pv, NL) + helper + wrapper + "#pragma %s reset%s" % (pn, NL))]
