"""Wave 53 (R5): fn_8046DA24 - the strip copy as an inline function instead of a macro body."""
SCORE = ["fn_8046DA24"]
BS = chr(92)
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("#define COPY_STRIP()")
b = src.index("    } while (0)\n", a) + len("    } while (0)\n")
OLD = src[a:b]
INL = {
 "both": """static inline void rwCopyStrip(u8 *dst, u16 *src, u32 n, u32 vertexSize, u32 indexType) {
    u32 k;
    if (indexType == 2) {
        for (k = 0; k < n; k++) {
            *dst = *src;
            src++;
            dst += vertexSize;
        }
    } else if (indexType == 3) {
        for (k = 0; k < n; k++) {
            *(u16 *)dst = *src;
            src++;
            dst += vertexSize;
        }
    }
}

#define COPY_STRIP() rwCopyStrip(&out[numStrips * 3 + numVertices * vertexSize], &attrIndices[i - run], run + 2, vertexSize, indexType)
""",
 "two": """static inline void rwCopy8(u8 *dst, u16 *src, u32 n, u32 vertexSize) {
    u32 k;
    for (k = 0; k < n; k++) {
        *dst = *src;
        src++;
        dst += vertexSize;
    }
}

static inline void rwCopy16(u8 *dst, u16 *src, u32 n, u32 vertexSize) {
    u32 k;
    for (k = 0; k < n; k++) {
        *(u16 *)dst = *src;
        src++;
        dst += vertexSize;
    }
}

#define COPY_STRIP() """ + BS + """
    do { """ + BS + """
        u8 *dst = &out[numStrips * 3 + numVertices * vertexSize]; """ + BS + """
        u16 *src = &attrIndices[i - run]; """ + BS + """
        if (indexType == 2) { """ + BS + """
            rwCopy8(dst, src, run + 2, vertexSize); """ + BS + """
        } else if (indexType == 3) { """ + BS + """
            rwCopy16(dst, src, run + 2, vertexSize); """ + BS + """
        } """ + BS + """
    } while (0)
""",
}
REPL = {k: [(OLD, v)] for k, v in INL.items()}
