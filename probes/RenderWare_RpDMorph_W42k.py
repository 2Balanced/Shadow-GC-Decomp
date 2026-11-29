"""Wave 42, RenderWare/RpDMorph.c: fn_80444088 (atomic copy), the destination as a typed local."""
import os
SCORE = ["fn_80444088"]
NL = chr(10)
F = 'void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    u32 count;\n    R1DMorphAtomicData *dstData;\n    const R1DMorphAtomicData *srcData;\n    if (src->m_geometry != NULL) {\n        count = fn_80443A54(src->m_geometry);\n        if (count != 0) {\n            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n            dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n            if (R1DMorphAtomicCreateValues(dst, dstData) != NULL) {\n                if (srcData->m_values != NULL) {\n                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));\n                } else {\n                    memset(dstData->m_values, 0, count * sizeof(float));\n                }\n            }\n            dstData->m_animation = NULL;\n            dstData->m_renderCallBack = srcData->m_renderCallBack;\n        }\n    }\n    return dst;\n}\n'  # the source snapshot this table was written against
SIG = "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {" + NL
REPL = {
    "base": [],
    "a": [(F, F.replace(SIG, "void *fn_80444088(void *dstObject, const R1Atomic *src) {" + NL + "    R1Atomic *dst = (R1Atomic *)dstObject;" + NL))],
    "b": [(F, F.replace(SIG, "void *fn_80444088(void *dstObject, const void *srcObject) {" + NL + "    R1Atomic *dst = (R1Atomic *)dstObject;" + NL + "    const R1Atomic *src = (const R1Atomic *)srcObject;" + NL))],
    "c": [(F, F.replace(SIG, "void *fn_80444088(void *dstObject, const R1Atomic *src) {" + NL + "    R1Atomic *dst;" + NL).replace("    if (src->m_geometry != NULL) {", "    dst = (R1Atomic *)dstObject;" + NL + "    if (src->m_geometry != NULL) {"))],
}
