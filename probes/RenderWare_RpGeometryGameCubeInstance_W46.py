"""Wave 46 (r1): fn_8046C0D4, lists + listsSize summed before the 31, the mesh offset copied from
the counter."""
SCORE = ["fn_8046C0D4"]
DA = "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n"
LP = "    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {\n"
DV = {
 "p1": "    data = (u8 *)(((u32)((u8 *)lists + listsSize) + 31) & ~31);\n",
 "p2": "    data = (u8 *)((u32)((u8 *)lists + listsSize + 31) & ~31);\n",
 "p3": "    data = (u8 *)lists + listsSize;\n    data = (u8 *)(((u32)data + 31) & ~31);\n",
 "p4": "    data = (u8 *)(((u32)(instData + headerSize + listsSize) + 31) & ~31);\n",
 "p5": "    data = (u8 *)((((u32)lists + listsSize) + 31) & ~31);\n",
 "p6": "    data = (u8 *)(((u32)&((u8 *)lists)[listsSize] + 31) & ~31);\n",
}
LV = {
 "l0": LP,
 "l1": "    for (k = 0, offset = k; k < geom->mesh->numMeshes; k++) {\n",
 "l2": "    k = 0;\n    offset = k;\n    for (; k < geom->mesh->numMeshes; k++) {\n",
 "l3": "    for (offset = k = 0; k < geom->mesh->numMeshes; k++) {\n",
}
REPL = {}
for a, av in DV.items():
    for b, bv in LV.items():
        REPL[a + "_" + b] = [(DA, av), (LP, bv)]
SIG = "RwResEntry *fn_8046C0D4(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {\n"
HELP = {
 "h1": "static inline u8 *InstAlign32(u8 *p) {\n    return (u8 *)(((u32)p + 31) & ~31);\n}\n\n",
 "h2": "static inline u8 *InstAlign32(u32 p) {\n    return (u8 *)((p + 31) & ~31);\n}\n\n",
 "h3": "static inline u32 InstAlign32(u32 p) {\n    return (p + 31) & ~31;\n}\n\n",
}
CALL = {
 "h1": "    data = InstAlign32((u8 *)lists + listsSize);\n",
 "h2": "    data = InstAlign32((u32)lists + listsSize);\n",
 "h3": "    data = (u8 *)InstAlign32((u32)lists + listsSize);\n",
}
REPL = {}
for k in HELP:
    for b, bv in LV.items():
        REPL[k + "_" + b] = [(SIG, HELP[k] + SIG), (DA, CALL[k]), (LP, bv)]
SIG = "static RwGameCubeVtxDesc geometryVtxDesc;\n"
SCORE = ["fn_8046C0D4", "fn_8046B79C"]
REPL = {}
for k in HELP:
    for b, bv in LV.items():
        REPL[k + "_" + b] = [(SIG, SIG + HELP[k]), (DA, CALL[k]), (LP, bv)]
REPL["cur"] = []
