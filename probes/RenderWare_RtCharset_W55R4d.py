"""Wave 55 (R4): RtCharsetSetColors with the stride and the pixels passed straight to the helper
(cur: 6 rows). inner (the helper calls the layout itself) and argorder (the font argument first)
both give 0 rows; inner is the form now in the source, so its anchors no longer apply."""
SCORE = ["fn_80478C14"]
REPL = {"cur": []}
H = "static inline void CharsetDrawFont(s32 stride, u8 *pixels, const RtCharsetDesc *desc, const u8 *fontData) {"
C = "CharsetDrawFont(img->stride, img->cpPixels, &desc, fn_80478AE8(&desc, &size));"
REPL["inner"] = [(H, "static inline void CharsetDrawFont(s32 stride, u8 *pixels, RtCharsetDesc *desc, s32 *size) {"),
                 ("    font = fontData;", "    font = fn_80478AE8(desc, size);"),
                 (C, "CharsetDrawFont(img->stride, img->cpPixels, &desc, &size);")]
REPL["inner_ps"] = [(H, "static inline void CharsetDrawFont(u8 *pixels, s32 stride, RtCharsetDesc *desc, s32 *size) {"),
                 ("    font = fontData;", "    font = fn_80478AE8(desc, size);"),
                 (C, "CharsetDrawFont(img->cpPixels, img->stride, &desc, &size);")]
REPL["argorder"] = [(H, "static inline void CharsetDrawFont(const u8 *fontData, s32 stride, u8 *pixels, const RtCharsetDesc *desc) {"),
                 (C, "CharsetDrawFont(fn_80478AE8(&desc, &size), img->stride, img->cpPixels, &desc);")]
