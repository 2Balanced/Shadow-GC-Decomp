"""Wave 58 (R2): fn_8046DA24 on W58R2h 'vp' (93 rows, register-blind 0): the strip copy's counter.
Retail counts both copy loops of an expansion in one register (r30); with one `k` the second loop's
counter is a later web (coloured first).  Block-local counters, a while form, counting n down."""
SCORE = ["fn_8046DA24"]
src = open("build/t/vp.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("static inline void rwCopyStrip(")
b = src.index("\n}\n", a) + 3
INL = src[a:b]
def body(decl1, decl2, h1, h2, top="    u32 k;\n"):
    return ("static inline void rwCopyStrip(void *dst, u16 *src, u32 n, u32 vertexSize, u32 indexType) {\n" + top +
            "    if (indexType == 2) {\n" + decl1 + "        " + h1 + " {\n            *(u8 *)dst = *src;\n            src++;\n            dst = (u8 *)dst + vertexSize;\n        }\n"
            "    } else if (indexType == 3) {\n" + decl2 + "        " + h2 + " {\n            *(u16 *)dst = *src;\n            src++;\n            dst = (u8 *)dst + vertexSize;\n        }\n    }\n}\n")
F = "for (k = 0; k < n; k++)"
REPL = {
 "base": [(orig, src)],
 "blk": [(orig, src.replace(INL, body("        u32 k;\n\n", "        u32 k;\n\n", F, F, top="")))],
 "blk1": [(orig, src.replace(INL, body("", "        u32 k;\n\n", F, F, top="    u32 k;\n")))],
 "two": [(orig, src.replace(INL, body("", "", F, F.replace("k", "j"), top="    u32 k;\n    u32 j;\n")))],
 "two_r": [(orig, src.replace(INL, body("", "", F, F.replace("k", "j"), top="    u32 j;\n    u32 k;\n")))],
 "k0": [(orig, src.replace(INL, body("", "", "for (; k < n; k++)", "for (; k < n; k++)", top="    u32 k = 0;\n")))],
}
