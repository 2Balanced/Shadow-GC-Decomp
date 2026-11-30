"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C, the atomic as a local of a void * object
and the order of the first locals (targetFlags first)."""
SCORE = ["fn_80444E7C"]
SIG = "R1Atomic *fn_80444E7C(R1Atomic *atomic, R1ResEntry **repEntry) {\n"
D = """    u32 targetFlags;
    u32 i;
    R1DMorphAtomicData *atomicData;
    R1DMorphGeometryData *data;
    R1GxInstance *instance;
    u32 numVertices;
    u32 index;
    float weight;
    u32 geometryFlags;
    R1Geometry *geometry;
"""
REST = ["u32 i;", "R1DMorphGeometryData *data;", "R1GxInstance *instance;", "u32 numVertices;",
        "u32 index;", "float weight;", "u32 geometryFlags;", "R1Geometry *geometry;"]
REPL = {}
import itertools
heads = {
 "a": ["u32 targetFlags;", "R1DMorphAtomicData *atomicData;", "R1Atomic *atomic = object;"],
 "b": ["u32 targetFlags;", "R1Atomic *atomic = object;", "R1DMorphAtomicData *atomicData;"],
 "c": ["R1DMorphAtomicData *atomicData;", "R1Atomic *atomic = object;", "u32 targetFlags;"],
 "d": ["R1Atomic *atomic = object;", "u32 targetFlags;", "R1DMorphAtomicData *atomicData;"],
 "e": ["R1DMorphAtomicData *atomicData;", "u32 targetFlags;", "R1Atomic *atomic = object;"],
}
for k, h in heads.items():
    REPL[k] = [(SIG + D, "R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {\n" +
                "".join("    %s\n" % x for x in h + REST))]
# the atomic data pointer as an initialized local of the void * object
REPL["f"] = [(SIG + D, "R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {\n"
              "    R1DMorphAtomicData *atomicData = DMORPH_ATOMIC(object);\n"
              "    u32 targetFlags;\n    R1Atomic *atomic = object;\n" + "".join("    %s\n" % x for x in REST)),
             ("    atomicData = DMORPH_ATOMIC(atomic);\n", "")]
REPL["g"] = [(SIG + D, "R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {\n"
              "    u32 targetFlags;\n    R1DMorphAtomicData *atomicData = DMORPH_ATOMIC(object);\n"
              "    R1Atomic *atomic = object;\n" + "".join("    %s\n" % x for x in REST)),
             ("    atomicData = DMORPH_ATOMIC(atomic);\n", "")]
