"""Wave 49 (r2): fn_8046C0D4: the mesh offset's zero copied from the counter through a type change."""
SCORE = ["fn_8046C0D4"]
SIG = "RwResEntry *fn_8046C0D4(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {"
END = "    fn_80394F2C();\n    return entry;\n}\n"
D = "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    for (k = 0, offset = 0;"
DECL = "    u32 listSize;\n\n    desc = fn_8046BEC4(geom);"
E = "    end = (u32)lists + listsSize;\n    data = (u8 *)((end + 31) & ~31);\n"
REPL = {}
loops = {"a": "    for (k = 0, offset = k;", "b": "    k = 0;\n    offset = k;\n    for (;", "c": "    for (k = 0, offset = (u32)k;",
         "d": "    for (k = 0, offset = (u16)k;", "e": "    for (k = 0, offset = k * sizeof(RpMesh);", "f": "    for (offset = 0, k = offset;"}
types = {"uu": ("    u32 offset;\n", "    u32 k;\n"), "us": ("    u32 offset;\n", "    s32 k;\n"), "su": ("    s32 offset;\n", "    u32 k;\n"), "ss": ("    s32 offset;\n", "    s32 k;\n")}
for ln, l in loops.items():
    for tn, (to, tk) in types.items():
        for pr in ("opt_dead_assignments",):
            r = [(D, E + l), (DECL, "    u32 listSize;\n    u32 end;\n\n    desc = fn_8046BEC4(geom);"),
                 ("    u32 offset;\n    s32 instSize;\n    u32 k;\n", to + "    s32 instSize;\n" + tk),
                 (SIG, "#pragma %s off\n" % pr + SIG), (END, END + "#pragma %s reset\n" % pr)]
            REPL[ln + tn] = r
