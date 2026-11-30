# Wave 43: RwImageApplyMask (fn_80488088) with `#pragma opt_propagation off` around it (92 rows to
# 32): the declaration orders of the mask copy's locals.
import itertools, os
NL = chr(10)
SCORE = ["fn_80488088"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImage.c"), encoding="utf-8").read()
HEAD = "RwImage *fn_80488088(RwImage *image, const RwImage *mask) {"
_a = _src.index(HEAD)
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_a:_b]
DECL_OLD = """        const u8 *maskRow = mask->cpPixels;
        const RwRGBA *maskPalette = mask->palette;
        u8 *imageRow = image->cpPixels;
        s32 maskDepth = mask->depth;
        s32 maskStride = mask->stride;
        s32 y;
"""
assert DECL_OLD in OLD
D = {"r": "        const u8 *maskRow = mask->cpPixels;\n",
     "p": "        const RwRGBA *maskPalette = mask->palette;\n",
     "i": "        u8 *imageRow = image->cpPixels;\n",
     "d": "        s32 maskDepth = mask->depth;\n",
     "s": "        s32 maskStride = mask->stride;\n",
     "y": "        s32 y;\n"}
REPL = {}
for perm in itertools.permutations("rpidsy"):
    body = OLD.replace(DECL_OLD, "".join(D[k] for k in perm))
    REPL["o_" + "".join(perm)] = [(OLD, "#pragma opt_propagation off" + NL + body + "#pragma opt_propagation reset" + NL)]
# the inner loops' locals at the row loop's scope (one src and x for both cases)
INNER_OLD = """        for (y = 0; y < image->height; y++) {
            u8 *dst = imageRow;

            switch (maskDepth) {
            case 4:
            case 8: {
                const u8 *src = maskRow;
                s32 x;

                for (x = 0; x < image->width; x++) {
                    dst[3] = maskPalette[*src++].alpha;
                    dst += 4;
                }
                break;
            }
            case 32: {
                const u8 *src = maskRow;
                s32 x;

                for (x = 0; x < image->width; x++) {
                    dst[3] = src[3];
                    src += 4;
                    dst += 4;
                }
                break;
            }
            }
"""
assert INNER_OLD in OLD
INNERS = {
 "rowscope": """        for (y = 0; y < image->height; y++) {
            u8 *dst = imageRow;
            const u8 *src = maskRow;
            s32 x;

            switch (maskDepth) {
            case 4:
            case 8:
                for (x = 0; x < image->width; x++) {
                    dst[3] = maskPalette[*src++].alpha;
                    dst += 4;
                }
                break;
            case 32:
                for (x = 0; x < image->width; x++) {
                    dst[3] = src[3];
                    src += 4;
                    dst += 4;
                }
                break;
            }
""",
 "rowscope2": """        for (y = 0; y < image->height; y++) {
            s32 x;
            const u8 *src = maskRow;
            u8 *dst = imageRow;

            switch (maskDepth) {
            case 4:
            case 8:
                for (x = 0; x < image->width; x++) {
                    dst[3] = maskPalette[*src++].alpha;
                    dst += 4;
                }
                break;
            case 32:
                for (x = 0; x < image->width; x++) {
                    dst[3] = src[3];
                    src += 4;
                    dst += 4;
                }
                break;
            }
""",
}
for ik, iv in INNERS.items():
    for perm in itertools.permutations("rpidsy"):
        body = OLD.replace(DECL_OLD, "".join(D[k] for k in perm)).replace(INNER_OLD, iv)
        REPL["%s_%s" % (ik, "".join(perm))] = [(OLD, "#pragma opt_propagation off" + NL + body + "#pragma opt_propagation reset" + NL)]
