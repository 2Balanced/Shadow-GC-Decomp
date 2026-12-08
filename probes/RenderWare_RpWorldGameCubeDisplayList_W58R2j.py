"""Wave 58 (R2): fn_8046DA24 on W58R2i 'blk' (21 rows: the expansions' argument temporaries, retail
computes the destination's product before the source's difference).  The strip copy's parameter order."""
import itertools
SCORE = ["fn_8046DA24"]
src = open("build/t/blk.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
P = {"d": "void *dst", "s": "u16 *src", "n": "u32 n", "v": "u32 vertexSize", "t": "u32 indexType"}
HEAD = "static inline void rwCopyStrip(void *dst, u16 *src, u32 n, u32 vertexSize, u32 indexType) {"
CALL = "rwCopyStrip(out + numStrips * 3 + numVertices * vertexSize, &attrIndices[i - run], run + 2, vertexSize, indexType)"
assert HEAD in src and CALL in src
A = {"d": "out + numStrips * 3 + numVertices * vertexSize", "s": "&attrIndices[i - run]", "n": "run + 2", "v": "vertexSize", "t": "indexType"}
REPL = {"base": [(orig, src)]}
for p in itertools.permutations("dsnvt"):
    h = "static inline void rwCopyStrip(%s) {" % ", ".join(P[c] for c in p)
    c = "rwCopyStrip(%s)" % ", ".join(A[x] for x in p)
    REPL["".join(p)] = [(orig, src.replace(HEAD, h).replace(CALL, c))]
