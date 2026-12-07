"""Wave 54 (R5): @N budget - RenumberIndices written in place / as a macro (retail's numbers fit a
helper whose definition costs nothing: ours @182 = retail @165 + 17, the definition's count)."""
SCORE = ["fn_80465CDC", "fn_80465ED4"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
DEF = src[src.index("static inline void RenumberIndices("):src.index("u16 **fn_80465CDC(")]
CALL = "        RenumberIndices(rows[i], indexLists[i], remaps[i].remap, numIndices, &offset);\n"
assert CALL in src
INPLACE = """        {
            u16 *dst = rows[i];
            const u16 *src = indexLists[i];
            const s32 *remap = remaps[i].remap;
            u32 j;
            for (j = 0; j < numIndices; j++) {
                u32 below = 0;
                u16 k;
                offset = src[j];
                if (remap[(u16)offset] != -1) {
                    offset = (u16)remap[(u16)offset];
                }
                for (k = 0; k < (u16)offset; k++) {
                    if (remap[k] != -1) {
                        below++;
                    }
                }
                dst[j] = offset - below;
            }
        }
"""
INPLACE2 = """        {
            u32 j;
            for (j = 0; j < numIndices; j++) {
                u32 below = 0;
                u16 k;
                offset = indexLists[i][j];
                if (remaps[i].remap[(u16)offset] != -1) {
                    offset = (u16)remaps[i].remap[(u16)offset];
                }
                for (k = 0; k < (u16)offset; k++) {
                    if (remaps[i].remap[k] != -1) {
                        below++;
                    }
                }
                rows[i][j] = offset - below;
            }
        }
"""
MACRO = """#define RENUMBER_INDICES(dst, src, remap, numIndices, index)        \
    do {                                                             \
        u32 j;                                                       \
        for (j = 0; j < (numIndices); j++) {                         \
            u32 below = 0;                                           \
            u16 k;                                                   \
            *(index) = (src)[j];                                     \
            if ((remap)[(u16)*(index)] != -1) {                      \
                *(index) = (u16)(remap)[(u16)*(index)];              \
            }                                                        \
            for (k = 0; k < (u16)*(index); k++) {                    \
                if ((remap)[k] != -1) {                              \
                    below++;                                         \
                }                                                    \
            }                                                        \
            (dst)[j] = *(index) - below;                             \
        }                                                            \
    } while (0)

"""
REPL = {
 "inplace": [(DEF, ""), (CALL, INPLACE)],
 "inplace2": [(DEF, ""), (CALL, INPLACE2)],
 "macro": [(DEF, MACRO), (CALL, "        RENUMBER_INDICES(rows[i], indexLists[i], remaps[i].remap, numIndices, &offset);\n")],
}
import itertools
L = {"dst": "u16 *dst = rows[i];", "src": "const u16 *src = indexLists[i];", "remap": "const s32 *remap = remaps[i].remap;"}
D = {"dst": "u16 *dst;", "src": "const u16 *src;", "remap": "const s32 *remap;"}
A = {"dst": "dst = rows[i];", "src": "src = indexLists[i];", "remap": "remap = remaps[i].remap;"}
HEAD = """            u16 *dst = rows[i];
            const u16 *src = indexLists[i];
            const s32 *remap = remaps[i].remap;
            u32 j;
"""
assert HEAD in INPLACE
for perm in itertools.permutations(["dst", "src", "remap"]):
    for jpos in (0, 3):
        decl = ["            %s\n" % L[n] for n in perm]
        decl.insert(jpos, "            u32 j;\n")
        REPL["ip_%s_j%d" % ("_".join(perm), jpos)] = [(DEF, ""), (CALL, INPLACE.replace(HEAD, "".join(decl)))]
    for aperm in itertools.permutations(["dst", "src", "remap"]):
        decl = "".join("            %s\n" % D[n] for n in perm) + "            u32 j;\n" + "".join("            %s\n" % A[n] for n in aperm)
        REPL["ia_%s__%s" % ("_".join(perm), "_".join(aperm))] = [(DEF, ""), (CALL, INPLACE.replace(HEAD, decl))]
