"""Wave 47 (r3): fn_80444088: the destination atomic (degree 28, pushed in the first pass) needs one
neighbour more to be coloured first (retail r31): coalesced copies from inline helpers."""
SCORE = ["fn_80444088"]
ANCH = "/* Atomic copy callback: the weights"
H = """static inline u32 R1DMorphGeometryNumTargets(const R1Atomic *atomic) { u32 n = fn_80443A54(atomic->m_geometry); return n; }
static inline const R1DMorphAtomicData *R1DMorphAtomicGetDataConst(const R1Atomic *atomic) { return (const R1DMorphAtomicData *)((const u8 *)atomic + lbl_805F1430); }
static inline R1DMorphAtomicData *R1DMorphAtomicGetData(R1Atomic *atomic) { return (R1DMorphAtomicData *)((u8 *)atomic + lbl_805F1430); }
static inline void *R1DMorphCopyWeights(float *d, const float *s, u32 count) {
    if (s != NULL) {
        memcpy(d, s, count * sizeof(float));
    } else {
        memset(d, 0, count * sizeof(float));
    }
    return d;
}

"""
M = {
 "cnt": ("        count = fn_80443A54(src->m_geometry);\n", "        count = R1DMorphGeometryNumTargets(src);\n"),
 "sd": ("            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n", "            srcData = R1DMorphAtomicGetDataConst(src);\n"),
 "dd": ("            dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n", "            dstData = R1DMorphAtomicGetData(dst);\n"),
 "cp": ("""                if (srcData->m_values != NULL) {
                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));
                } else {
                    memset(dstData->m_values, 0, count * sizeof(float));
                }
""", "                R1DMorphCopyWeights(dstData->m_values, srcData->m_values, count);\n"),
}
import itertools
REPL = {}
for n in (1, 2, 3, 4):
    for c in itertools.combinations(M, n):
        REPL["_".join(c)] = [(ANCH, H + ANCH)] + [M[k] for k in c]
