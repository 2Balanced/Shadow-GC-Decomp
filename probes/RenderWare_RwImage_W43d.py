# Wave 43: RwImageCopy (fn_804893B8): optimizer pragmas x the row copy's declaration orders x the
# source stride in a local or read in the loop.
import itertools, os
NL = chr(10)
SCORE = ["fn_804893B8"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImage.c"), encoding="utf-8").read()
HEAD = "RwImage *fn_804893B8(RwImage *destImage, const RwImage *sourceImage) {"
_a = _src.index(HEAD)
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_a:_b]
DECL = """        u8 *dst;
        const u8 *src;
        s32 y;
        s32 srcStride;
        s32 rowBytes;
"""
assert DECL in OLD
D = {"d": "        u8 *dst;\n", "s": "        const u8 *src;\n", "y": "        s32 y;\n",
     "t": "        s32 srcStride;\n", "r": "        s32 rowBytes;\n"}
P = {"none": None, "cse": ("opt_common_subs", "off"), "licm": ("opt_loop_invariants", "off"),
     "life": ("opt_lifetimes", "off"), "prop": ("opt_propagation", "off"), "ptr": ("opt_pointer_analysis", "on"),
     "sr": ("opt_strength_reduction", "off")}
REPL = {}
for pk, pv in P.items():
    for perm in itertools.permutations("dsytr"):
        body = OLD.replace(DECL, "".join(D[k] for k in perm))
        if pv:
            body = "#pragma %s %s%s%s#pragma %s reset%s" % (pv[0], pv[1], NL, body, pv[0], NL)
        REPL["%s_%s" % (pk, "".join(perm))] = [(OLD, body)]
