"""Wave 54 (R2): fn_8044F9E4 (d1's end sum), the geometry-array count's counter as a caller local
reached through a pointer."""
SCORE = ["fn_8044F9E4"]
L0 = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize) + listsSize;\n"
L1 = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize + listsSize);\n"
NG0 = """static inline u32 SkinNumGeometryArrays(R2Geometry *geometry) {
    u32 flags = geometry->flags;
    u32 n = 1;

    if (flags & 0x10) {
        n++;
    }
    if (flags & 8) {
        n++;
    }
    if (flags & 0x84) {
        s32 count = geometry->numTexCoordSets;
        s32 i;

        for (i = 0; i < count; i++) {
            n++;
        }
    }
    return n;
}
"""
NG1 = NG0.replace("(R2Geometry *geometry) {", "(R2Geometry *geometry, s32 *j) {").replace("        s32 i;\n", "").replace("for (i = 0; i < count; i++)", "for (*j = 0; *j < count; (*j)++)")
C1 = ("((SkinVtxArray *)vertexData)[SkinNumGeometryArrays(geometry)].data", "((SkinVtxArray *)vertexData)[SkinNumGeometryArrays(geometry, &j)].data")
C2 = ("        n = SkinNumGeometryArrays(geometry);\n", "        n = SkinNumGeometryArrays(geometry, &j);\n")
REPL = {}
for pos, (a, b) in {"last": ("    u16 *slots;\n    \n", None), }.items(): pass
DECLS = {"last": ("    u16 *slots;\n", "    u16 *slots;\n    s32 j;\n"), "first": ("    SkinArrays arrays;\n", "    s32 j;\n    SkinArrays arrays;\n"),
         "mid": ("    u32 end;\n", "    u32 end;\n    s32 j;\n"), "mid2": ("    u32 listSize;\n", "    s32 j;\n    u32 listSize;\n")}
for k, d in DECLS.items():
    REPL[k] = [(L0, L1), (NG0, NG1), C1, C2, d]
NG2 = NG1.replace("        s32 count = geometry->numTexCoordSets;\n\n", "").replace("*j < count", "*j < geometry->numTexCoordSets")
NG3 = NG1.replace("    u32 flags = geometry->flags;\n    u32 n = 1;\n", "    u32 flags = geometry->flags;\n    u32 n = 1;\n    s32 count;\n").replace("        s32 count = geometry->numTexCoordSets;\n", "        count = geometry->numTexCoordSets;\n")
NG4 = NG1.replace("    u32 flags = geometry->flags;\n    u32 n = 1;\n", "    s32 count;\n    u32 flags = geometry->flags;\n    u32 n = 1;\n").replace("        s32 count = geometry->numTexCoordSets;\n", "        count = geometry->numTexCoordSets;\n")
NG5 = NG1.replace("s32 *j", "u32 *j")
NG6 = NG1.replace("(R2Geometry *geometry, s32 *j)", "(R2Geometry *geometry, s32 *j, s32 count)").replace("        s32 count = geometry->numTexCoordSets;\n\n", "")
REPL = {}
d = DECLS["first"]
for k, ng in {"nc": NG2, "ct": NG3, "ct0": NG4}.items():
    REPL[k] = [(L0, L1), (NG0, ng), C1, C2, d]
REPL["u"] = [(L0, L1), (NG0, NG5), C1, C2, ("    SkinArrays arrays;\n", "    u32 j;\n    SkinArrays arrays;\n")]
REPL["pc"] = [(L0, L1), (NG0, NG6), (C1[0], C1[1].replace("&j)", "&j, geometry->numTexCoordSets)")), (C2[0], C2[1].replace("&j)", "&j, geometry->numTexCoordSets)")), d]
NG7 = NG1.replace("(R2Geometry *geometry, s32 *j)", "(R2Geometry *geometry, s32 *j, s32 *count)").replace("        s32 count = geometry->numTexCoordSets;\n", "        *count = geometry->numTexCoordSets;\n").replace("*j < count", "*j < *count")
REPL = {}
for k, dd in {"pp_f": ("    SkinArrays arrays;\n", "    s32 j;\n    s32 count;\n    SkinArrays arrays;\n"),
              "pp_r": ("    SkinArrays arrays;\n", "    s32 count;\n    s32 j;\n    SkinArrays arrays;\n"),
              "pp_l": ("    u16 *slots;\n", "    u16 *slots;\n    s32 j;\n    s32 count;\n"),
              "pp_l2": ("    u16 *slots;\n", "    u16 *slots;\n    s32 count;\n    s32 j;\n")}.items():
    REPL[k] = [(L0, L1), (NG0, NG7), (C1[0], C1[1].replace("&j)", "&j, &count)")), (C2[0], C2[1].replace("&j)", "&j, &count)")), dd]
