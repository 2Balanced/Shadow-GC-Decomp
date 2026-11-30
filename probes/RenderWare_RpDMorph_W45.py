"""Wave 45 (w1), RpDMorph fn_80444088 (the atomic copy callback): void * parameters (RenderWare's
copy callback signature), typed locals, the source's data computed in place."""
SCORE = ["fn_80444088"]
HEAD = "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    u32 count;\n    R1DMorphAtomicData *dstData;\n    const R1DMorphAtomicData *srcData;\n    if (src->m_geometry != NULL) {\n        count = fn_80443A54(src->m_geometry);\n"
RET = "            dstData->m_renderCallBack = srcData->m_renderCallBack;\n        }\n    }\n    return dst;\n}"
def head(sig, decls, geomexpr):
    return sig + " {\n" + decls + "    u32 count;\n    R1DMorphAtomicData *dstData;\n    const R1DMorphAtomicData *srcData;\n    if (%s != NULL) {\n        count = fn_80443A54(%s);\n" % (geomexpr, geomexpr)
REPL = {}
SIGS = {
 "v2": "void *fn_80444088(void *dstAtomic, const void *srcAtomic)",
 "v4": "void *fn_80444088(void *dstAtomic, const void *srcAtomic, s32 offset, s32 size)",
}
for sk, sig in SIGS.items():
    for dk, decls in {"ds": "    R1Atomic *dst = (R1Atomic *)dstAtomic;\n    const R1Atomic *src = (const R1Atomic *)srcAtomic;\n",
                      "sd": "    const R1Atomic *src = (const R1Atomic *)srcAtomic;\n    R1Atomic *dst = (R1Atomic *)dstAtomic;\n",
                      "s": "    const R1Atomic *src = (const R1Atomic *)srcAtomic;\n"}.items():
        for rk, ret in {"rv": "return dstAtomic;", "rt": "return dst;"}.items():
            h = head(sig, decls, "src->m_geometry")
            body_repl = [(HEAD, h), (RET, RET.replace("return dst;", ret))]
            if dk == "s":
                body_repl.append(("            dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n            if (R1DMorphAtomicCreateValues(dst, dstData)",
                                  "            dstData = (R1DMorphAtomicData *)((u8 *)dstAtomic + lbl_805F1430);\n            if (R1DMorphAtomicCreateValues((R1Atomic *)dstAtomic, dstData)"))
                body_repl[1] = (RET, RET.replace("return dst;", "return dstAtomic;"))
                if rk == "rt":
                    continue
            REPL[sk + "_" + dk + "_" + rk] = body_repl
