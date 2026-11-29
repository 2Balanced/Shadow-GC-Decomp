"""RenderWare/RpNativeDataGameCube.c round 2: fn_80464DAC (the writer); retail computes numMeshes * 8
twice (no CSE across the stream calls)."""
HS = """    headerSize = sizeof(RxGCInstanceHeader) + (header->numArrays - 1) * sizeof(RxGCInstanceArray) +
                 numMeshes * sizeof(RxGCInstanceMesh);
"""
BS = "    base = (u8 *)(((u32)meshes + (numMeshes * sizeof(RxGCInstanceMesh) + 31)) & ~31);\n"
REPL = {
    "base": [],
    "hs_swap": [(HS, HS.replace("numMeshes * sizeof(RxGCInstanceMesh)", "sizeof(RxGCInstanceMesh) * numMeshes"))],
    "bs_swap": [(BS, BS.replace("numMeshes * sizeof(RxGCInstanceMesh)", "sizeof(RxGCInstanceMesh) * numMeshes"))],
    "bs_addr": [(BS, "    base = (u8 *)(((u32)&meshes[numMeshes] + 31) & ~31);\n")],
    "bs_ptr": [(BS, "    base = (u8 *)(((u32)(meshes + numMeshes) + 31) & ~31);\n")],
    "hs_ptr": [(HS, "    headerSize = (u8 *)(meshes + numMeshes) - (u8 *)header;\n")],
    "hs_order": [(HS, """    headerSize = numMeshes * sizeof(RxGCInstanceMesh) + sizeof(RxGCInstanceHeader) +
                 (header->numArrays - 1) * sizeof(RxGCInstanceArray);
""")],
    "bs_sum": [(BS, "    base = (u8 *)((numMeshes * sizeof(RxGCInstanceMesh) + (u32)meshes + 31) & ~31);\n")],
}
SCORE = ["fn_80464DAC"]

SIG = "RwStream *fn_80464DAC(RwStream *stream, RwResEntry *repEntry, u32 numMeshes) {"
SIGS = "RwStream *fn_80464DAC(RwStream *stream, RwResEntry *repEntry, s32 numMeshes) {"
REPL["s32_param"] = [(SIG, SIGS)]
REPL["s32_hs8"] = [(SIG, SIGS), (HS, HS.replace("numMeshes * sizeof(RxGCInstanceMesh)", "numMeshes * 8"))]
REPL["s32_bs8"] = [(SIG, SIGS), (BS, BS.replace("numMeshes * sizeof(RxGCInstanceMesh)", "numMeshes * 8"))]
REPL["u32_bs8s"] = [(BS, BS.replace("numMeshes * sizeof(RxGCInstanceMesh)", "(s32)numMeshes * 8"))]
REPL["u32_hs8s"] = [(HS, HS.replace("numMeshes * sizeof(RxGCInstanceMesh)", "(s32)numMeshes * 8"))]

BSR = "    base = (u8 *)(((u32)meshes + numMeshes * sizeof(RxGCInstanceMesh) + 31) & ~31);\n"
for tn, ty in (("ui", "unsigned int"), ("si", "int")):
    sig = SIG.replace("u32 numMeshes", ty + " numMeshes")
    REPL[tn + "_reader"] = [(SIG, sig), (BS, BSR)]
    REPL[tn + "_reader8"] = [(SIG, sig), (BS, BSR.replace("numMeshes * sizeof(RxGCInstanceMesh)", "numMeshes * 8"))]
    REPL[tn + "_hs8"] = [(SIG, sig), (BS, BSR), (HS, HS.replace("numMeshes * sizeof(RxGCInstanceMesh)", "numMeshes * 8"))]
REPL["u32_reader"] = [(BS, BSR)]

