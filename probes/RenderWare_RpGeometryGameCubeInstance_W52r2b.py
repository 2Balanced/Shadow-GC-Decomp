"""Wave 52 (R2): fn_8046B79C - the allocation, instance data and mesh loop as one inline whose
own locals are the counter and the size copy (fn_8046C0D4's lever); the free loop as an inline."""
SCORE = ["fn_8046B79C"]
orig = open("src/RenderWare/RpGeometryGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = orig.index("/* Instances a geometry into display lists that index each attribute array separately")
B = orig.index("/* The same for a geometry drawn with its own arrays")
def V(name, *pairs):
    f = open("build/t/%s.txt" % name).read()
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b, 1)
    return [(orig, orig[:A] + f + "\n" + orig[B:])]
REPL = {"v1": V("b79c_v1")}
S = "static inline void IndexedInstanceData("
REPL["ai"] = V("b79c_v1", (S, "#pragma always_inline on\n" + S), ("/* Frees the merged", "#pragma always_inline reset\n/* Frees the merged"))
REPL["ims"] = V("b79c_v1", (S, "#pragma inline_max_size(4096)\n" + S))
REPL["ims2"] = V("b79c_v1", (S, "#pragma inline_max_size 4096\n" + S))
REPL["idepth"] = V("b79c_v1", (S, "#pragma inline_depth(8)\n" + S))
IMS = (S, "#pragma inline_max_size(4096)\n" + S)
REPL = {"v2": V("b79c_v2", IMS), "v3": V("b79c_v3", IMS)}
Z = "    instSize = *size;\n    *entry = (RwResEntry *)RwMalloc(*size + sizeof(RwResEntry), 0x3050D);\n"
REPL.update({
 "a_after": V("b79c_v3", IMS, (Z, "    *entry = (RwResEntry *)RwMalloc(*size + sizeof(RwResEntry), 0x3050D);\n    instSize = *size;\n")),
 "c_u32": V("b79c_v3", IMS, ("    s32 instSize;\n", "    u32 instSize;\n")),
 "d_val": V("b79c_v3", IMS, ("u32 *size, u32 headerSize", "u32 size, u32 headerSize"), ("&size, headerSize", "size, headerSize")) ,
})

def fixval(r):
    (o, f), = r
    a = f.index("static inline void IndexedInstanceData("); b = f.index("/* Frees the merged", a)
    return [(o, f[:a] + f[a:b].replace("*size", "size") + f[b:])]
REPL["d_val"] = fixval(REPL["d_val"])
import random, itertools
IL = {"e": "    RwResEntry *entry;\n", "h": "    RwGameCubeInstHeader *header;\n", "i": "    u8 *instData;\n",
      "l": "    RwGameCubeDisplayList *lists;\n", "d": "    u8 *data;\n", "z": "    u32 listSize;\n",
      "k": "    u32 k;\n", "s": "    s32 instSize;\n", "o": "    u32 offset;\n"}
CL = {"L": "    u32 listsSize;\n", "A": "    RwGameCubeArrays arrays;\n", "V": "    void *vertexData;\n", "I": "    u32 i;\n",
      "M": "    void **meshData;\n", "N": "    s32 numLists;\n", "D": "    RwGameCubeVtxDesc *desc;\n", "E": "    RwResEntry *entry;\n",
      "X": "    u16 *indices[26];\n", "H": "    u32 headerSize;\n", "P": "    u32 primitive;\n", "S": "    u32 size;\n", "W": "    s32 numVertices;\n"}
CORDER = "LAVIMNDEXHPSW"
def V4(lo, co=CORDER, *pairs):
    f = open("build/t/b79c_v4.txt").read()
    f = f.replace("@@LOCALS@@\n", "".join(IL[c] for c in lo) + "\n").replace("@@CALLER@@\n", "".join(CL[c] for c in co) + "\n")
    f = f.replace("static inline RwResEntry *IndexedInstanceData(", "#pragma inline_max_size(4096)\nstatic inline RwResEntry *IndexedInstanceData(")
    for a, b in pairs:
        f = f.replace(a, b, 1)
    return [(orig, orig[:A] + f + "\n" + orig[B:])]
S = "static inline void IndexedInstanceData("
REPL = {"v4_" + o: V4(o) for o in ("ehildzkso", "kseh" + "ildzo", "ksoehildz")}
IL["m"] = "    u32 moff;\n"
IL["n"] = "    u32 end;\n"
DATA0 = "    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n"
DATAE = "    end = (u32)lists + listsSize;\n    data = (u8 *)((end + 31) & ~31);\n"
MD = [("(*meshData)[k]", "*(void **)((u8 *)*meshData + moff)"), ("(*meshData)[k]", "*(void **)((u8 *)*meshData + moff)"),
      ("k = 0, offset = 0;", "k = 0, offset = 0, moff = 0;"), ("        offset += sizeof(RpMesh);\n", "        offset += sizeof(RpMesh);\n        moff += sizeof(void *);\n")]
LK = [("fn_8046B0E0((void **)lists,", "fn_8046B0E0((void **)&lists[k],"), ("fn_8046E594(desc, lists,", "fn_8046E594(desc, &lists[k],"), ("        lists++;\n", "")]
DA = "#pragma opt_dead_assignments off\n"
def V5(lo, end=False, md=False, lk=False, pragma=False, co=CORDER):
    pairs = []
    if end: pairs.append((DATA0, DATAE))
    if md: pairs += MD
    if lk: pairs += LK
    r = V4(lo, co, *pairs)
    if pragma:
        (o, f), = r
        a = f.index("/* Instances a geometry into display lists that index each")
        b = f.index("/* The same for a geometry drawn with its own arrays")
        f = f[:a] + DA + f[a:b].rstrip("\n") + "\n#pragma opt_dead_assignments reset\n\n" + f[b:]
        r = [(o, f)]
    return r
REPL = {
 "e": V5("ksoehildz" + "n", end=True),
 "ep": V5("ksoehildz" + "n", end=True, pragma=True),
 "m": V5("ksomehildz", md=True),
 "l": V5("ksoehildz", lk=True),
 "emp": V5("ksomehildzn", end=True, md=True, pragma=True),
}
REPL = {}
for o in ("nizldksmohe", "izldksmohen", "zldksmoheni", "nzldksmohei", "izldksmohne", "nzlidksmohe"):
    REPL["o_" + o] = V5(o, end=True, md=True, pragma=True)
REPL = {}
random.seed(52)
for n in range(24):
    p = list("LIMNDHPSWE"); random.shuffle(p)
    co = "AVX" + "".join(p)
    REPL["c_" + co] = V5("ksomehildzn", end=True, md=True, pragma=True, co=co)
