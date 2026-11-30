# Wave 43: RwImageCopy (fn_804893B8): the row copy's declaration orders and shapes.
import itertools
SCORE = ["fn_804893B8"]
OLD = """        u8 *dst;
        const u8 *src;
        s32 y;
        s32 srcStride;
        s32 rowBytes;
"""
D = {"d": "        u8 *dst;\n", "s": "        const u8 *src;\n", "y": "        s32 y;\n",
     "t": "        s32 srcStride;\n", "r": "        s32 rowBytes;\n"}
REPL = {}
for perm in itertools.permutations("dsytr"):
    REPL["o_" + "".join(perm)] = [(OLD, "".join(D[k] for k in perm))]
# the destination stride in a local too
OLD2 = """        srcStride = sourceImage->stride;
        for (y = 0; y < destImage->height; y++) {
            memcpy(dst, src, rowBytes);
            src += srcStride;
            dst += destImage->stride;
        }"""
NEW2 = """        srcStride = sourceImage->stride;
        for (y = 0; y < destImage->height; y++) {
            memcpy(dst, src, rowBytes);
            dst += destImage->stride;
            src += srcStride;
        }"""
for perm in itertools.permutations("dsytr"):
    REPL["i_" + "".join(perm)] = [(OLD, "".join(D[k] for k in perm)), (OLD2, NEW2)]
# the row size written in the copy (a hoisted temporary), not in a local
OLD3 = """        rowBytes = ((destImage->depth + 7) >> 3) * destImage->width;
"""
D3 = dict(D)
del D3["r"]
for perm in itertools.permutations("dsyt"):
    for k2, (o2, n2) in {"a": (OLD2, OLD2), "b": (OLD2, NEW2)}.items():
        REPL["h%s_%s" % (k2, "".join(perm))] = [(OLD, "".join(D3[k] for k in perm)), (OLD3, ""), (o2, n2.replace("memcpy(dst, src, rowBytes);", "memcpy(dst, src, ((destImage->depth + 7) >> 3) * destImage->width);"))]
# the source stride read in the loop (hoisted through the const source)
OLD4 = """        srcStride = sourceImage->stride;
"""
D4 = dict(D)
del D4["t"]
for perm in itertools.permutations("dsyr"):
    for k2, n2 in {"a": OLD2, "b": NEW2}.items():
        REPL["s%s_%s" % (k2, "".join(perm))] = [(OLD, "".join(D4[k] for k in perm)), (OLD2, n2.replace("src += srcStride;", "src += sourceImage->stride;")), (OLD4, "")]
# both the row size and the source stride as temporaries
D5 = {"d": "        u8 *dst;\n", "s": "        const u8 *src;\n", "y": "        s32 y;\n"}
for perm in itertools.permutations("dsy"):
    for k2, n2 in {"a": OLD2, "b": NEW2}.items():
        REPL["t%s_%s" % (k2, "".join(perm))] = [(OLD, "".join(D5[k] for k in perm)), (OLD3, ""), (OLD2, n2.replace("src += srcStride;", "src += sourceImage->stride;").replace("memcpy(dst, src, rowBytes);", "memcpy(dst, src, ((destImage->depth + 7) >> 3) * destImage->width);")), (OLD4, "")]
# the stride local declared, the row size a temporary
# assignment orders of the row size, the source and the destination, with the source stride hoisted
ASG_OLD = """        rowBytes = ((destImage->depth + 7) >> 3) * destImage->width;
        src = sourceImage->cpPixels;
        dst = destImage->cpPixels;
"""
A = {"r": "        rowBytes = ((destImage->depth + 7) >> 3) * destImage->width;\n",
     "s": "        src = sourceImage->cpPixels;\n", "d": "        dst = destImage->cpPixels;\n"}
for aperm in itertools.permutations("rsd"):
    for perm in itertools.permutations("dsyr"):
        REPL["u_%s_%s" % ("".join(aperm), "".join(perm))] = [(OLD, "".join(D4[k] for k in perm)), (ASG_OLD, "".join(A[k] for k in aperm)), (OLD2, OLD2.replace("src += srcStride;", "src += sourceImage->stride;")), (OLD4, "")]
# some locals at function scope
FHEAD = "RwImage *fn_804893B8(RwImage *destImage, const RwImage *sourceImage) {\n    if (destImage->depth == sourceImage->depth) {\n"
for mask in range(1, 32):
    names = [k for i, k in enumerate("dsytr") if mask & (1 << i)]
    for pos in ("in", "out"):
        inner = "".join(D[k] for k in "dsytr" if k not in names)
        outer = "".join(D[k].replace("        ", "    ") for k in names)
        new_head = "RwImage *fn_804893B8(RwImage *destImage, const RwImage *sourceImage) {\n" + outer + "\n    if (destImage->depth == sourceImage->depth) {\n"
        REPL["fs%s_%s" % (pos, "".join(names))] = [(FHEAD, new_head), (OLD, inner)] + ([(OLD2, OLD2.replace("src += srcStride;", "src += sourceImage->stride;")), (OLD4, "")] if pos == "in" and "t" not in names else [])
