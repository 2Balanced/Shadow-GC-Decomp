"""Wave 54 (R5): fn_8046E594 - INDEXED_ATTR as an inline function (retail's @N names run 12 ahead
of ours at fn_8046E594's jump table, @566 against @554: twelve more compiler temporaries, about one
per expansion of a helper the macro would be)."""
SCORE = ["fn_8046E594"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("#define INDEXED_ATTR(type)")
b = src.index("    } while (0)\n", a) + len("    } while (0)\n")
MAC = src[a:b]
N = src.count("INDEXED_ATTR(type);")
REPL = {}
P = """static inline void rwIndexedAttr(u16 **indices, u32 attr, u32 numIndices, s32 split, u32 vertexSize,
                                 u32 type, s32 swap, u8 *dst, u32 *vtxOffset) {
    fn_8046DA24(indices[GX_VA_POS], indices[attr], numIndices, split, vertexSize, type, swap, dst);
    if (type == GX_INDEX8) {
        *vtxOffset += 1;
    } else if (type == GX_INDEX16) {
        *vtxOffset += 2;
    }
}
"""
REPL["ptr"] = [(MAC, P)] + [("INDEXED_ATTR(type);", "rwIndexedAttr(indices, attr, numIndices, split, vertexSize, type, swap, dst, &vtxOffset);")] * N
R = """static inline u32 rwIndexedAttr(u16 **indices, u32 attr, u32 numIndices, s32 split, u32 vertexSize,
                                u32 type, s32 swap, u8 *dst) {
    fn_8046DA24(indices[GX_VA_POS], indices[attr], numIndices, split, vertexSize, type, swap, dst);
    if (type == GX_INDEX8) {
        return 1;
    } else if (type == GX_INDEX16) {
        return 2;
    }
    return 0;
}
"""
REPL["ret"] = [(MAC, R)] + [("INDEXED_ATTR(type);", "vtxOffset += rwIndexedAttr(indices, attr, numIndices, split, vertexSize, type, swap, dst);")] * N
P2 = P.replace("u16 **indices, u32 attr, ", "u16 *pos, u16 *attrIndices, ").replace("indices[GX_VA_POS], indices[attr]", "pos, attrIndices")
REPL["ptr2"] = [(MAC, P2)] + [("INDEXED_ATTR(type);", "rwIndexedAttr(indices[GX_VA_POS], indices[attr], numIndices, split, vertexSize, type, swap, dst, &vtxOffset);")] * N
REPL["base"] = [("void fn_8046E594(", "void fn_8046E594(")]
