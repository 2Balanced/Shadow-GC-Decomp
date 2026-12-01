"""Wave 49 (r2): fn_8046C0D4: the mesh offset as the strength-reduced index of k (retail mr r27,r25)."""
SCORE = ["fn_8046C0D4"]
SIG = "RwResEntry *fn_8046C0D4(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {"
END = "    fn_80394F2C();\n    return entry;\n}\n"
D = "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    for (k = 0, offset = 0;"
DECL = "    u32 listSize;\n\n    desc = fn_8046BEC4(geom);"
E = "    end = (u32)lists + listsSize;\n    data = (u8 *)((end + 31) & ~31);\n    for (k = 0;"
M = "((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))"
OFF = "        offset += sizeof(RpMesh);\n"
REPL = {}
for mn, m in {"idx": "(&RPMESHES(geom->mesh)[k])", "idx2": "((RpMesh *)((u8 *)RPMESHES(geom->mesh) + k * sizeof(RpMesh)))", "idx3": "(RPMESHES(geom->mesh) + k)"}.items():
    for pr in ("", "opt_dead_assignments"):
        r = [(D, E), (DECL, "    u32 listSize;\n    u32 end;\n\n    desc = fn_8046BEC4(geom);"), (M, m), (M, m), (M, m), (OFF, "")]
        if pr:
            r += [(SIG, "#pragma %s off\n" % pr + SIG), (END, END + "#pragma %s reset\n" % pr)]
        REPL[mn + "_" + (pr or "x")] = r
