SCORE = ["fn_8046C0D4"]
src = open("src/RenderWare/RpGeometryGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("    instSize = size;\n    instData = (u8 *)(entry + 1);")
b = src.index("    return entry;\n}\n#pragma opt_dead_assignments reset")
TAIL = src[a:b]
DECLS = """    u32 offset;
    s32 instSize;
    u32 k;
    u8 *data;
    RwGameCubeDisplayList *lists;
"""
DECLS2 = """    u8 *instData;
"""
DECLS3 = """    RwGameCubeInstHeader *header;
    u32 i;
    u32 listSize;
    u32 end;
"""
import itertools
names = {"o": "    u32 offset;\n", "s": "    s32 instSize;\n", "k": "    u32 k;\n", "d": "    u8 *data;\n",
         "l": "    RwGameCubeDisplayList *lists;\n", "i": "    u8 *instData;\n", "h": "    RwGameCubeInstHeader *header;\n",
         "z": "    u32 listSize;\n", "e": "    u32 end;\n"}
def inl(order, sig):
    return ("static inline void GeometryInstanceLists(%s) {\n" % sig + "".join(names[c] for c in order) + "\n" + TAIL + "}\n\n#pragma opt_dead_assignments off\nRwResEntry *fn_8046C0D4(")
A = "#pragma opt_dead_assignments off\nRwResEntry *fn_8046C0D4("
SIG = "RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeArrays *arrays, u16 **indices, RwResEntry *entry, u32 size, u32 headerSize, u32 listsSize, u32 primitive"
CALL = "    GeometryInstanceLists(geom, desc, &arrays, indices, entry, size, headerSize, listsSize, primitive);\n"
FA = src.index(A)
FB = src.index("#pragma opt_dead_assignments reset", FA)
F = src[FA:FB]
def v(order, sig=SIG, call=CALL):
    t = TAIL.replace("&arrays", "arrays")
    f = F.replace(TAIL, call).replace(DECLS, "").replace(DECLS2, "").replace(DECLS3, "    u32 i;\n")
    f = inl(order, sig).replace(TAIL, t)[:-len(A)] + f
    return [(F, f)]
REPL = {}
import random
random.seed(5)
base = "osikdlhze"
REPL["b0"] = v(base)
REPL["b1"] = v("ikoszdlhe")
for n in range(40):
    p = list(base); random.shuffle(p); REPL["r" + "".join(p)] = v("".join(p))
