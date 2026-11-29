"""Wave 42, RenderWare/RpDMorph.c: fn_80444088 (atomic copy), const source and local order."""
import os, itertools
SCORE = ["fn_80444088"]
NL = chr(10)
F = 'void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    u32 count;\n    R1DMorphAtomicData *dstData;\n    const R1DMorphAtomicData *srcData;\n    if (src->m_geometry != NULL) {\n        count = fn_80443A54(src->m_geometry);\n        if (count != 0) {\n            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n            dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n            if (R1DMorphAtomicCreateValues(dst, dstData) != NULL) {\n                if (srcData->m_values != NULL) {\n                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));\n                } else {\n                    memset(dstData->m_values, 0, count * sizeof(float));\n                }\n            }\n            dstData->m_animation = NULL;\n            dstData->m_renderCallBack = srcData->m_renderCallBack;\n        }\n    }\n    return dst;\n}\n'  # the source snapshot this table was written against
SIG = "void *fn_80444088(R1Atomic *dst, R1Atomic *src) {"
D = "    u32 count;" + NL + "    R1DMorphAtomicData *dstData;" + NL + "    const R1DMorphAtomicData *srcData;" + NL
M = {"c": "    u32 count;" + NL, "d": "    R1DMorphAtomicData *dstData;" + NL, "s": "    const R1DMorphAtomicData *srcData;" + NL}
REPL = {"base": []}
for cs in ("ns", "cs"):
    sig = SIG if cs == "ns" else "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {"
    for p in itertools.permutations("cds"):
        REPL[cs + "_" + "".join(p)] = [(F, F.replace(SIG, sig).replace(D, "".join(M[c] for c in p)))]
