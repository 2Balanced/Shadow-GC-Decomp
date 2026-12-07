"""Wave 53 (R2): fn_8046B79C - the allocation, instance data and mesh loop as one inline
(build/t/b79c_t.txt), locals and caller declarations permuted."""
SCORE = ["fn_8046B79C"]
orig = open("src/RenderWare/RpGeometryGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = orig.index("/* Instances a geometry into display lists that index each attribute array separately")
B = orig.index("/* The same for a geometry drawn with its own arrays")
IL = {"k": "    u32 k;\n", "s": "    s32 instSize;\n", "o": "    u32 offset;\n", "m": "    u32 moff;\n"}
CL = {"L": "    u32 listsSize;\n", "A": "    RwGameCubeArrays arrays;\n", "V": "    void *vertexData;\n", "I": "    u32 i;\n",
      "M": "    void **meshData;\n", "N": "    s32 numLists;\n", "D": "    RwGameCubeVtxDesc *desc;\n", "E": "    RwResEntry *entry;\n",
      "X": "    u16 *indices[26];\n", "H": "    u32 headerSize;\n", "P": "    u32 primitive;\n", "S": "    u32 size;\n",
      "W": "    s32 numVertices;\n", "h": "    RwGameCubeInstHeader *header;\n", "i": "    u8 *instData;\n",
      "l": "    RwGameCubeDisplayList *lists;\n", "d": "    u8 *data;\n", "z": "    u32 listSize;\n", "n": "    u32 end;\n"}
CORDER = "LAVIMNzDhEXidHPlSWn"
def V(lo="ksom", co=CORDER, pairs=()):
    f = open("build/t/b79c_t.txt").read()
    f = f.replace("@@LOCALS@@\n", "".join(IL[c] for c in lo) + "\n").replace("@@CALLER@@\n", "".join(CL[c] for c in co) + "\n")
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b, 1)
    return [(orig, orig[:A] + f + orig[B:])]
REPL = {"base": V()}
# the size copy as a by-value parameter of the inline (an inline's parameter keeps its copy)
P0 = ("    instSize = *size;\n", "")
def PV(ty, pos, lo="kom", co=CORDER):
    sig_end = "s32 *numLists, s32 *numVertices) {"
    call_end = "&numLists,\n                        &numVertices);"
    if pos == "end":
        pr = [(sig_end, "s32 *numLists, s32 *numVertices, %s instSize) {" % ty), (call_end, "&numLists,\n                        &numVertices, size);")]
    elif pos == "first":
        pr = [("IndexedInstanceData(RpGeometry *geom,", "IndexedInstanceData(%s instSize, RpGeometry *geom," % ty), ("IndexedInstanceData(geom,", "IndexedInstanceData(size, geom,")]
    elif pos == "size":
        pr = [("u32 *size,\n", "u32 *size, %s instSize,\n" % ty), ("&end, &size,", "&end, &size, size,")]
    return V(lo, co, [P0] + pr)
REPL = {"p_s_end": PV("s32", "end"), "p_u_end": PV("u32", "end"), "p_s_first": PV("s32", "first"), "p_s_size": PV("s32", "size"), "p_u_size": PV("u32", "size")}
REPL = {}
for co in ("LAVIMNzEhDXidHPlSWn", "LAVIMNzhEDXidHPlSWn", "EhDLAVIMNzXidHPlSWn", "LAVIMNzXidHPlSWnEhD", "LAVIMNzEhXidHPlSWnD"):
    REPL["c_" + co] = PV("s32", "end", co=co)
