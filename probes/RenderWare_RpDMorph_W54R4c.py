"""Wave 54 (R4): fn_80444088 with the memcpy size as a kept local (dst gets its 29th neighbour,
r31): colsim then wants CreateValues' byte size numbered between srcData and dstData, i.e. a
declared local of the caller passed to a sized variant of the inline."""
SCORE = ["fn_80444088"]
exec(open("probes/RenderWare_RpDMorph_W53R4.py").read().split("TAIL =")[0].split("SCORE =")[1].split("\n", 1)[1])
MC = "                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));\n"
MC2 = "                    size = count * sizeof(float);\n                    memcpy(dstData->m_values, srcData->m_values, size);\n"
HELP = """static inline R1Atomic *R1DMorphAtomicCreateValuesSized(R1Atomic *atomic, R1DMorphAtomicData *data, u32 bytes) {
    data->m_values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);
    if (data->m_values == NULL) {
        u32 error[2];
        error[0] = 0x122;
        error[1] = fn_8047DC28(0x80000013, bytes);
        fn_8047DB84(error);
        return NULL;
    }
    memset(data->m_values, 0, bytes);
    return atomic;
}

"""
CV = "            if (R1DMorphAtomicCreateValues(dst, dstData) != NULL) {\n"
CV2 = "            bytes = fn_80443A54(dst->m_geometry) * sizeof(float);\n            if (R1DMorphAtomicCreateValuesSized(dst, dstData, bytes) != NULL) {\n"
DECL = "    u32 count;\n    R1DMorphAtomicData *dstData;\n    const R1DMorphAtomicData *srcData;\n"
import itertools as _it
REPL = {}
names = {"count": "    u32 count;\n", "size": "    u32 size;\n", "bytes": "    u32 bytes;\n", "dstData": "    R1DMorphAtomicData *dstData;\n", "srcData": "    const R1DMorphAtomicData *srcData;\n"}
for perm in _it.permutations(["count", "size", "bytes", "dstData", "srcData"]):
    v = OLD.replace(DECL, "".join(names[n] for n in perm)).replace(MC, MC2).replace(CV, CV2)
    for pn in ("pp",):
        REPL["_".join(perm)] = [(OLD, HELP + "#pragma opt_propagation off\n" + v + "\n#pragma opt_propagation reset\n")]
