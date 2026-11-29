# Wave 42 probes for RenderWare/RwImageResample: fn_8048A178 (the row-span mean).
# Retail's tail converts the pixel before the weight (its conversion slots run p0..p3, then the
# weight); the head and the prologue order are swept with it.
SYMBOLS = {
    "fn_8048A178": "void fn_8048A178(const RwImage *image, s32 x0, s32 x1, s32 y, RwRGBAReal *out) {",
}

TOPS = {
    "a0": """    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + first * 4;
""",
    "a1": """    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride;
    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;

    pixel += first * 4;
""",
    "a2": """    s32 row = y >> 16;
    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = image->cpPixels + row * image->stride + first * 4;
""",
    "a3": """    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + first * 4;
""",
    "a4": """    f32 width;
    s32 first;
    s32 last;
    const u8 *pixel;

    pixel = image->cpPixels + (y >> 16) * image->stride;
    width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    first = x0 >> 16;
    last = x1 >> 16;
    pixel += first * 4;
""",
    "a5": """    f32 width;
    s32 first;
    s32 last;
    const u8 *pixel;

    width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    pixel = image->cpPixels + (y >> 16) * image->stride;
    first = x0 >> 16;
    last = x1 >> 16;
    pixel += first << 2;
""",
}

HEADS = {
    "b0": """        s32 pos = (first + 1) << 16;
        f32 weight = (f32)(pos - x0) * (1.0f / 65536.0f);
        RwRGBAReal color;
        s32 i;

        RGBAREALFROMPIXEL(*out, pixel);
        RGBAREALSCALE(*out, weight);
""",
    "b1": """        s32 pos = (first + 1) << 16;
        f32 weight;
        RwRGBAReal color;
        s32 i;

        RGBAREALFROMPIXEL(*out, pixel);
        weight = (f32)(pos - x0) * (1.0f / 65536.0f);
        RGBAREALSCALE(*out, weight);
""",
}

TAILS = {
    "c0": """        weight = (f32)(x1 - pos) * (1.0f / 65536.0f);
        RGBAREALFROMPIXEL(color, pixel);
        RGBAREALSCALE(color, weight);
        RGBAREALADD(*out, color);
""",
    "c1": """        RGBAREALFROMPIXEL(color, pixel);
        weight = (f32)(x1 - pos) * (1.0f / 65536.0f);
        RGBAREALSCALE(color, weight);
        RGBAREALADD(*out, color);
""",
}

MID = """        pixel += 4;
        for (i = pos >> 16; i != last; i++) {
            RGBAREALFROMPIXEL(color, pixel);
            RGBAREALADD(*out, color);
            pixel += 4;
            pos += 0x10000;
        }
"""

FIRST = """
    if (first == last) {
        RGBAREALFROMPIXEL(*out, pixel);
        RGBAREALSCALE(*out, width);
    } else {
"""

END = """    }
    width = 1.0f / width;
    RGBAREALSCALE(*out, width);
"""

BODIES = {"fn_8048A178": {}}
for a, top in TOPS.items():
    for b, head in HEADS.items():
        for c, tail in TAILS.items():
            BODIES["fn_8048A178"][a + b + c] = top + FIRST + head + MID + tail + END

# Round 2: the prologue with the head and tail of a0b1c1.
TOPS2 = {
    "a6": """    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + (x0 >> 16) * 4;
    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
""",
    "a7": """    s32 first = x0 >> 16;
    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + first * 4;
    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 last = x1 >> 16;
""",
    "a8": """    f32 width = (f32)(x1 - x0) / 65536.0f;
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + first * 4;
""",
    "a9": """    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = image->cpPixels + image->stride * (y >> 16) + first * 4;
""",
    "a10": """    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = image->cpPixels + ((y >> 16) * image->stride + (first << 2));
""",
    "a11": """    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = &image->cpPixels[(y >> 16) * image->stride + first * 4];
""",
    "a12": """    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 row = y >> 16;
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = image->cpPixels + row * image->stride + first * 4;
""",
    "a13": """    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + first * 4;
    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
""",
    "a14": """    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = image->cpPixels + (first * 4 + (y >> 16) * image->stride);
""",
    "a15": """    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + (first << 2);
""",
    "a16": """    f32 width = (1.0f / 65536.0f) * (f32)(x1 - x0);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + first * 4;
""",
    "a17": """    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;
    const u8 *pixel = (const u8 *)image->cpPixels + (y >> 16) * image->stride + first * 4;
""",
}
for a, top in TOPS2.items():
    BODIES["fn_8048A178"][a + "b1c1"] = top + FIRST + HEADS["b1"] + MID + TAILS["c1"] + END

# Round 3: the image as a pointer to non-const (the const lever: retail loads the stride and the
# pixels after the width conversion's stores).
import os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), "..", "src", "RenderWare", "RwImageResample.c"),
            encoding="utf-8").read()
_a = _src.index("void fn_8048A178(")
_b = _src.index("/* The mean colour of a block", _a)
OLD_FN = _src[_a:_b]
SIG = "void fn_8048A178(const RwImage *image, s32 x0, s32 x1, s32 y, RwRGBAReal *out) {"
NSIG = "void fn_8048A178(RwImage *image, s32 x0, s32 x1, s32 y, RwRGBAReal *out) {"
REPL = {}
NL = chr(10)
for a in ("a0", "a1", "a3", "a4", "a5", "a6", "a7", "a9", "a12", "a13"):
    top = TOPS.get(a) or TOPS2.get(a)
    body = top + FIRST + HEADS["b1"] + MID + TAILS["c1"] + END
    REPL["nc_" + a] = [(OLD_FN, NSIG + NL + body + "}" + NL + NL),
                       ("fn_8048A178(image, x0, x1, y0, out);", "fn_8048A178((RwImage *)image, x0, x1, y0, out);"),
                       ("fn_8048A178(image, x0, x1, y0, out);", "fn_8048A178((RwImage *)image, x0, x1, y0, out);"),
                       ("fn_8048A178(image, x0, x1, pos, &row);", "fn_8048A178((RwImage *)image, x0, x1, pos, &row);"),
                       ("fn_8048A178(image, x0, x1, pos, &row);", "fn_8048A178((RwImage *)image, x0, x1, pos, &row);")]
