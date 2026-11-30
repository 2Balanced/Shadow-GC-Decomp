"""Wave 44 (w3): fn_8046C0D4's header copy. Retail holds the instance data in r25 until the list
records are placed and the header in r21 (a copy made after the memset, used in the vertex loop
and at the end): the type of the instance-data variable and where the header is taken from."""
SCORE = ["fn_8046C0D4"]
DECL = "    u8 *instData;\n    u8 *data;\n    u32 i;\n    s32 j;\n    RpMorphTarget *morph;\n\n    desc = fn_8046BEC4(geom);\n"
A_OLD = ("    instSize = size;\n    instData = (u8 *)(entry + 1);\n    memset(instData, 0, size);\n"
         "    header = (RwGameCubeInstHeader *)instData;\n")
L_OLD = "    lists = (RwGameCubeDisplayList *)((u8 *)header + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n"
def v(ty, a, l):
    return [(DECL, DECL.replace("    u8 *instData;\n", "    %s instData;\n" % ty)), (A_OLD, a), (L_OLD, l)]
LI = "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n"
LH = L_OLD
LIC = "    lists = (RwGameCubeDisplayList *)((u8 *)instData + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n"
REPL = {
    "cur": [],
    "u32_li": v("u32", "    instSize = size;\n    instData = (u32)(entry + 1);\n    memset((void *)instData, 0, size);\n    header = (RwGameCubeInstHeader *)instData;\n", LI),
    "u32_lh": v("u32", "    instSize = size;\n    instData = (u32)(entry + 1);\n    memset((void *)instData, 0, size);\n    header = (RwGameCubeInstHeader *)instData;\n", LH),
    "void_li": v("void *", "    instSize = size;\n    instData = entry + 1;\n    memset(instData, 0, size);\n    header = (RwGameCubeInstHeader *)instData;\n", LIC),
    "entry_li": v("RwResEntry *", "    instSize = size;\n    instData = entry + 1;\n    memset(instData, 0, size);\n    header = (RwGameCubeInstHeader *)instData;\n", LIC),
    "hdr_first": v("u8 *", "    instSize = size;\n    instData = (u8 *)(entry + 1);\n    header = (RwGameCubeInstHeader *)instData;\n    memset(instData, 0, size);\n", LI),
    "hdr_entry": v("u8 *", "    instSize = size;\n    instData = (u8 *)(entry + 1);\n    memset(instData, 0, size);\n    header = (RwGameCubeInstHeader *)(entry + 1);\n", LI),
    "no_inst": v("u8 *", "    instSize = size;\n    memset(entry + 1, 0, size);\n    header = (RwGameCubeInstHeader *)(entry + 1);\n", "    lists = (RwGameCubeDisplayList *)((u8 *)(entry + 1) + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n"),
    "u8_li": v("u8 *", A_OLD, LI),
}

END_OLD = "    fn_8046F208(desc, header, &arrays, data);\n    fn_8046F6CC(desc, header, &arrays, 0, 0);\n    DCFlushRange(header, instSize);\n"
REPL.update({
    "t1_redef_end": [(L_OLD, LI), (END_OLD, "    header = (RwGameCubeInstHeader *)instData;\n" + END_OLD)],
    "t1_redef_end_lh": [(END_OLD, "    header = (RwGameCubeInstHeader *)instData;\n" + END_OLD)],
    "t2_data": [(A_OLD, "    instSize = size;\n    data = (u8 *)(entry + 1);\n    memset(data, 0, size);\n    header = (RwGameCubeInstHeader *)data;\n"),
                (L_OLD, "    lists = (RwGameCubeDisplayList *)(data + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n")],
    "t3_i": [(A_OLD, "    instSize = size;\n    i = (u32)(entry + 1);\n    memset((void *)i, 0, size);\n    header = (RwGameCubeInstHeader *)i;\n"),
             (L_OLD, "    lists = (RwGameCubeDisplayList *)(i + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n")],
    "t4_lists": [(A_OLD, "    instSize = size;\n    lists = (RwGameCubeDisplayList *)(entry + 1);\n    memset(lists, 0, size);\n    header = (RwGameCubeInstHeader *)lists;\n"),
                 (L_OLD, "    lists = (RwGameCubeDisplayList *)((u8 *)lists + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n")],
})

def t3(var, lists_from, cast="(u32)"):
    a = "    instSize = size;\n    %s = %s(entry + 1);\n    memset((void *)%s, 0, size);\n    header = (RwGameCubeInstHeader *)%s;\n" % (var, cast, var, var)
    if lists_from == "h":
        l = L_OLD
    else:
        l = "    lists = (RwGameCubeDisplayList *)(%s + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n" % var
    return [(A_OLD, a), (L_OLD, l)]
REPL.update({"t3_i_lh": t3("i", "h"), "t3_listSize": t3("listSize", "x"), "t3_listSize_lh": t3("listSize", "h"),
             "t3_j": t3("j", "x", "(s32)"), "t3_j_lh": t3("j", "h", "(s32)")})


# The list placement of fn_8046C0D4 (the same two lines stand in fn_8046B79C first, so the
# variants above changed that function's lists instead).
TAILC = "    for (i = 0; i < geom->mesh->numMeshes; i++) {\n        u16 *meshIndices;\n"
def fixl(variant):
    out = []
    for old, new in variant:
        if old == L_OLD:
            out.append((old + TAILC, new + TAILC))
        else:
            out.append((old, new))
    return out
for _k in list(REPL):
    if any(o == L_OLD for o, n in REPL[_k]):
        REPL["c_" + _k] = fixl(REPL[_k])
