"""Wave 47 (r2, round 2): fn_80444E7C - top declaration orders sampled (retail colours data, instance,
numVertices, then targetFlags)."""
import itertools, random
SCORE = ["fn_80444E7C"]
OLD = """    u32 targetFlags;
    R1Atomic *atomic = object;
    u32 i;
    R1DMorphGeometryData *data;
    R1GxInstance *instance;
    u32 numVertices;
    u32 index;
    float weight;
    u32 geometryFlags;
    R1Geometry *geometry;
    register u32 gqr;
"""
D = {"t": "    u32 targetFlags;\n", "a": "    R1Atomic *atomic = object;\n", "i": "    u32 i;\n", "d": "    R1DMorphGeometryData *data;\n",
     "s": "    R1GxInstance *instance;\n", "n": "    u32 numVertices;\n", "x": "    u32 index;\n", "w": "    float weight;\n",
     "f": "    u32 geometryFlags;\n", "g": "    R1Geometry *geometry;\n", "q": "    register u32 gqr;\n"}
random.seed(47)
REPL = {}
keys = "taidsnxwfgq"
seen = set()
while len(REPL) < 600:
    p = list(keys); random.shuffle(p); p = "".join(p)
    if p in seen: continue
    seen.add(p)
    REPL[p] = [(OLD, "".join(D[c] for c in p))]
REPL["base"] = []
