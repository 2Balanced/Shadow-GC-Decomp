"""Wave 51 (R5): fn_8046C0D4 - colsim replay: retail = mesh indices numbered above the offset and
the counter right below instSize (a caller local declared after it); the copied zero then comes
from the counter passed by value into the inline loop as its starting value."""
SCORE = ["fn_8046C0D4"]
orig = open("src/RenderWare/RpGeometryGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = "#pragma opt_dead_assignments off\nRwResEntry *fn_8046C0D4("
OA = orig.index(A)
OB = orig.index("#pragma opt_dead_assignments reset", OA)
OF = orig[OA:OB]
L0 = OF.index("    for (k = 0, offset = 0;")
L1 = OF.index("    fn_8046F208(")
LOOP = OF[L0:L1]
BODYP = """    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {
        *listSize = fn_8046B094(desc, 1, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices);
        fn_8046B0E0((void **)*lists, k, *listSize, *data);
        GeometryIndices(geom, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices);
        fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices, 0, fn_8046ACBC(desc), 1,
                    primitive, NULL);
        *data += *listSize;
        offset += sizeof(RpMesh);
        (*lists)++;
    }
"""
def body(mi):
    b = BODYP.replace("for (k = 0, offset = 0;", "for (offset = 0;")
    if mi:
        b = b.replace("        GeometryIndices(geom, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices);\n",
                      "        meshIndices = ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices;\n        GeometryIndices(geom, indices, meshIndices);\n")
    return b
def v(mi, kpos, locs):
    sig = "RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeDisplayList **lists, u16 **indices, u8 **data, u32 primitive, u32 *listSize"
    args = "geom, desc, &lists, indices, &data, primitive, &listSize"
    if kpos == "end":
        sig += ", u32 k"; args += ", k"
    else:
        sig = "u32 k, " + sig; args = "k, " + args
    inl = "static inline void GeometryMeshLists(%s) {\n%s\n%s}\n\n" % (sig, locs, body(mi))
    f = OF[:L0] + "    k = 0;\n    GeometryMeshLists(%s);\n" % args + OF[L1:]
    f = f.replace("    u32 offset;\n", "")
    f = f.replace("    s32 instSize;\n    u32 k;\n", "    s32 instSize;\n    u32 k;\n")
    return [(OF, inl + f)]
REPL = {}
for mi in (0, 1):
    for kpos in ("end", "start"):
        for lk, locs in (("o", "    u32 offset;\n"), ("om", "    u32 offset;\n    u16 *meshIndices;\n"), ("mo", "    u16 *meshIndices;\n    u32 offset;\n")):
            if ("m" in lk) != bool(mi):
                continue
            REPL["%d_%s_%s" % (mi, kpos, lk)] = v(mi, kpos, locs)
BASEF = v(1, "end", "    u32 offset;\n    u16 *meshIndices;\n")[0][1]
REPL = {"base_e": [(OF, BASEF)]}
for var, typ in (("i", "u32"), ("i", "s32"), ("end", "u32"), ("end", "s32")):
    f = BASEF.replace("    s32 instSize;\n", "")
    f = f.replace("    instSize = size;\n", "    %s = size;\n" % var).replace("DCFlushRange(header, instSize)", "DCFlushRange(header, %s)" % var)
    f = f.replace("    u32 %s;\n" % var, "    %s %s;\n" % (typ, var), 1) if "RwResEntry *fn_8046C0D4" in f else f
    REPL["web_%s_%s" % (var, typ)] = [(OF, f)]
