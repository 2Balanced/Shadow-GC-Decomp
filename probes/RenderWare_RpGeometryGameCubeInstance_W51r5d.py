"""Wave 51 (R5): fn_8046C0D4 - the mesh loop and the flush in one inline taking the counter's start
and the size as parameters (retail colours mesh indices > offset > size copy > counter)."""
import itertools
SCORE = ["fn_8046C0D4"]
orig = open("src/RenderWare/RpGeometryGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = "#pragma opt_dead_assignments off\nRwResEntry *fn_8046C0D4("
OA = orig.index(A)
OB = orig.index("#pragma opt_dead_assignments reset", OA)
OF = orig[OA:OB]
LOOP0 = OF.index("    for (k = 0, offset = 0;")
LOOP1 = OF.index("    fn_80394F2C();\n")
LOOP = OF[LOOP0:LOOP1]
def body(mi):
    b = LOOP.replace("for (k = 0, offset = 0;", "for (offset = 0;").replace("&arrays", "arrays").replace("instSize", "size")
    if mi:
        b = b.replace("        GeometryIndices(geom, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices);\n",
                      "        meshIndices = ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices;\n        GeometryIndices(geom, indices, meshIndices);\n")
    return b
P = {"g": "RpGeometry *geom", "d": "RwGameCubeVtxDesc *desc", "a": "RwGameCubeArrays *arrays", "h": "RwGameCubeInstHeader *header",
     "l": "RwGameCubeDisplayList *lists", "i": "u16 **indices", "t": "u8 *data", "p": "u32 primitive", "k": "u32 k", "s": "s32 size"}
ARG = {"g": "geom", "d": "desc", "a": "&arrays", "h": "header", "l": "lists", "i": "indices", "t": "data", "p": "primitive", "k": "0", "s": "size"}
L = {"o": "    u32 offset;\n", "z": "    u32 listSize;\n", "m": "    u16 *meshIndices;\n"}
def v(params, locs):
    mi = "m" in locs
    inl = "static inline void GeometryMeshLists(%s) {\n%s\n%s}\n\n" % (", ".join(P[c] for c in params), "".join(L[c] for c in locs), body(mi))
    call = "    GeometryMeshLists(%s);\n" % ", ".join(ARG[c] for c in params)
    f = OF[:LOOP0] + call + OF[LOOP1:]
    f = f.replace("    u32 offset;\n", "").replace("    s32 instSize;\n", "").replace("    u32 k;\n", "").replace("    u32 listSize;\n", "")
    f = f.replace("    instSize = size;\n", "")
    return [(OF, inl + f)]
REPL = {}
for params in ("gdahlitpks", "gdahlitpsk", "gdahlitskp", "kgdahlitps", "sgdahlitpk"):
    for locs in ("oz", "zo", "ozm", "omz", "moz", "zom"):
        REPL[params + "_" + locs] = v(params, locs)
