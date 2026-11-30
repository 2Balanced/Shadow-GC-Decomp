"""Wave 44 (w3): fn_8046C0D4's last four rows: the list placement (retail adds lists and
listsSize first, then 31) and the second loop's start (retail copies the counter's zero into
the mesh offset: mr r27,r25) and end (lists += 8 ahead of the counter)."""
SCORE = ["fn_8046C0D4"]
P = "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    for (k = 0; k < geom->mesh->numMeshes; k++) {\n"
E = "        lists++;\n        data += listSize;\n    }\n    fn_8046F208(desc, header, &arrays, data);\n"
E0 = "        data += listSize;\n        lists++;\n    }\n    fn_8046F208(desc, header, &arrays, data);\n"
E1 = "        data += listSize;\n    }\n    fn_8046F208(desc, header, &arrays, data);\n"
L = "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n"
F = "    for (k = 0; k < geom->mesh->numMeshes; k++) {\n"
D = "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n"
REPL = {
    "cur": [],
    "e0": [(E, E0)],
    "e_for": [(P, P.replace("k++)", "k++, lists++)")), (E, E1)],
    "e_for2": [(P, P.replace("k++)", "lists++, k++)")), (E, E1)],
    "k_early": [(P, L + "    k = 0;\n" + D + "    for (; k < geom->mesh->numMeshes; k++) {\n"), (E, E0)],
    "k_first": [(P, "    k = 0;\n" + L + D + "    for (; k < geom->mesh->numMeshes; k++) {\n"), (E, E0)],
    "while": [(P, L + D + "    k = 0;\n    while (k < geom->mesh->numMeshes) {\n"), (E, "        data += listSize;\n        lists++;\n        k++;\n    }\n    fn_8046F208(desc, header, &arrays, data);\n")],
    "d_two": [(P, L + "    data = (u8 *)lists + listsSize;\n    data = (u8 *)(((u32)data + 31) & ~31);\n" + F), (E, E0)],
    "d_end": [(P, L + "    data = (u8 *)lists + listsSize;\n" + F.replace("k = 0", "data = (u8 *)(((u32)data + 31) & ~31), k = 0")), (E, E0)],
    "d_idx": [(P, L + "    data = (u8 *)(((u32)&lists[geom->mesh->numMeshes] + 31) & ~31);\n" + F), (E, E0)],
    "d_plus": [(P, L + "    data = (u8 *)((31 + ((u32)lists + listsSize)) & ~31);\n" + F), (E, E0)],
    "d_u32": [(P, L + "    data = (u8 *)((((u32)lists + listsSize) + 31u) & ~31u);\n" + F), (E, E0)],
    "d_s32": [(P, L + "    data = (u8 *)(((s32)lists + (s32)listsSize + 31) & ~31);\n" + F), (E, E0)],
}

A = "    instSize = size;\n    instData = (u8 *)(entry + 1);\n    memset(instData, 0, size);\n    header = (RwGameCubeInstHeader *)instData;\n"
def t3(var, cast, extra=()):
    a = "    instSize = size;\n    %s = %s(entry + 1);\n    memset((void *)%s, 0, size);\n    header = (RwGameCubeInstHeader *)%s;\n" % (var, cast, var, var)
    p = P.replace("(instData + headerSize)", "(%s + headerSize)" % var)
    return [(A, a), (P, p), (E, E0)] + list(extra)
REPL.update({
    "t3_k": t3("k", "(u32)"),
    "t3_i_both": t3("i", "(u32)", [("    for (i = 0; i < geom->mesh->numMeshes; i++) {\n        size +=", "    for (i = 0; i < geom->mesh->numMeshes; i++) {\n        size +=")]),
    "t3_data": t3("data", "(u8 *)"),
    "t3_lists": [(A, "    instSize = size;\n    lists = (RwGameCubeDisplayList *)(entry + 1);\n    memset(lists, 0, size);\n    header = (RwGameCubeInstHeader *)lists;\n"),
                 (P, P.replace("(instData + headerSize)", "((u8 *)lists + headerSize)")), (E, E0)],
})

def tmp(v, cast="(u32)"):
    return [(P, L + "    %s = %slists + listsSize;\n    data = (u8 *)((%s + 31) & ~31);\n" % (v, cast, v) + F), (E, E0)]
REPL.update({"tmp_size": tmp("size"), "tmp_listSize": tmp("listSize"), "tmp_i": tmp("i"), "tmp_k": tmp("k"),
             "tmp_data": [(P, L + "    data = (u8 *)lists + listsSize;\n    data += 31;\n    data = (u8 *)((u32)data & ~31);\n" + F), (E, E0)],
             "tmp_i_e": tmp("i")[:1]})
