"""Wave 58 (R2): fn_8046DA24 - retail's unrolled copies step a separate register per copy.  A pointer
step written through a cast (`dst = (u8 *)dst + vertexSize` on a void pointer, or through u32) makes
each unrolled copy's step a new value (a chain of adds) in GC 1.3.2; a plain `dst += vertexSize` on a
u8 pointer stays in place (build/t small cases)."""
SCORE = ["fn_8046DA24"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
INL8 = "            *dst = *src;\n            src++;\n            dst += vertexSize;\n"
INL16 = "            *(u16 *)dst = *src;\n            src++;\n            dst += vertexSize;\n"
T8 = "            *out = *attrIndices;\n            attrIndices++;\n            out += vertexSize;\n"
T16 = "            *(u16 *)out = *attrIndices;\n            attrIndices++;\n            out += vertexSize;\n"
for s in (INL8, INL16, T8, T16):
    assert s in src, s
def vv(i8, i16, t8, t16, extra=()):
    return [(INL8, i8), (INL16, i16), (T8, t8), (T16, t16)] + list(extra)
VOIDP = [("static inline void rwCopyStrip(u8 *dst,", "static inline void rwCopyStrip(void *dst,"),
         ("u32 indexType, s32 swap, u8 *out) {", "u32 indexType, s32 swap, void *out) {"),
         ("u32 indexType, s32 swap, u8 *out);", "u32 indexType, s32 swap, void *out);"),
         ("rwCopyStrip(&out[numStrips * 3 + numVertices * vertexSize]", "rwCopyStrip((u8 *)out + numStrips * 3 + numVertices * vertexSize")]
REPL = {
 "base": [],
 "voidp": vv("            *(u8 *)dst = *src;\n            src++;\n            dst = (u8 *)dst + vertexSize;\n",
             "            *(u16 *)dst = *src;\n            src++;\n            dst = (u8 *)dst + vertexSize;\n",
             "            *(u8 *)out = *attrIndices;\n            attrIndices++;\n            out = (u8 *)out + vertexSize;\n",
             "            *(u16 *)out = *attrIndices;\n            attrIndices++;\n            out = (u8 *)out + vertexSize;\n", VOIDP),
 "u32cast": vv("            *dst = *src;\n            src++;\n            dst = (u8 *)((u32)dst + vertexSize);\n",
             "            *(u16 *)dst = *src;\n            src++;\n            dst = (u8 *)((u32)dst + vertexSize);\n",
             "            *out = *attrIndices;\n            attrIndices++;\n            out = (u8 *)((u32)out + vertexSize);\n",
             "            *(u16 *)out = *attrIndices;\n            attrIndices++;\n            out = (u8 *)((u32)out + vertexSize);\n"),
}
