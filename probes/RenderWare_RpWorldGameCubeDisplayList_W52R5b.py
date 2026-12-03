"""Wave 52 (R5): fn_8046DA24 - the strip copy loop's spelling (retail renames the unrolled pointers)."""
SCORE = ["fn_8046DA24"]
BS = chr(92)
W = 71
def L(t):
    return t.ljust(W) + BS + "\n"
B8 = L("            for (k = 0; k < run + 2; k++) {") + L("                *dst = *src;") + L("                src++;") + L("                dst += vertexSize;") + L("            }")
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
assert B8 in src, "B8"
V = {
 "plus": B8.replace(L("                dst += vertexSize;"), L("                dst = dst + vertexSize;")),
 "srcpp": B8.replace(L("                *dst = *src;") + L("                src++;"), L("                *dst = *src++;")),
 "srcafter": B8.replace(L("                src++;") + L("                dst += vertexSize;"), L("                dst += vertexSize;") + L("                src++;")),
 "idx": B8.replace(L("                *dst = *src;") + L("                src++;") + L("                dst += vertexSize;"), L("                dst[k * vertexSize] = src[k];")),
 "srck": B8.replace(L("                *dst = *src;") + L("                src++;"), L("                *dst = src[k];")),
}
REPL = {k: [(B8, v)] for k, v in V.items()}
