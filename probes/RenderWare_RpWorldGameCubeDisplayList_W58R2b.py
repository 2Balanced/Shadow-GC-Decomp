"""Wave 58 (R2): fn_8046DA24 - the no-split path as a call of the strip copy inline too, the copy's
pointer stepped through a cast (a void pointer).  Small cases (build/t/i.c): only the inline with the
cast gives retail's unrolled body (the first copy's step a new value, hoisted above the store)."""
SCORE = ["fn_8046DA24"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
INL8 = "            *dst = *src;\n            src++;\n            dst += vertexSize;\n"
INL16 = "            *(u16 *)dst = *src;\n            src++;\n            dst += vertexSize;\n"
TAIL = """    } else if (indexType == 2) {
        for (i = 0; i < numIndices; i++) {
            *out = *attrIndices;
            attrIndices++;
            out += vertexSize;
        }
    } else if (indexType == 3) {
        for (i = 0; i < numIndices; i++) {
            *(u16 *)out = *attrIndices;
            attrIndices++;
            out += vertexSize;
        }
    }
"""
for s in (INL8, INL16, TAIL):
    assert s in src, s
NEWTAIL = "    } else {\n        rwCopyStrip(out, attrIndices, numIndices, vertexSize, indexType);\n    }\n"
def V(i8, i16, extra=()):
    return [(INL8, i8), (INL16, i16), (TAIL, NEWTAIL)] + list(extra)
VOIDP = [("static inline void rwCopyStrip(u8 *dst,", "static inline void rwCopyStrip(void *dst,")]
VOIDP_OUT = VOIDP + [("u32 indexType, s32 swap, u8 *out) {", "u32 indexType, s32 swap, void *out) {"),
         ("u32 indexType, s32 swap, u8 *out);", "u32 indexType, s32 swap, void *out);"),
         ("rwCopyStrip(&out[numStrips * 3 + numVertices * vertexSize]", "rwCopyStrip((u8 *)out + numStrips * 3 + numVertices * vertexSize")]
C8 = "            *(u8 *)dst = *src;\n            src++;\n            dst = (u8 *)dst + vertexSize;\n"
C16 = "            *(u16 *)dst = *src;\n            src++;\n            dst = (u8 *)dst + vertexSize;\n"
REPL = {
 "base": [],
 "inl_only": V(INL8, INL16),
 "voidp": V(C8, C16, VOIDP),
 "voidp_out": V(C8, C16, VOIDP_OUT),
 "u8cast": V("            *dst = *src;\n            src++;\n            dst = (u8 *)(dst + vertexSize);\n",
             "            *(u16 *)dst = *src;\n            src++;\n            dst = (u8 *)(dst + vertexSize);\n"),
}
