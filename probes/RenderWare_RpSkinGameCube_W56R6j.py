"""Wave 56 (R6): fn_8044F9E4 on W56R6i's npar_direct (n a written parameter, the count read in the loop
condition: 14 rows) - the second expansion's n web after its counter's, and the end sum's node above
the list address's."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6i.py").read())
B = REPL["npar_direct"]
NGD = NGS["npar_direct"]
HEAD = "static inline u32 SkinNumGeometryArrays(R2Geometry *geometry, s32 *j, u32 n) {\n    u32 flags = geometry->flags;\n\n    n = 1;\n"
assert HEAD in NGD
L0 = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize + listsSize);\n"
ENDS = {
 "e_g": "    end = (u32)(instData + headerSize);\n    lists = (R2DisplayList *)end;\n    end += listsSize;\n",
 "e_g2": "    end = (u32)(instData + headerSize);\n    lists = (R2DisplayList *)end;\n    end = end + listsSize;\n",
 "e_l": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)lists + listsSize;\n",
 "e_l2": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(lists) + listsSize;\n",
 "e_h": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)((u8 *)lists + listsSize);\n",
 "e_d": "    data = instData + headerSize;\n    lists = (R2DisplayList *)data;\n    end = (u32)(data + listsSize);\n",
}
NV = {
 "n_order": NGD.replace("(R2Geometry *geometry, s32 *j, u32 n)", "(R2Geometry *geometry, u32 n, s32 *j)"),
 "n_first": NGD.replace(HEAD, "static inline u32 SkinNumGeometryArrays(R2Geometry *geometry, s32 *j, u32 n) {\n    u32 flags;\n\n    n = 1;\n    flags = geometry->flags;\n"),
 "n_one": NGD.replace(HEAD, "static inline u32 SkinNumGeometryArrays(R2Geometry *geometry, s32 *j, u32 n) {\n    u32 flags = geometry->flags;\n\n"),
}
REPL = {"base": B}
for k, v in ENDS.items():
    REPL[k] = B + [(L0, v)]
for k, v in NV.items():
    r = [(NG0, v)] + B[1:]
    if k == "n_order":
        r = [(NG0, v), (C1, "SkinNumGeometryArrays(geometry, 0, &j)].data"), (C2, "        n = SkinNumGeometryArrays(geometry, 0, &j);\n")]
    if k == "n_one":
        r = [(NG0, v), (C1, "SkinNumGeometryArrays(geometry, &j, 1)].data"), (C2, "        n = SkinNumGeometryArrays(geometry, &j, 1);\n")]
    REPL[k] = r
