"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444A2C declaration shapes."""
SCORE = ["fn_80444A2C"]
TOP = """    R1Geometry *geometry = atomic->m_geometry;
    s32 numVertices = geometry->m_numVertices;
"""
REPL = {
 "base": [],
 "nv_first": [(TOP, """    s32 numVertices;
    R1Geometry *geometry = atomic->m_geometry;

    numVertices = geometry->m_numVertices;
""")],
 "nv_first2": [(TOP, """    s32 numVertices = atomic->m_geometry->m_numVertices;
    R1Geometry *geometry = atomic->m_geometry;
""")],
 "u32nv": [(TOP, """    R1Geometry *geometry = atomic->m_geometry;
    u32 numVertices = geometry->m_numVertices;
""")],
}
# one index for all three passes
ONE = [(TOP, TOP + "    u32 index;\n"),
       ("""    if (sources[0] == NULL) {
        u32 index;
""", """    if (sources[0] == NULL) {
"""),
       ("""        u32 sizes[4];
        u32 total;
        u32 index;
""", """        u32 sizes[4];
        u32 total;
""")]
REPL["oneidx"] = ONE
REPL["oneidx_nv"] = ONE[1:] + [(TOP, """    s32 numVertices;
    R1Geometry *geometry = atomic->m_geometry;
    u32 index;

    numVertices = geometry->m_numVertices;
""")]
