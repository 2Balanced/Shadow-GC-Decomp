RB = "#define AIFF_RD16B(p) (((u16)(p)[1] << 8) | (p)[0])"
V = {
 "f1": "static inline u16 AIFF_RD16B(u8 *p) { u16 hi = p[1]; return (hi << 8) | p[0]; }",
 "f2": "static inline u16 AIFF_RD16B(u8 *p) { return (p[1] << 8) | p[0]; }",
 "f3": "static inline u16 AIFF_RD16B(u8 *p) { u16 v = p[1]; v <<= 8; v |= p[0]; return v; }",
 "f4": "static inline s32 AIFF_RD16B(u8 *p) { u16 v = p[1]; return (v << 8) | p[0]; }",
 "f5": "static inline u16 aiff_hl(u16 hi, u16 lo) { return (hi << 8) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f6": "static inline u16 aiff_hl(u16 hi, u8 lo) { return (hi << 8) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f7": "static inline s32 aiff_hl(u16 hi, u8 lo) { return (hi << 8) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f8": "static inline s32 aiff_hl(s32 hi, s32 lo) { return ((hi << 8) & 0xFF00) | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
 "f9": "#define AIFF_RD16B(p) ((((p)[1] << 8) & 0xFFFF00) | (p)[0])",
 "f10": "static inline u16 aiff_hl(u16 hi, u8 lo) { u16 v = hi << 8; return v | lo; }\n#define AIFF_RD16B(p) aiff_hl((p)[1], (p)[0])",
}
REPL = {k: [(RB, v)] for k, v in V.items()}
SCORE = ["fn_803B90A4"]
