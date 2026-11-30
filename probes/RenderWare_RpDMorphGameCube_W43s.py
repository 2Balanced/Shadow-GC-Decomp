"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C, the target flags' place among the locals."""
SCORE = ["fn_80444E7C"]
ORDER = ["u32 i;", "R1DMorphAtomicData *atomicData;", "R1DMorphGeometryData *data;",
         "R1GxInstance *instance;", "u32 numVertices;", "u32 targetFlags;", "u32 index;",
         "float weight;", "u32 geometryFlags;", "R1Geometry *geometry;"]
OLD = "".join("    %s\n" % d for d in ORDER)
REPL = {}
rest = [d for d in ORDER if d != "u32 targetFlags;"]
for pos in range(len(rest) + 1):
    o = rest[:pos] + ["u32 targetFlags;"] + rest[pos:]
    if o == ORDER:
        continue
    REPL["tf%d" % pos] = [(OLD, "".join("    %s\n" % d for d in o))]
rest2 = [d for d in ORDER if d not in ("u32 targetFlags;", "R1DMorphAtomicData *atomicData;")]
for pos in range(len(rest2) + 1):
    o = ["R1DMorphAtomicData *atomicData;"] + rest2[:pos] + ["u32 targetFlags;"] + rest2[pos:]
    REPL["ad_tf%d" % pos] = [(OLD, "".join("    %s\n" % d for d in o))]
