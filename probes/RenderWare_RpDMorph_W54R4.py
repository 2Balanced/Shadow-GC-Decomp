"""Wave 54 (R4): fn_80444088. dst (v32) has 28 neighbours and is pushed first; retail pushes it
last. Copies kept by '#pragma opt_propagation off' (coalesced, still neighbours) or a short-lived
declared local to give dst its 29th neighbour."""
SCORE = ["fn_80444088"]
exec(open("probes/RenderWare_RpDMorph_W53R4.py").read().split("TAIL =")[0].split("SCORE =")[1].split("\n", 1)[1])
P0 = "#pragma opt_propagation off\n"
P1 = "\n#pragma opt_propagation reset\n"
V = {
 "ret": OLD.replace("    u32 count;\n", "    void *result = dst;\n    u32 count;\n", 1).replace("    return dst;\n", "    return result;\n"),
 "cnt": OLD.replace("    u32 count;\n", "    u32 count;\n    u32 n;\n", 1).replace("        if (count != 0) {\n", "        n = count;\n        if (n != 0) {\n").replace("count * sizeof", "n * sizeof"),
 "srccopy": OLD.replace("R1Atomic *dst, const R1Atomic *src) {\n", "R1Atomic *dst, const R1Atomic *srcAtomic) {\n    const R1Atomic *src = srcAtomic;\n"),
 "dstcopy": OLD.replace("R1Atomic *dst, const R1Atomic *src) {\n", "R1Atomic *dstAtomic, const R1Atomic *src) {\n    R1Atomic *dst = dstAtomic;\n"),
 "off": OLD.replace("    u32 count;\n", "    u32 count;\n    s32 offset;\n", 1).replace("            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n            dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n",
     "            offset = lbl_805F1430;\n            srcData = (const R1DMorphAtomicData *)((const u8 *)src + offset);\n            dstData = (R1DMorphAtomicData *)((u8 *)dst + offset);\n"),
 "geo": OLD.replace("    u32 count;\n", "    u32 count;\n    void *geometry;\n", 1).replace("    if (src->m_geometry != NULL) {\n        count = fn_80443A54(src->m_geometry);\n",
     "    geometry = src->m_geometry;\n    if (geometry != NULL) {\n        count = fn_80443A54(geometry);\n"),
}
REPL = {}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
    REPL[k + "_pp"] = [(OLD, P0 + v + P1)]
REPL["pp"] = [(OLD, P0 + OLD + P1)]
MC = "                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));\n"
MS = "                    memset(dstData->m_values, 0, count * sizeof(float));\n"
MC2 = "                    size = count * sizeof(float);\n                    memcpy(dstData->m_values, srcData->m_values, size);\n"
MS2 = "                    size = count * sizeof(float);\n                    memset(dstData->m_values, 0, size);\n"
for nm, reps in {"szc": [(MC, MC2)], "szs": [(MS, MS2)], "szb": [(MC, MC2), (MS, MS2)]}.items():
    for dn, dd in {"a": ("    u32 count;\n", "    u32 count;\n    u32 size;\n"), "b": ("    u32 count;\n", "    u32 size;\n    u32 count;\n"),
                   "c": ("    const R1DMorphAtomicData *srcData;\n", "    const R1DMorphAtomicData *srcData;\n    u32 size;\n")}.items():
        v = OLD.replace(*dd)
        for a, b in reps:
            v = v.replace(a, b)
        REPL[nm + dn] = [(OLD, v)]
        for pn, pp in {"pp": "opt_propagation", "pl": "opt_lifetimes"}.items():
            REPL[nm + dn + "_" + pn] = [(OLD, "#pragma %s off\n" % pp + v + "\n#pragma %s reset\n" % pp)]
