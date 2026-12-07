"""Wave 56 (R5): on top of W56R5c 'all' (scale through an inline int-to-float), TEX1's format:
through an inline, as a local set before the call, and the call's arguments through an inline."""
import re
SCORE = ["fn_8046E594"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
ANCH = "/* Writes a display list for `numIndices` vertices"
pat = re.compile(r"\(f32\)\((\(1 << .*?\) & 0x1F|1 << \(\(desc->vatA >> 25\) & 0x1F\)|\(1 << desc->vatC\) & 0x1F)\)\);")
found = pat.findall(src)
I1 = "static inline f32 rwToF32(s32 v) {\n    return (f32)v;\n}\n"
BASE = [(ANCH, I1 + ANCH)] + [("(f32)(%s));" % f, "rwToF32(%s));" % f) for f in found]
OLD = """                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (desc->vatB >> 1) & 7, numIndices, vertexSize,
                            rwToF32((1 << (desc->vatB >> 4)) & 0x1F));"""
REPL = {}
REPL["c_all"] = BASE
FI = "static inline u32 rwFmt(u32 v) {\n    return v & 7;\n}\n"
REPL["fi"] = BASE + [(ANCH, FI + ANCH), (OLD, OLD.replace("(desc->vatB >> 1) & 7", "rwFmt(desc->vatB >> 1)"))]
REPL["floc"] = BASE + [(OLD, "                u32 format = (desc->vatB >> 1) & 7;\n" + OLD.replace("(desc->vatB >> 1) & 7", "format"))]
REPL["sloc"] = BASE + [(OLD, "                f32 scale = rwToF32((1 << (desc->vatB >> 4)) & 0x1F);\n" + OLD.replace("rwToF32((1 << (desc->vatB >> 4)) & 0x1F)", "scale"))]
REPL["fsloc"] = BASE + [(OLD, "                u32 format = (desc->vatB >> 1) & 7;\n                f32 scale = rwToF32((1 << (desc->vatB >> 4)) & 0x1F);\n" + OLD.replace("rwToF32((1 << (desc->vatB >> 4)) & 0x1F)", "scale").replace("(desc->vatB >> 1) & 7", "format"))]
CI = """static inline void rwTex(u8 *dst, const RwTexCoords *tc, u32 fmt, u32 n, u32 size, f32 scale) {
    fn_8046A270(dst, tc, fmt, n, size, scale);
}
"""
REPL["ci"] = BASE + [(ANCH, CI + ANCH), (OLD, OLD.replace("fn_8046A270(", "rwTex("))]
CI2 = """static inline void rwTex(u8 *dst, const RwTexCoords *tc, u32 vat, u32 n, u32 size) {
    fn_8046A270(dst, tc, (vat >> 1) & 7, n, size, rwToF32((1 << (vat >> 4)) & 0x1F));
}
"""
REPL["ci2"] = BASE + [(ANCH, CI2 + ANCH), (OLD, "                rwTex(dst, (const RwTexCoords *)indices[attr], desc->vatB, numIndices, vertexSize);")]
FI2 = "static inline u32 rwFmt(u32 vat, u32 s) {\n    return (vat >> s) & 7;\n}\n"
REPL["fi2"] = BASE + [(ANCH, FI2 + ANCH), (OLD, OLD.replace("(desc->vatB >> 1) & 7", "rwFmt(desc->vatB, 1)"))]
