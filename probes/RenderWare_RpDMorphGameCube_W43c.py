"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444A2C, the stream index kept in a register."""
SCORE = ["fn_80444A2C"]
TOP = """    R1Geometry *geometry = atomic->m_geometry;
    s32 numVertices = geometry->m_numVertices;
"""
NV = (TOP, """    s32 numVertices;
    R1Geometry *geometry = atomic->m_geometry;

    numVertices = geometry->m_numVertices;
""")
I1 = ("""    if (sources[0] == NULL) {
        u32 index;
""", """    if (sources[0] == NULL) {
        %s index;
""")
I2 = ("""        u32 total;
        u32 index;
""", """        u32 total;
        %s index;
""")
REPL = {}
for t in ["register u32", "u8", "u16", "s8", "s16", "int", "unsigned char", "volatile u32"]:
    REPL[t.replace(" ", "_")] = [NV, (I1[0], I1[1] % t), (I2[0], I2[1] % t)]
