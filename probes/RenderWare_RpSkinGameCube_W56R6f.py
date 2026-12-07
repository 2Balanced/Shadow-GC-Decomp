"""Wave 56 (R6): fn_8044F9E4 - SkinNumGeometryArrays written as statements in the caller (a macro on
the caller's locals): the count and n become declared locals, numbered below the unrolled loop's
remainder (colsim wants each expansion's remainder above its count)."""
import itertools
SCORE = ["fn_8044F9E4"]
MAC = """#define SKIN_NUM_GEOMETRY_ARRAYS(geometry, n, j, count, flags)                                  \
    flags = (geometry)->flags;                                                                 \
    n = 1;                                                                                     \
    if (flags & 0x10) {                                                                        \
        n++;                                                                                   \
    }                                                                                          \
    if (flags & 8) {                                                                           \
        n++;                                                                                   \
    }                                                                                          \
    if (flags & 0x84) {                                                                        \
        count = (geometry)->numTexCoordSets;                                                   \
        for (j = 0; j < count; j++) {                                                          \
            n++;                                                                               \
        }                                                                                      \
    }

"""
ANCH = "R2ResEntry *fn_8044F9E4(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {\n"
D0 = "    s32 j; /* SkinNumGeometryArrays' counter */\n"
C1 = """            slots = fn_8044F740(skin, *(u16 **)meshData[i],
                                ((SkinVtxArray *)vertexData)[SkinNumGeometryArrays(geometry, &j)].data,
"""
C1n = """            SKIN_NUM_GEOMETRY_ARRAYS(geometry, n, j, count, flags);
            slots = fn_8044F740(skin, *(u16 **)meshData[i],
                                ((SkinVtxArray *)vertexData)[n].data,
"""
C2 = "        n = SkinNumGeometryArrays(geometry, &j);\n"
C2n = "        SKIN_NUM_GEOMETRY_ARRAYS(geometry, n, j, count, flags);\n"
DL = {"j": "    s32 j;\n", "c": "    s32 count;\n", "f": "    u32 flags;\n"}
REPL = {}
for o in itertools.permutations("jcf"):
    REPL["top_" + "".join(o)] = [(ANCH, MAC + ANCH), (D0, "".join(DL[x] for x in o)), (C1, C1n), (C2, C2n)]
for o in itertools.permutations("cf"):
    REPL["end_" + "".join(o)] = [(ANCH, MAC + ANCH), (D0, DL["j"]), (C1, C1n), (C2, C2n),
                                 ("    u16 *slots;\n\n    instSize = 0;", "    u16 *slots;\n" + "".join(DL[x] for x in o) + "\n    instSize = 0;")]
