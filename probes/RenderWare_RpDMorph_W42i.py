"""Wave 42, RenderWare/RpDMorph.c: fn_80444088 (atomic copy), the parameters' types."""
import os
SCORE = ["fn_80444088"]
NL = chr(10)
F = 'void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    u32 count;\n    R1DMorphAtomicData *dstData;\n    const R1DMorphAtomicData *srcData;\n    if (src->m_geometry != NULL) {\n        count = fn_80443A54(src->m_geometry);\n        if (count != 0) {\n            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n            dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n            if (R1DMorphAtomicCreateValues(dst, dstData) != NULL) {\n                if (srcData->m_values != NULL) {\n                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));\n                } else {\n                    memset(dstData->m_values, 0, count * sizeof(float));\n                }\n            }\n            dstData->m_animation = NULL;\n            dstData->m_renderCallBack = srcData->m_renderCallBack;\n        }\n    }\n    return dst;\n}\n'  # the source snapshot this table was written against
A = F
B = F.replace("const void *srcObject", "void *srcObject").replace("((const R1Atomic *)srcObject)", "((R1Atomic *)srcObject)")
C = (F.replace("void *fn_80444088(void *dstObject, const void *srcObject) {" + NL + "    R1Atomic *dst = (R1Atomic *)dstObject;" + NL,
               "void *fn_80444088(R1Atomic *dst, R1Atomic *src) {" + NL)
      .replace("((const R1Atomic *)srcObject)", "src").replace("(const u8 *)srcObject", "(const u8 *)src"))
D = (F.replace("void *fn_80444088(void *dstObject, const void *srcObject) {" + NL + "    R1Atomic *dst = (R1Atomic *)dstObject;" + NL,
               "void *fn_80444088(void *dstObject, void *srcObject) {" + NL + "    R1Atomic *dst = (R1Atomic *)dstObject;" + NL + "    R1Atomic *src = (R1Atomic *)srcObject;" + NL)
      .replace("((const R1Atomic *)srcObject)", "src").replace("(const u8 *)srcObject", "(const u8 *)src"))
E = (F.replace("void *fn_80444088(void *dstObject, const void *srcObject) {" + NL + "    R1Atomic *dst = (R1Atomic *)dstObject;" + NL + "    u32 count;" + NL,
               "void *fn_80444088(void *dstObject, void *srcObject) {" + NL + "    R1Atomic *dst = (R1Atomic *)dstObject;" + NL + "    u32 count;" + NL)
      .replace("((const R1Atomic *)srcObject)", "((R1Atomic *)srcObject)"))
REPL = {"base": [], "B": [(F, B)], "C": [(F, C)], "D": [(F, D)], "E": [(F, E)]}
