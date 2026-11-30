"""Wave 45 (w1), RpDMorph fn_80444088: the body as an inline function behind the callback, every
order of its locals, with and without a local copy of the destination."""
import itertools
SCORE = ["fn_80444088"]
i0 = None
OLD_START = "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n"
OLD_END = "    return dst;\n}\n\nu32 fn_804441A0"
BODY = """    if (src->m_geometry != NULL) {
        count = fn_80443A54(src->m_geometry);
        if (count != 0) {
            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);
            dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);
            if (R1DMorphAtomicCreateValues(dst, dstData) != NULL) {
                if (srcData->m_values != NULL) {
                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));
                } else {
                    memset(dstData->m_values, 0, count * sizeof(float));
                }
            }
            dstData->m_animation = NULL;
            dstData->m_renderCallBack = srcData->m_renderCallBack;
        }
    }
"""
TY = {"count": "u32 count;", "dstData": "R1DMorphAtomicData *dstData;", "srcData": "const R1DMorphAtomicData *srcData;"}
def src_text():
    import os
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "RenderWare", "RpDMorph.c")
    s = open(p, "rb").read().decode().replace("\r\n", "\n")
    a = s.index(OLD_START); b = s.index(OLD_END)
    return s[a:b + len("    return dst;\n}\n")]
OLDFN = src_text()
REPL = {}
for order in itertools.permutations(["count", "dstData", "srcData"]):
    d = "".join("    %s\n" % TY[v] for v in order)
    tag = "".join(v[0] for v in order)
    for pk, (p1, p2) in {"ds": ("R1Atomic *dst", "const R1Atomic *src"), "sd": None and ("", "")}.items() if False else {"ds": ("R1Atomic *dst", "const R1Atomic *src")}.items():
        inl = "static inline R1Atomic *R1DMorphAtomicCopy(%s, %s) {\n%s" % (p1, p2, d) + BODY + "    return dst;\n}\n\n"
        REPL["inl_" + tag] = [(OLDFN, inl + "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    R1DMorphAtomicCopy(dst, src);\n    return dst;\n}\n")]
        REPL["inlr_" + tag] = [(OLDFN, inl + "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    return R1DMorphAtomicCopy(dst, src);\n}\n")]
        REPL["fn_" + tag] = [(OLDFN, "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n" + d + BODY + "    return dst;\n}\n")]
