"""Wave 54 (R2): fn_8046B79C, FillArrays' and FillIndices' local order (the format lookups' volatile
registers: retail reads the texture-set count before the format pointer)."""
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
FI = FA.replace("FillArrays(RpGeometry *geom, RwGameCubeVtxArray *vtx, RwGameCubeArrays *arrays)", "FillIndices(RpGeometry *geom, u16 **idx, u16 **indices)")
def fa(F, decls, test="    if (format == NULL) {\n        format = fn_80462E1C();\n    }\n"):
    return F[:F.index("{\n") + 2] + decls + "\n" + test
D = {"f": "    RwGameCubeGeomFormat *format = RWGAMECUBEGEOMFORMAT(geom);\n",
     "t": "    u8 numTexCoords = geom->numTexCoordSets;\n",
     "l": "    u32 flags = geom->flags;\n",
     "n": "    u32 n;\n", "i": "    u32 i;\n"}
NF = "    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {\n        fn_80462E1C();\n    }\n"
V = {"tlf": lambda F: fa(F, D["t"] + D["l"] + D["f"] + D["n"] + D["i"]),
     "tfl": lambda F: fa(F, D["t"] + D["f"] + D["l"] + D["n"] + D["i"]),
     "ltf": lambda F: fa(F, D["l"] + D["t"] + D["f"] + D["n"] + D["i"]),
     "ntl": lambda F: fa(F, D["t"] + D["l"] + D["n"] + D["i"], NF),
     "nlt": lambda F: fa(F, D["l"] + D["t"] + D["n"] + D["i"], NF),
     "ftl": lambda F: F}
REPL = {}
for a in V:
    for b in V:
        if a == "ftl" and b == "ftl": continue
        REPL[a + "_" + b] = [(FA, V[a](FA)), (FI, V[b](FI))]
