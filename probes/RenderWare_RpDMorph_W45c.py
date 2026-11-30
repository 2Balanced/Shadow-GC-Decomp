"""Wave 45 (w1), RpDMorph fn_80444088: the source pointer reassigned to its data (retail adds the
offset into the source's own register), with the body in place or in an inline function."""
import itertools, os
SCORE = ["fn_80444088"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RenderWare_RpDMorph_W45b.py")).read().split("REPL = {}")[0])
BODY2 = """    if (src->m_geometry != NULL) {
        count = fn_80443A54(src->m_geometry);
        if (count != 0) {
            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);
            dstData = (R1DMorphAtomicData *)((u8 *)DST + lbl_805F1430);
            if (R1DMorphAtomicCreateValues(DST, dstData) != NULL) {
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
TY["atomic"] = "R1Atomic *atomic = dst;"
REPL = {}
for n in (3, 4):
    names = ["count", "dstData", "srcData"] + (["atomic"] if n == 4 else [])
    for order in itertools.permutations(names):
        d = "".join("    %s\n" % TY[v] for v in order)
        tag = "".join(v[0] if v != "atomic" else "a" for v in order)
        body = BODY2.replace("DST", "atomic" if n == 4 else "dst")
        ret = "atomic" if n == 4 else "dst"
        inl = "static inline R1Atomic *R1DMorphAtomicCopy(R1Atomic *dst, const R1Atomic *src) {\n%s" % d + body + "    return %s;\n}\n\n" % ret
        REPL["inl_" + tag] = [(OLDFN, inl + "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    R1DMorphAtomicCopy(dst, src);\n    return dst;\n}\n")]
        if n == 4:
            REPL["fn_" + tag] = [(OLDFN, "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n" + d + body + "    return atomic;\n}\n")]
