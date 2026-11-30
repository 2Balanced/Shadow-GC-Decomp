# Wave 44: RwImageResample (fn_8048A790): retail ranks the two images (r25, r24) between the outer
# locals and the row locals. The parameters const and copied into locals declared at that place
# (the lever that closed RwString's unicode reader), in both orders; the row locals at function
# scope or in the loop.
import os, itertools
SCORE = ["fn_8048A790", "fn_8048A96C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwImageResample.c"), encoding="utf-8").read()
_a = _src.index("RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {")
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
def body(const, order, inner, initform):
    sig = {0: "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {",
           1: "RwImage *fn_8048A790(RwImage *const destImage, const RwImage *const sourceImage) {"}[const]
    D = {"d": "    RwImage *dest;\n", "s": "    const RwImage *source;\n"}
    DI = {"d": "    RwImage *dest = destImage;\n", "s": "    const RwImage *source = sourceImage;\n"}
    rows = "    u8 *pixel;\n    s32 srcYEnd;\n    s32 x;\n    s32 srcX;\n"
    t = sig + "\n    s32 y;\n    s32 xStep;\n    s32 srcY;\n    s32 yStep;\n    s32 destWidth;\n    s32 destHeight;\n    RwRGBAReal color;\n"
    t += "".join((DI if initform == "init" else D)[k] for k in order)
    if not inner: t += rows
    t += "\n"
    if initform == "assign": t += "".join("    %s = %s;\n" % (("dest", "destImage") if k == "d" else ("source", "sourceImage")) for k in order)
    t += """    destWidth = dest->width;
    destHeight = dest->height;
    srcY = 0;
    dest->flags |= source->flags & 2;
    xStep = 65536.0f * ((f32)source->width / (f32)destWidth);
    yStep = 65536.0f * ((f32)source->height / (f32)destHeight);
    for (y = 0; y < destHeight; y++) {
""" + (rows.replace("    ", "        ") + "\n" if inner else "") + """        srcYEnd = srcY + yStep - 1;
        pixel = dest->cpPixels + dest->stride * y;
        srcX = 0;
        for (x = 0; x < destWidth; x++) {
            fn_8048A50C(source, srcX, srcX + xStep - 1, srcY, srcYEnd, &color);
            srcX += xStep;
            pixel[0] = 255.0f * color.red + 0.5f;
            pixel[1] = 255.0f * color.green + 0.5f;
            pixel[2] = 255.0f * color.blue + 0.5f;
            pixel[3] = 255.0f * color.alpha + 0.5f;
            pixel += 4;
        }
        srcY += yStep;
    }
    return dest;
}
"""
    return t
REPL = {}
for const, order, inner, initform in itertools.product((0, 1), ("ds", "sd"), (0, 1), ("init", "assign")):
    REPL["c%d_%s_i%d_%s" % (const, order, inner, initform)] = [(OLD, body(const, order, inner, initform))]
