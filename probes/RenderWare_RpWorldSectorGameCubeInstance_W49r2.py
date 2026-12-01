"""Wave 49 (r2): fn_8046D4C8: (lists + listsSize) + 31 kept whole (end variable + opt_dead_assignments off)."""
SCORE = ["fn_8046D4C8"]
SIG = "RwResEntry *fn_8046D4C8(RpWorld *world, RpWorldSector *sector, void *owner, RwResEntry **ownerRef) {"
END = "    fn_8046F6CC(desc, header, &arrays, 1, &sector->unk6C);\n    DCFlushRange(header, instSize);\n    fn_80394F2C();\n    return entry;\n}\n"
D = "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n    for (k = 0, offset = 0; k < sector"
DECL = "    u32 primitive;\n"
REPL = {}
for pr in ("", "opt_dead_assignments"):
    for dn, dd in {"after": ("    u32 primitive;\n", "    u32 primitive;\n    u32 end;\n"), "first": ("    RwGameCubeArrays arrays;\n", "    u32 end;\n    RwGameCubeArrays arrays;\n")}.items():
        r = [(D, "    end = (u32)lists + listsSize;\n    data = (u8 *)((end + 31) & ~31);\n    for (k = 0, offset = 0; k < sector"), (SIG, SIG + "\n" if False else SIG)]
        r.append((SIG + "\n" + dd[0] if dn == "first" else dd[0], (SIG + "\n" + dd[1]) if dn == "first" else dd[1]))
        if pr:
            r += [(SIG, "#pragma %s off\n" % pr + SIG), (END, END + "#pragma %s reset\n" % pr)]
        REPL[dn + "_" + (pr or "x")] = r
