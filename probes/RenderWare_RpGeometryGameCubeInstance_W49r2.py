"""Wave 49 (r2): fn_8046C0D4: (lists + listsSize) + 31 kept whole and the mesh offset a copy of the
counter's zero, under scoped optimizer pragmas (RwFreeList's wave 47 lever)."""
SCORE = ["fn_8046C0D4"]
SIG = "RwResEntry *fn_8046C0D4(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {"
END = "    fn_80394F2C();\n    return entry;\n}\n"
D = "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    for (k = 0, offset = 0;"
DECL = "    u32 listSize;\n\n    desc = fn_8046BEC4(geom);"
REPL = {}
datas = {
  "base": D,
  "end": "    end = (u32)lists + listsSize;\n    data = (u8 *)((end + 31) & ~31);\n    for (k = 0, offset = 0;",
  "endcp": "    end = (u32)lists + listsSize;\n    data = (u8 *)((end + 31) & ~31);\n    for (k = 0, offset = k;",
  "endk": "    end = (u32)lists + listsSize;\n    data = (u8 *)((end + 31) & ~31);\n    k = 0;\n    offset = k;\n    for (;",
  "cp": "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    for (k = 0, offset = k;",
  "k": "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    k = 0;\n    offset = k;\n    for (;",
}
for dn, d in datas.items():
    for pr in ("", "opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_assignments", "opt_loop_invariants", "opt_strength_reduction"):
        r = [(D, d), (DECL, "    u32 listSize;\n    u32 end;\n\n    desc = fn_8046BEC4(geom);")]
        if pr:
            r += [(SIG, "#pragma %s off\n" % pr + SIG), (END, END + "#pragma %s reset\n" % pr)]
        REPL[dn + "_" + (pr or "none")] = r
