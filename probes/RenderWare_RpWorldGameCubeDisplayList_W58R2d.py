"""Wave 58 (R2): fn_8046DA24 - forms of the strip copy that give retail's unrolled copies (one register
per copy: the copy's pointer a local stepped through a cast) and their @N cost."""
SCORE = ["fn_8046DA24"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("static inline void rwCopyStrip(")
b = src.index("/* Writes one attribute's indices into the vertices")
INLDEF = src[a:b]
TAIL = src[src.index("    } else if (indexType == 2) {\n        for (i = 0; i < numIndices; i++) {"):src.index("\n}\n", src.index("void fn_8046DA24(u16 *stripIndices, u16 *attrIndices, u32 numIndices, s32 split, u32 vertexSize,\n                 u32 indexType, s32 swap, u8 *out) {"))+1]
def inl(loop):
    return """static inline void rwCopyStrip(void *dst, u16 *src, u32 n, u32 vertexSize, u32 indexType) {
    u32 k;
    if (indexType == 2) {
%s
    } else if (indexType == 3) {
%s
    }
}

#define COPY_STRIP() rwCopyStrip(&out[numStrips * 3 + numVertices * vertexSize], &attrIndices[i - run], run + 2, vertexSize, indexType)
#define EMIT_COPY()             \
    do {                        \
        COPY_STRIP();           \
        numVertices += run + 2; \
        numStrips++;            \
        run = 0;                \
    } while (0)

""" % (loop("*(u8 *)dst = *src;"), loop("*(u16 *)dst = *src;"))
FOR = lambda st: "        for (k = 0; k < n; k++) {\n            %s\n            src++;\n            dst = (u8 *)dst + vertexSize;\n        }" % st
WHILE = lambda st: "        k = 0;\n        while (k < n) {\n            %s\n            src++;\n            dst = (u8 *)dst + vertexSize;\n            k++;\n        }" % st
NEWTAIL = "    } else {\n        rwCopyStrip(out, attrIndices, numIndices, vertexSize, indexType);\n    }\n"
REPL = {
 "inl_for": [(INLDEF, inl(FOR)), (TAIL, NEWTAIL)],
 "inl_while": [(INLDEF, inl(WHILE)), (TAIL, NEWTAIL)],
}
