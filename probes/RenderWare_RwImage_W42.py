# Wave 42: RwImage fn_804893B8 (RwImageCopy): declaration orders of the row copy's locals, and the
# stride read through a local or not.
import itertools
SYMBOLS = {"fn_804893B8": "RwImage *fn_804893B8(RwImage *destImage, const RwImage *sourceImage) {"}
DECL = {"d": "u8 *dst", "s": "const u8 *src", "y": "s32 y", "t": "s32 srcStride", "r": "s32 rowBytes",
        "u": "s32 dstStride"}
B = {}
for perm in itertools.permutations("dsytr"):
    decls = "".join("        %s;\n" % DECL[k] for k in perm)
    B["p_" + "".join(perm)] = """    if (destImage->depth == sourceImage->depth) {
""" + decls + """
        if (destImage->palette && sourceImage->palette && sourceImage->depth <= 8) {
            memcpy(destImage->palette, sourceImage->palette,
                   (1 << sourceImage->depth) * sizeof(RwRGBA));
        }
        rowBytes = ((destImage->depth + 7) >> 3) * destImage->width;
        src = sourceImage->cpPixels;
        dst = destImage->cpPixels;
        srcStride = sourceImage->stride;
        for (y = 0; y < destImage->height; y++) {
            memcpy(dst, src, rowBytes);
            src += srcStride;
            dst += destImage->stride;
        }
    } else if (!fn_8048915C(destImage, sourceImage)) {
        destImage = NULL;
    }
    destImage->flags &= ~2;
    destImage->flags |= sourceImage->flags & 2;
    return destImage;
"""
BODIES = {"fn_804893B8": B}
TAIL = """
        if (destImage->palette && sourceImage->palette && sourceImage->depth <= 8) {
            memcpy(destImage->palette, sourceImage->palette,
                   (1 << sourceImage->depth) * sizeof(RwRGBA));
        }
ROWBYTES        src = sourceImage->cpPixels;
        dst = destImage->cpPixels;
        srcStride = sourceImage->stride;
        for (y = 0; y < destImage->height; y++) {
            memcpy(dst, src, ROWUSE);
            src += srcStride;
            dst += destImage->stride;
        }
    } else if (!fn_8048915C(destImage, sourceImage)) {
        destImage = NULL;
    }
    destImage->flags &= ~2;
    destImage->flags |= sourceImage->flags & 2;
    return destImage;
"""
HELP = "static s32 ImageRowBytes(const RwImage *image) {\n    return ((image->depth + 7) >> 3) * image->width;\n}\n\n"
XTRA = {}
for perm in itertools.permutations("dsyt"):
    decls = "".join("        %s;\n" % DECL[k] for k in perm)
    B["h_" + "".join(perm)] = "    if (destImage->depth == sourceImage->depth) {\n" + decls + "        s32 rowBytes;\n" + TAIL.replace(
        "ROWBYTES", "        rowBytes = ImageRowBytes(destImage);\n").replace("ROWUSE", "rowBytes")
    B["b_" + "".join(perm)] = "    if (destImage->depth == sourceImage->depth) {\n" + decls + TAIL.replace(
        "ROWBYTES", "").replace("        for (y = 0;", "        {\n        s32 rowBytes = ((destImage->depth + 7) >> 3) * destImage->width;\n        for (y = 0;").replace(
        "            dst += destImage->stride;\n        }\n", "            dst += destImage->stride;\n        }\n        }\n").replace("ROWUSE", "rowBytes")
XTRA["fn_804893B8"] = HELP
for tr in ("s32", "u32", "unsigned long", "const s32"):
    for ts in ("s32", "u32", "const s32"):
        decls = "        u8 *dst;\n        const u8 *src;\n        s32 y;\n        %s srcStride;\n        %s rowBytes;\n" % (ts, tr)
        if tr.startswith("const") or ts.startswith("const"):
            continue
        B["t_%s_%s" % (tr.replace(" ", ""), ts)] = B["p_dsytr"].replace("        u8 *dst;\n        const u8 *src;\n        s32 y;\n        s32 srcStride;\n        s32 rowBytes;\n", decls)
