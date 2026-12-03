RB = "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | (p)[0])"
V = {
 "a": "#define AIFF_RD16B(p) (((u32)(u16)(p)[1] << 8) | (p)[0])",
 "b": "#define AIFF_RD16B(p) ((u16)(((p)[1] << 8) | (p)[0]))",
 "c": "#define AIFF_RD16B(p) (((s16)(p)[1] << 8) | (p)[0])",
 "d": "#define AIFF_RD16B(p) (((p)[1] << 8) + (p)[0])",
 "e": "#define AIFF_RD16B(p) ((p)[0] + ((p)[1] << 8))",
 "f": "#define AIFF_RD16B(p) (((u16)((p)[1] << 8)) | (p)[0])",
 "g": "#define AIFF_RD16B(p) ((u16)((p)[1] * 256 + (p)[0]))",
 "h": "#define AIFF_RD16B(p) (((u16)((u16)(p)[1] << 8)) | (u16)(p)[0])",
 "i": "#define AIFF_RD16B(p) (*(u16 *)(p))",
 "j": "#define AIFF_RD16B(p) ((u16)((s16)(p)[1] << 8) | (p)[0])",
 "k": "#define AIFF_RD16B(p) (((int)(p)[1] << 8) | (int)(p)[0])",
 "l": "#define AIFF_RD16B(p) ((((p)[1] & 0xFFFF) << 8) | (p)[0])",
}
REPL = {k: [(RB, v)] for k, v in V.items()}
SCORE = ["fn_803B90A4"]
