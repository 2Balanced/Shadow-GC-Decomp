"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C, the atomic data offset as a local of its own."""
SCORE = ["fn_80444E7C"]
TOP = """R1Atomic *fn_80444E7C(R1Atomic *atomic, R1ResEntry **repEntry) {
    R1DMorphAtomicData *atomicData;
    R1DMorphGeometryData *data;
    R1GxInstance *instance;
    u32 numVertices;
    u32 targetFlags;
    u32 index;
    u32 i;
    float weight;
    u32 geometryFlags;
    R1Geometry *geometry;

    geometry = atomic->m_geometry;
    atomicData = DMORPH_ATOMIC(atomic);
    data = DMORPH_OF(geometry);
"""
REST = """    R1DMorphGeometryData *data;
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
 "constoff": """R1Atomic *fn_80444E7C(R1Atomic *atomic, R1ResEntry **repEntry) {
    const s32 offset = lbl_805F1430;
#undef DMORPH_ATOMIC
#define DMORPH_ATOMIC(a) ((R1DMorphAtomicData *)((u8 *)(a) + offset))
    R1DMorphAtomicData *atomicData;
""" + REST + """
    geometry = atomic->m_geometry;
    atomicData = DMORPH_ATOMIC(atomic);
    data = DMORPH_OF(geometry);
""",
 "constoff_obj": """R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {
    const s32 offset = lbl_805F1430;
#undef DMORPH_ATOMIC
#define DMORPH_ATOMIC(a) ((R1DMorphAtomicData *)((u8 *)(a) + offset))
    R1Atomic *atomic = object;
    R1DMorphAtomicData *atomicData;
""" + REST + """
    geometry = atomic->m_geometry;
    atomicData = DMORPH_ATOMIC(atomic);
    data = DMORPH_OF(geometry);
""",
 "constptr": """R1Atomic *fn_80444E7C(R1Atomic *atomic, R1ResEntry **repEntry) {
    R1DMorphAtomicData *const atomicData = DMORPH_ATOMIC(atomic);
""" + REST + """
    geometry = atomic->m_geometry;
    data = DMORPH_OF(geometry);
""",
 "constptr_obj": """R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {
    R1DMorphAtomicData *const atomicData = DMORPH_ATOMIC(object);
    R1Atomic *const atomic = object;
""" + REST + """
    geometry = atomic->m_geometry;
    data = DMORPH_OF(geometry);
""",
 "constatom_obj": """R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {
    R1DMorphAtomicData *atomicData = DMORPH_ATOMIC(object);
    R1Atomic *const atomic = object;
""" + REST + """
    geometry = atomic->m_geometry;
    data = DMORPH_OF(geometry);
""",
}
REPL = {k: [(TOP, v)] for k, v in V.items()}