BASE8 = [(SIG, SIG.replace("u32 numMeshes", "int numMeshes")), (BS, BSR.replace("numMeshes * sizeof(RxGCInstanceMesh)", "numMeshes * 8"))]
LOOPS = """    for (i = 0; i < header->numArrays; i++) {
        header->arrays[i].data = (void *)((u8 *)header->arrays[i].data - base);
    }
    for (i = 0; i < numMeshes; i++) {
        meshes[i].displayList = (void *)((u8 *)meshes[i].displayList - base);
    }
    if (fn_80480ED0(stream, header, headerSize) == NULL) {
        return NULL;
    }
    for (i = 0; i < header->numArrays; i++) {
        header->arrays[i].data = base + (u32)header->arrays[i].data;
    }
    for (i = 0; i < numMeshes; i++) {
        meshes[i].displayList = base + (u32)meshes[i].displayList;
    }
"""
DECLI = "    u32 i;\n\n    platform = 6;"
def lp(v1, v2, v3, v4):
    t = LOOPS.split("    for (i = 0;")
    out = t[0]
    for v, part in zip((v1, v2, v3, v4), t[1:]):
        part = part.replace("[i]", "[%s]" % v).replace(" i < ", " %s < " % v).replace("; i++)", "; %s++)" % v)
        out += "    for (%s = 0;" % v + part
    return out
REPL["v_iijj"] = BASE8 + [(DECLI, "    u32 i;\n    u32 j;\n\n    platform = 6;"), (LOOPS, lp("i", "i", "j", "j"))]
REPL["v_ijij"] = BASE8 + [(DECLI, "    u32 i;\n    u32 j;\n\n    platform = 6;"), (LOOPS, lp("i", "j", "i", "j"))]
REPL["v_ijji"] = BASE8 + [(DECLI, "    u32 i;\n    u32 j;\n\n    platform = 6;"), (LOOPS, lp("i", "j", "j", "i"))]
REPL["v_ijkl"] = BASE8 + [(DECLI, "    u32 i;\n    u32 j;\n    u32 k;\n    u32 l;\n\n    platform = 6;"), (LOOPS, lp("i", "j", "k", "l"))]
REPL["v_s32"] = BASE8 + [(DECLI, "    s32 i;\n\n    platform = 6;")]

ANCH = "void *fn_80464A94(RwStream *stream, void *owner, RwResEntry **repEntryRef, u32 numMeshes) {\n"
RL = """    for (i = 0; i < header->numArrays; i++) {
        header->arrays[i].data = base + (u32)header->arrays[i].data;
    }
    for (i = 0; i < numMeshes; i++) {
        meshes[i].displayList = base + (u32)meshes[i].displayList;
    }
    (*repEntryRef)->link.next = NULL;
"""
HELP = """/* Turns the instance data's array and display-list offsets into pointers. */
static void InstanceDataRebase(RxGCInstanceHeader *header, RxGCInstanceMesh *meshes, u32 numMeshes,
                               u8 *base) {
    u32 i;
    for (i = 0; i < header->numArrays; i++) {
        header->arrays[i].data = base + (u32)header->arrays[i].data;
    }
    for (i = 0; i < numMeshes; i++) {
        meshes[i].displayList = base + (u32)meshes[i].displayList;
    }
}

"""
WL = """    for (i = 0; i < header->numArrays; i++) {
        header->arrays[i].data = base + (u32)header->arrays[i].data;
    }
    for (i = 0; i < numMeshes; i++) {
        meshes[i].displayList = base + (u32)meshes[i].displayList;
    }
    if (fn_80480ED0(stream, meshes->displayList, dataSize) == NULL) {"""
for hn, h in (("st", HELP), ("inl", HELP.replace("static void", "static inline void"))):
    REPL["h_" + hn] = BASE8 + [(ANCH, h + ANCH),
        (RL, "    InstanceDataRebase(header, meshes, numMeshes, base);\n    (*repEntryRef)->link.next = NULL;\n"),
        (WL, "    InstanceDataRebase(header, meshes, numMeshes, base);\n    if (fn_80480ED0(stream, meshes->displayList, dataSize) == NULL) {")]
SCORE = ["fn_80464DAC", "fn_80464A94"]
