"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C, the target flag scan in an inline function."""
SCORE = ["fn_80444E7C"]
ANCHOR = "/* The pipeline's instance callback: reserves the streams"
H = """/* The arrays any target changes, and the positions. */
static inline u32 DMorphTargetFlags(const R1DMorphGeometryData *data) {
    u32 flags = 2;
    u32 i;

    for (i = 0; i < data->m_numTargets; i++) {
        flags |= data->m_targets[i].m_flags;
    }
    return flags;
}

"""
L = """    targetFlags = 2;
    instance = &((R1GxResEntry *)*repEntry)->instance;
    geometryFlags = geometry->m_flags;
    for (i = 0; i < data->m_numTargets; i++) {
        targetFlags |= data->m_targets[i].m_flags;
    }
"""
V = {
 "f1": """    targetFlags = DMorphTargetFlags(data);
    instance = &((R1GxResEntry *)*repEntry)->instance;
    geometryFlags = geometry->m_flags;
""",
 "f2": """    instance = &((R1GxResEntry *)*repEntry)->instance;
    geometryFlags = geometry->m_flags;
    targetFlags = DMorphTargetFlags(data);
""",
 "f3": """    instance = &((R1GxResEntry *)*repEntry)->instance;
    targetFlags = DMorphTargetFlags(data);
    geometryFlags = geometry->m_flags;
""",
}
REPL = {k: [(ANCHOR, H + ANCHOR), (L, v)] for k, v in V.items()}
H2 = H.replace("const R1DMorphGeometryData *data", "R1DMorphGeometryData *data")
for k, v in V.items():
    REPL[k + "nc"] = [(ANCHOR, H2 + ANCHOR), (L, v)]
