"""Wave 47 (r2, round 2): fn_8046C0D4 - the mesh offset as a copy of the counter's zero and the list end
summed before the rounding."""
SCORE = ["fn_8046C0D4", "fn_8046B79C"]
D0 = "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {\n"
DATA = {
 "o": "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n",
 "d1": "    data = (u8 *)lists + listsSize;\n    data = (u8 *)(((u32)data + 31) & ~31);\n",
 "d3": "    data = (u8 *)((u32)((u8 *)lists + listsSize + 31) & ~31);\n",
 "d4": "    data = (u8 *)(((u32)&((u8 *)lists)[listsSize] + 31) & ~31);\n",
 "d5": "    data = (u8 *)((((u32)lists + listsSize) + 31) & ~31);\n",
}
FOR = {
 "o": "    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {\n",
 "f1": "    for (k = 0, offset = k; k < geom->mesh->numMeshes; k++) {\n",
 "f2": "    for (offset = k = 0; k < geom->mesh->numMeshes; k++) {\n",
 "f3": "    for (k = offset = 0; k < geom->mesh->numMeshes; k++) {\n",
 "f4": "    k = 0;\n    offset = k;\n    for (; k < geom->mesh->numMeshes; k++) {\n",
}
REPL = {}
for dk, d in DATA.items():
    for fk, f in FOR.items():
        REPL[dk + "_" + fk] = [(D0, d + f)]
