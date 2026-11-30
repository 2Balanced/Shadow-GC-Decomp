"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444A2C, each pass starts at stream 0 and counts up."""
SCORE = ["fn_80444A2C"]
TOP = """    R1Geometry *geometry = atomic->m_geometry;
    s32 numVertices = geometry->m_numVertices;
"""
NV = (TOP, """    s32 numVertices;
    R1Geometry *geometry = atomic->m_geometry;

    numVertices = geometry->m_numVertices;
""")
P1 = ("""        sources[0] = instance->streams[0].data;
        instance->streams[0].data = NULL;
        index = 1;
""", """        index = 0;
        sources[index] = instance->streams[index].data;
        instance->streams[index].data = NULL;
        index++;
""")
P2 = ("""        sizes[0] = (instance->streams[0].stride * numVertices + 31) & ~31;
        total = sizes[0] + 6;
        index = 1;
""", """        index = 0;
        sizes[index] = (instance->streams[index].stride * numVertices + 31) & ~31;
        total = sizes[index] + 6;
        index++;
""")
P3 = ("""        instance->streams[0].data = (void *)(((u32)instance->streams[0].data + 0x3D) & ~0x1F);
        index = 1;
""", """        index = 0;
        instance->streams[index].data = (void *)(((u32)instance->streams[index].data + 0x3D) & ~0x1F);
        index++;
""")
REPL = {
 "p123": [NV, P1, P2, P3],
 "p1": [NV, P1],
 "p2": [NV, P2],
 "p3": [NV, P3],
}
