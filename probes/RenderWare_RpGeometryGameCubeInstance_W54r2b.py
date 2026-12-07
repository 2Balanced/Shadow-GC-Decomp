"""Wave 54 (R2): fn_8046B79C, FillArrays' local order (the format lookup's volatile registers)."""
SCORE = ["fn_8046B79C"]
FA = """static inline void FillArrays(RpGeometry *geom, RwGameCubeVtxArray *vtx, RwGameCubeArrays *arrays) {
    RwGameCubeGeomFormat *format = RWGAMECUBEGEOMFORMAT(geom);
    u8 numTexCoords = geom->numTexCoordSets;
    u32 flags = geom->flags;
    u32 n;
    u32 i;

    if (format == NULL) {
        format = fn_80462E1C();
    }
"""
def fa(decls, test="    if (format == NULL) {\n        format = fn_80462E1C();\n    }\n"):
    return FA[:FA.index("{\n") + 2] + decls + "\n" + test
D = {"f": "    RwGameCubeGeomFormat *format = RWGAMECUBEGEOMFORMAT(geom);\n",
     "t": "    u8 numTexCoords = geom->numTexCoordSets;\n",
     "l": "    u32 flags = geom->flags;\n",
     "n": "    u32 n;\n", "i": "    u32 i;\n"}
REPL = {}
import itertools
for p in itertools.permutations("ftl"):
    s = "".join(p)
    if s == "ftl": continue
    REPL["o_" + s] = [(FA, fa("".join(D[c] for c in p) + D["n"] + D["i"]))]
REPL["nofmt"] = [(FA, fa(D["t"] + D["l"] + D["n"] + D["i"], "    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {\n        fn_80462E1C();\n    }\n"))]
REPL["nofmt_lt"] = [(FA, fa(D["l"] + D["t"] + D["n"] + D["i"], "    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {\n        fn_80462E1C();\n    }\n"))]
