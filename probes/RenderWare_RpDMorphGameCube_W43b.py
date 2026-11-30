"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444A2C, the stream index kept in a register."""
SCORE = ["fn_80444A2C"]
TOP = """    R1Geometry *geometry = atomic->m_geometry;
    s32 numVertices = geometry->m_numVertices;
"""
NV = (TOP, """    s32 numVertices;
    R1Geometry *geometry = atomic->m_geometry;

    numVertices = geometry->m_numVertices;
""")
HEAD = "s32 fn_80444A2C(R1Atomic *atomic,"
TAIL = """    RES_OF(instance->streams[0].data)->instance.token = lbl_805EDF40;
    return 1;
}
"""
REPL = {}
for p in ["opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_strength_reduction", "opt_loop_invariants", "opt_dead_code", "opt_dead_assignments"]:
    REPL[p] = [NV, (HEAD, "#pragma %s off\n" % p + HEAD), (TAIL, TAIL + "#pragma %s reset\n" % p)]
REPL["s32idx"] = [NV] + [("u32 index;", "s32 index;")] * 2
REPL["regidx"] = [NV] + [("u32 index;", "register u32 index;")] * 2
