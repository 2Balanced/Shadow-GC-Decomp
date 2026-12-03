"""Wave 52 (R4): fn_8048A790 over a static inline body, row-local declaration orders, and
fn_8048A96C calling the body directly or through fn_8048A790."""
import itertools, os
SCORE = ["fn_8048A790", "fn_8048A96C"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImageResample.c"), encoding="utf-8").read().replace("\r\n", "\n")
_v = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "rs1.c"), encoding="utf-8").read().replace("\r\n", "\n")
OA = _o.index("RwImage *fn_8048A790(")
OLDF = _o[OA:_o.index("\n}\n", OA) + 3]
NA = _v.index("static inline RwImage *ImageResample")
NEWF = _v[NA:_v.index("\n}\n", _v.index("RwImage *fn_8048A790(")) + 3]
ROWD = "        u8 *pixel;\n        s32 x;\n        s32 srcYEnd;\n        s32 srcX;\n"
D = {"p": "u8 *pixel;", "x": "s32 x;", "e": "s32 srcYEnd;", "s": "s32 srcX;"}
REPL = {"cur": []}
for perm in itertools.permutations("pxes"):
    rd = "".join("        %s\n" % D[c] for c in perm)
    nf = NEWF.replace(ROWD, rd)
    REPL["i_" + "".join(perm)] = [(OLDF, nf)]
    REPL["d_" + "".join(perm)] = [(OLDF, nf), ("fn_8048A790(dstImage, tmpImage)", "ImageResample(dstImage, tmpImage)"),
                                  ("fn_8048A790(dstImage, srcImage)", "ImageResample(dstImage, srcImage)")]
