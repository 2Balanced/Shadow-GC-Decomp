"""Wave 51 (R3): fn_8048A790 over an inline body (W51R3), the row loop's locals split between the
row block and a nested block around the column loop, in every order."""
import itertools, os
SCORE = ["fn_8048A790"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "..", "build", "t", "rs_f.c") if False else
            os.path.join(os.path.dirname(__file__), "..", "build", "t", "rs_f.c"), encoding="utf-8").read().replace("\r\n", "\n")
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImageResample.c"), encoding="utf-8").read().replace("\r\n", "\n")
a = _src.index("RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {")
NEWF = _src[_src.index("static inline RwImage *ImageResample"):_src.index("\n}\n", a) + 3]
OA = _o.index("RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {")
OLDF = _o[OA:_o.index("\n}\n", OA) + 3]
ROW0 = NEWF[NEWF.index("        u8 *pixel;\n"):NEWF.index("        srcY += yStep;\n")]
LOOP = ROW0[ROW0.index("        for (x = 0;"):]
D = {"p": "u8 *pixel;", "x": "s32 x;", "e": "s32 srcYEnd;", "s": "s32 srcX;"}
REPL = {"cur": [(OLDF, NEWF)]}
for outer in itertools.permutations("pxes"):
    for k in range(0, 3):
        # the last k of the inner-able ones (x, s) go to a nested block
        inner = [c for c in outer if c in "xs"][len([c for c in outer if c in "xs"]) - k:] if k else []
        for iperm in set(itertools.permutations(inner)):
            o = [c for c in outer if c not in inner]
            row = "".join("        %s\n" % D[c] for c in o) + "\n"
            row += "        srcYEnd = srcY + yStep - 1;\n        pixel = destImage->cpPixels + destImage->stride * y;\n"
            if inner:
                body = "".join("            %s\n" % D[c] for c in iperm) + "\n"
                body += "            srcX = 0;\n" + "".join("    " + l + "\n" for l in LOOP.split("\n")[:-1])
                row += "        {\n" + body + "        }\n"
            else:
                row += "        srcX = 0;\n" + LOOP
            REPL["n_%s_%s" % ("".join(o), "".join(iperm))] = [(OLDF, NEWF.replace(ROW0, row))]
