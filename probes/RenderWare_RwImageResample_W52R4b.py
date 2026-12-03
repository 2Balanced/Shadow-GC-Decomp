"""Wave 52 (R4): fn_8048A790 with the parameters copied into function locals declared after the
outer locals (numbered above the row locals), in several places and orders."""
import itertools, os
SCORE = ["fn_8048A790", "fn_8048A96C"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImageResample.c"), encoding="utf-8").read().replace("\r\n", "\n")
OA = _o.index("RwImage *fn_8048A790(")
F = _o[OA:_o.index("\n}\n", OA) + 3]
B = F.replace("RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {",
              "RwImage *fn_8048A790(RwImage *dstArg, const RwImage *srcArg) {")
DECL = "    s32 destHeight;\n"
REPL = {"cur": []}
D = {"s": "    const RwImage *sourceImage;\n", "d": "    RwImage *destImage;\n"}
for order in ("sd", "ds"):
    for asg in ("sd", "ds"):
        a = "".join({"s": "    sourceImage = srcArg;\n", "d": "    destImage = dstArg;\n"}[c] for c in asg)
        f = B.replace(DECL, DECL + "".join(D[c] for c in order))
        f = f.replace("    destWidth = destImage->width;\n", a + "    destWidth = destImage->width;\n")
        REPL["after_%s_%s" % (order, asg)] = [(F, f)]
        f2 = B.replace("    s32 y;\n", "".join(D[c] for c in order) + "    s32 y;\n")
        f2 = f2.replace("    destWidth = destImage->width;\n", a + "    destWidth = destImage->width;\n")
        REPL["first_%s_%s" % (order, asg)] = [(F, f2)]
        f3 = B.replace("    RwRGBAReal color;\n", "    RwRGBAReal color;\n" + "".join(D[c] for c in order))
        f3 = f3.replace("    destWidth = destImage->width;\n", a + "    destWidth = destImage->width;\n")
        REPL["last_%s_%s" % (order, asg)] = [(F, f3)]
for k in list(REPL):
    if k == "cur":
        continue
    for pr in ("opt_propagation", "opt_lifetimes", "opt_common_subs"):
        (old, new), = REPL[k]
        REPL[k + "_" + pr] = [(old, "#pragma %s off\n" % pr + new + "#pragma %s reset\n" % pr)]
for pr in ("opt_propagation", "opt_lifetimes"):
    REPL["cur_" + pr] = [(F, "#pragma %s off\n" % pr + F + "#pragma %s reset\n" % pr)]
