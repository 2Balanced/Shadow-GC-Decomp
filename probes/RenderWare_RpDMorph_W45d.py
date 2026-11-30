"""Wave 45 (w1), RpDMorph fn_80444088: the body in an inline copy helper and the allocation through
an inline wrapper (one more value, more interference neighbours for the destination)."""
import itertools, os
SCORE = ["fn_80444088", "fn_804443A0", "fn_80444284"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RenderWare_RpDMorph_W45b.py")).read().split("REPL = {}")[0])
ALLOC_OLD = "    data->m_values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);\n"
WRAP = "static inline void *DMorphAlloc(u32 size, u32 hint) {\n    return ((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(size, hint);\n}\n\n/* Gives an atomic's plugin data"
REPL = {}
for order in itertools.permutations(["count", "dstData", "srcData"]):
    d = "".join("    %s\n" % TY[v] for v in order)
    tag = "".join(v[0] for v in order)
    inl = "static inline R1Atomic *R1DMorphAtomicCopy(R1Atomic *dst, const R1Atomic *src) {\n%s" % d + BODY + "    return dst;\n}\n\n"
    for wk, wr in (("w", True), ("n", False)):
        r = [(OLDFN, inl + "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    R1DMorphAtomicCopy(dst, src);\n    return dst;\n}\n")]
        if wr:
            r += [("/* Gives an atomic's plugin data", WRAP), (ALLOC_OLD, "    data->m_values = (float *)DMorphAlloc(bytes, 0x30122);\n")]
        REPL["inl_%s_%s" % (tag, wk)] = r
        r2 = [(OLDFN, "void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n" + d + BODY + "    return dst;\n}\n")]
        if wr:
            r2 += [("/* Gives an atomic's plugin data", WRAP), (ALLOC_OLD, "    data->m_values = (float *)DMorphAlloc(bytes, 0x30122);\n")]
            REPL["fn_%s_%s" % (tag, wk)] = r2
