"""Wave 55 (R4): RtCharsetSetColors from the 7-row form (W55R4b c_pistimre): the stride, the
pixels and the tile count swap r29/r31, so try where the stride and the pixels are read."""
SCORE = ["fn_80478C14"]
OLDH = """static inline void CharsetDrawFont(s32 stride, u8 *pixels, const RtCharsetDesc *desc, const u8 *font) {
    u8 *line;
    s32 row;
    s32 column;
    u8 *p;
    s32 y;
    s32 c;
"""
NEWH = """static inline void CharsetDrawFont(s32 stride, u8 *pixels, const RtCharsetDesc *desc, const u8 *fontData) {
    u8 *line;
    const u8 *font;
    u8 *p;
    s32 y;
    s32 c;
    s32 row;
    s32 column;
"""
BASE = []  # the source already has the W55R4b c_pistimre form
BODY = """                palette[0] = *backGround;
                palette[1] = *foreGround;
                pixels = img->cpPixels;
                stride = img->stride;
"""
REPL = {"base": BASE}
V = {
 "fg_st_bg_pi": """                palette[1] = *foreGround;
                stride = img->stride;
                palette[0] = *backGround;
                pixels = img->cpPixels;
""",
 "st_first": """                stride = img->stride;
                palette[0] = *backGround;
                palette[1] = *foreGround;
                pixels = img->cpPixels;
""",
 "bg_st_fg_pi": """                palette[0] = *backGround;
                stride = img->stride;
                palette[1] = *foreGround;
                pixels = img->cpPixels;
""",
 "st_bg_fg_pi": """                stride = img->stride;
                palette[0] = *backGround;
                pixels = img->cpPixels;
                palette[1] = *foreGround;
""",
 "pi_st_after": """                palette[0] = *backGround;
                palette[1] = *foreGround;
                stride = img->stride;
                pixels = img->cpPixels;
""",
 "fg_bg": """                palette[1] = *foreGround;
                palette[0] = *backGround;
                pixels = img->cpPixels;
                stride = img->stride;
""",
}
for k, v in V.items():
    REPL[k] = BASE + [(BODY, v)]
CALL = "                CharsetDrawFont(stride, pixels, &desc, fn_80478AE8(&desc, &size));\n"
DECLS = "    u8 *pixels;\n    s32 stride;\n"
REPL["direct_both"] = [(BODY, "                palette[0] = *backGround;\n                palette[1] = *foreGround;\n"), (DECLS, ""),
                       (CALL, "                CharsetDrawFont(img->stride, img->cpPixels, &desc, fn_80478AE8(&desc, &size));\n")]
REPL["direct_stride"] = [(BODY, "                palette[0] = *backGround;\n                palette[1] = *foreGround;\n                pixels = img->cpPixels;\n"), (DECLS, "    u8 *pixels;\n"),
                       (CALL, "                CharsetDrawFont(img->stride, pixels, &desc, fn_80478AE8(&desc, &size));\n")]
REPL["direct_pixels"] = [(BODY, "                palette[0] = *backGround;\n                palette[1] = *foreGround;\n                stride = img->stride;\n"), (DECLS, "    s32 stride;\n"),
                       (CALL, "                CharsetDrawFont(stride, img->cpPixels, &desc, fn_80478AE8(&desc, &size));\n")]
