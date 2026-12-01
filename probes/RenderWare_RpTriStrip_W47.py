"""Wave 47 (r3): fn_8045E904: the mesh header declared at each place among the function's locals
(alloctrace: it has to be coloured ahead of `meshes`, i.e. declared before it)."""
SCORE = ["fn_8045E904"]
D = """    RpBuildMeshTriangle **sorted;
    u16 numMeshes = 0;
    RpMesh **meshes;
    TriStripGroup *groups;
    u32 i;
    u32 numGroups;
    RpBuildMeshTriangle **next;
    RpMeshHeader *header;
    RpBuildMeshTriangle *copy;
"""
L = D.splitlines(True)
H = "    RpMeshHeader *header;\n"
L.remove(H)
REPL = {}
for pos in range(len(L) + 1):
    n = L[:pos] + [H] + L[pos:]
    REPL["h%d" % pos] = [(D, "".join(n))]
# on h2: the final block's mesh cursor declared at function scope, at each place
_h2 = "".join(L[:2] + [H] + L[2:])
FB = "        u16 *indices;\n        u32 totalIndices;\n        RpMesh *mesh;\n        u32 size;\n"
L2 = _h2.splitlines(True)
for pos in range(len(L2) + 1):
    n = L2[:pos] + ["    RpMesh *mesh;\n"] + L2[pos:]
    REPL["m%d" % pos] = [(D, "".join(n)), (FB, "        u16 *indices;\n        u32 totalIndices;\n        u32 size;\n")]
