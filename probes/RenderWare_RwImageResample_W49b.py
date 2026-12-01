"""Wave 49 (r1): fn_8048A790, inline accessors in the prologue (more neighbours for the parameters)."""
SCORE = ["fn_8048A790"]
H = "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {\n"
XTRA = """static inline s32 ImgW(const RwImage *i) { return i->width; }
static inline s32 ImgH(const RwImage *i) { return i->height; }
static inline s32 ImgF(const RwImage *i) { return i->flags; }
static inline s32 Step(s32 a, s32 b) { return 65536.0f * ((f32)a / (f32)b); }
"""
P = """    destWidth = destImage->width;
    destHeight = destImage->height;
    srcY = 0;
    destImage->flags |= sourceImage->flags & 2;
    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);
    yStep = 65536.0f * ((f32)sourceImage->height / (f32)destHeight);
"""
import itertools
OPTS = {
 "dw": ("    destWidth = destImage->width;\n", "    destWidth = ImgW(destImage);\n"),
 "dh": ("    destHeight = destImage->height;\n", "    destHeight = ImgH(destImage);\n"),
 "fl": ("sourceImage->flags & 2", "ImgF(sourceImage) & 2"),
 "sw": ("(f32)sourceImage->width", "(f32)ImgW(sourceImage)"),
 "sh": ("(f32)sourceImage->height", "(f32)ImgH(sourceImage)"),
 "st": ("    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);\n    yStep = 65536.0f * ((f32)sourceImage->height / (f32)destHeight);\n",
        "    xStep = Step(sourceImage->width, destWidth);\n    yStep = Step(sourceImage->height, destHeight);\n"),
}
REPL = {}
keys = list(OPTS)
for n in range(1, len(keys) + 1):
    for combo in itertools.combinations(keys, n):
        if "st" in combo and ("sw" in combo or "sh" in combo):
            continue
        p = P
        for k in combo:
            p = p.replace(*OPTS[k])
        REPL["_".join(combo)] = [(H, XTRA + H), (P, p)]
