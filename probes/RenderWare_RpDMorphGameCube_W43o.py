"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C head: the target flags loop."""
SCORE = ["fn_80444E7C"]
H = """    targetFlags = 2;
    instance = &((R1GxResEntry *)*repEntry)->instance;
    geometryFlags = geometry->m_flags;
    for (i = 0; i < data->m_numTargets; i++) {
        targetFlags |= data->m_targets[i].m_flags;
    }
"""
D = """    R1DMorphAtomicData *atomicData;
    R1DMorphGeometryData *data;
    R1GxInstance *instance;
    u32 numVertices;
    u32 targetFlags;
    u32 index;
    u32 i;
    float weight;
    u32 geometryFlags;
    R1Geometry *geometry;
"""
V = {
 "ifirst": [(D, """    u32 i;
    R1DMorphAtomicData *atomicData;
    R1DMorphGeometryData *data;
    R1GxInstance *instance;
    u32 numVertices;
    u32 targetFlags;
    u32 index;
    float weight;
    u32 geometryFlags;
    R1Geometry *geometry;
""")],
 "inst1": [(H, """    instance = &((R1GxResEntry *)*repEntry)->instance;
    targetFlags = 2;
    geometryFlags = geometry->m_flags;
    for (i = 0; i < data->m_numTargets; i++) {
        targetFlags |= data->m_targets[i].m_flags;
    }
""")],
 "gf1": [(H, """    geometryFlags = geometry->m_flags;
    targetFlags = 2;
    instance = &((R1GxResEntry *)*repEntry)->instance;
    for (i = 0; i < data->m_numTargets; i++) {
        targetFlags |= data->m_targets[i].m_flags;
    }
""")],
 "blk": [(H, """    targetFlags = 2;
    instance = &((R1GxResEntry *)*repEntry)->instance;
    geometryFlags = geometry->m_flags;
    {
        u32 t;
        for (t = 0; t < data->m_numTargets; t++) {
            targetFlags |= data->m_targets[t].m_flags;
        }
    }
""")],
 "ptr": [(H, """    targetFlags = 2;
    instance = &((R1GxResEntry *)*repEntry)->instance;
    geometryFlags = geometry->m_flags;
    for (i = 0; i < data->m_numTargets; i++) {
        R1DMorphTarget *target = &data->m_targets[i];
        targetFlags |= target->m_flags;
    }
""")],
}
REPL = V