SCORE = ["fn_8048A178"]

# Round 4: a6 (the pixel address first) gives retail's schedule; the 0x43300000 constant and the
# span position trade r8/r9. Declaration placement of the position and the other locals.
P6 = "image->cpPixels + (y >> 16) * image->stride + (x0 >> 16) * 4"
W6 = "(f32)(x1 - x0) * (1.0f / 65536.0f)"
HEAD_NODECL = """        RGBAREALFROMPIXEL(*out, pixel);
        weight = (f32)(pos - x0) * (1.0f / 65536.0f);
        RGBAREALSCALE(*out, weight);
"""
R4 = {
    "t2": ("    const u8 *pixel = " + P6 + ";\n    s32 first = x0 >> 16;\n    s32 last = x1 >> 16;\n    f32 width = " + W6 + ";\n", HEADS["b1"]),
    "t3": ("    s32 pos;\n    const u8 *pixel = " + P6 + ";\n    f32 width = " + W6 + ";\n    s32 first = x0 >> 16;\n    s32 last = x1 >> 16;\n",
           "        f32 weight;\n        RwRGBAReal color;\n        s32 i;\n\n        pos = (first + 1) << 16;\n" + HEAD_NODECL),
    "t4": ("    const u8 *pixel = " + P6 + ";\n    f32 width = " + W6 + ";\n    s32 first = x0 >> 16;\n    s32 last = x1 >> 16;\n    s32 pos;\n",
           "        f32 weight;\n        RwRGBAReal color;\n        s32 i;\n\n        pos = (first + 1) << 16;\n" + HEAD_NODECL),
    "t5": ("    f32 width;\n    s32 first;\n    s32 last;\n    const u8 *pixel;\n\n    pixel = " + P6 + ";\n    width = " + W6 + ";\n    first = x0 >> 16;\n    last = x1 >> 16;\n", HEADS["b1"]),
    "t6": ("    const u8 *pixel;\n    f32 width;\n    s32 first;\n    s32 last;\n\n    pixel = " + P6 + ";\n    width = " + W6 + ";\n    first = x0 >> 16;\n    last = x1 >> 16;\n", HEADS["b1"]),
    "t7": ("    s32 first;\n    s32 last;\n    f32 width;\n    const u8 *pixel;\n\n    pixel = " + P6 + ";\n    width = " + W6 + ";\n    first = x0 >> 16;\n    last = x1 >> 16;\n", HEADS["b1"]),
    "t8": ("    const u8 *pixel = " + P6 + ";\n    f32 width = " + W6 + ";\n    s32 first = x0 >> 16;\n    s32 last = x1 >> 16;\n",
           "        s32 i;\n        RwRGBAReal color;\n        f32 weight;\n        s32 pos = (first + 1) << 16;\n\n" + HEAD_NODECL),
    "t9": ("    const u8 *pixel = " + P6 + ";\n    f32 width = " + W6 + ";\n    s32 first = x0 >> 16;\n    s32 last = x1 >> 16;\n",
           "        RwRGBAReal color;\n        s32 pos = (first + 1) << 16;\n        f32 weight;\n        s32 i;\n\n" + HEAD_NODECL),
    "t10": ("    s32 pos;\n    f32 weight;\n    RwRGBAReal color;\n    s32 i;\n    const u8 *pixel = " + P6 + ";\n    f32 width = " + W6 + ";\n    s32 first = x0 >> 16;\n    s32 last = x1 >> 16;\n",
           "        pos = (first + 1) << 16;\n" + HEAD_NODECL),
    "t11": ("    const u8 *pixel = " + P6 + ";\n    f32 width = " + W6 + ";\n    s32 first = x0 >> 16;\n    s32 last = x1 >> 16;\n    s32 pos;\n    f32 weight;\n    RwRGBAReal color;\n    s32 i;\n",
           "        pos = (first + 1) << 16;\n" + HEAD_NODECL),
    "t12": ("    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + ((x0 >> 16) << 2);\n    f32 width = " + W6 + ";\n    s32 first = x0 >> 16;\n    s32 last = x1 >> 16;\n", HEADS["b1"]),
}
for name, (top, head) in R4.items():
    BODIES["fn_8048A178"][name] = top + FIRST + head + MID + TAILS["c1"] + END

# Round 5: every order of the four prologue statements (pixel with x0 >> 16 inline, or with first).
import itertools as _it
_ST = {
    "W": "    f32 width = " + W6 + ";\n",
    "P": "    const u8 *pixel = " + P6 + ";\n",
    "Q": "    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + first * 4;\n",
    "F": "    s32 first = x0 >> 16;\n",
    "L": "    s32 last = x1 >> 16;\n",
}
for perm in _it.permutations("WPFL"):
    BODIES["fn_8048A178"]["o_" + "".join(perm)] = "".join(_ST[c] for c in perm) + FIRST + HEADS["b1"] + MID + TAILS["c1"] + END
for perm in _it.permutations("WQFL"):
    if perm.index("F") < perm.index("Q"):
        BODIES["fn_8048A178"]["o_" + "".join(perm)] = "".join(_ST[c] for c in perm) + FIRST + HEADS["b1"] + MID + TAILS["c1"] + END
