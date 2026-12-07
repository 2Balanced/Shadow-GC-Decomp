"""Wave 53 (R2): fn_8046CB94 in fn_8046B79C's wave-53 shape: the end sum under
opt_dead_assignments off, an s32 size copy before the allocation, and the mesh loop as an inline
taking the counter by value (offsets explicit, list cursor stepped)."""
SCORE = ["fn_8046CB94"]
orig = open("build/t/ws_orig.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
cur = open("src/RenderWare/RpWorldSectorGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = orig.index("/* fn_8046B79C for a world sector: the sector's display lists, indexed per attribute array,")
B = orig.index("/* Fills the world's scratch vertex descriptor for a sector drawn with its own arrays")
F = orig[A:B]
MO = "((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->numIndices"
MD = "*(void **)((u8 *)*meshData + moff)"
INLS = """static inline void SectorMeshLists(RpWorld *world, RpWorldSector *sector, RwGameCubeVtxDesc *desc, void ***meshData,
                                   u16 **indices, RwGameCubeDisplayList **lists, u8 **data, u32 primitive,
                                   u32 *listSize, s32 *numLists, s32 *numVertices, u32 k) {
@@L@@
    for (@@I@@; k < sector->mesh->numMeshes; k++) {
        if (world->flags & 1) {
            fn_8046D8C8(*(u16 **)%s, %s, numLists, numVertices, 1);
        } else {
            *numVertices = %s;
            *numLists = 1;
        }
        *listSize = fn_8046B094(desc, *numLists, *numVertices);
        fn_8046B0E0((void **)*lists, k, *listSize, *data);
        FillWorldIndices(world, sector, (u16 **)%s, indices);
        fn_8046E594(desc, *lists, indices, %s, world->flags & 1,
                    fn_8046ACBC(desc), 1, primitive, &sector->unk6C);
        *data += *listSize;
        offset += sizeof(RpMesh);
        moff += sizeof(void *);
        (*lists)++;
    }
}

""" % (MD, MO, MO, MD, MO)
L0 = F[F.index("    for (i = 0; i < sector->mesh->numMeshes; i++) {\n        s32 numLists;"):F.index("    fn_8046F208(")]
CALL = "    i = 0;\n    SectorMeshLists(world, sector, desc, &meshData, indices, &lists, &data, primitive, &listSize, &numLists, &numVertices, i);\n"
END = ("    data = (u8 *)(((u32)lists + listsSize + 31) & ~31);\n", "    end = (u32)lists + listsSize;\n    data = (u8 *)((end + 31) & ~31);\n")
DECL = ("    u32 i;\n\n", "    u32 i;\n    u32 end;\n    s32 instSize;\n\n")
CP = ("    entry = (RwResEntry *)RwMalloc(", "    instSize = size;\n    entry = (RwResEntry *)RwMalloc(")
FL = ("    DCFlushRange(header, size);\n", "    DCFlushRange(header, instSize);\n")
LI = ("    lists = (RwGameCubeDisplayList *)((u8 *)header + headerSize);\n", "    lists = (RwGameCubeDisplayList *)(instData + headerSize);\n")
def V(locs="    u32 offset;\n    u32 moff;\n", init="offset = 0, moff = 0", extra=()):
    f = F
    for a, b in (END, DECL, CP, FL, LI, (L0, CALL)) + tuple(extra):
        assert a in f, a
        f = f.replace(a, b, 1)
    f = f.replace("RwResEntry *fn_8046CB94(", "#pragma opt_dead_assignments off\nRwResEntry *fn_8046CB94(").rstrip("\n") + "\n#pragma opt_dead_assignments reset\n\n"
    inl = INLS.replace("@@L@@\n", locs).replace("@@I@@", init)
    return [(cur, orig[:A] + inl + f + orig[B:])]
REPL = {"xi_om": V()}

def V2(locs, nl="    s32 numLists;\n    s32 numVertices;\n", **kw):
    (o, f), = V(locs=nl + locs, **kw)
    f = f.replace("u32 *listSize, s32 *numLists, s32 *numVertices, u32 k) {", "u32 *listSize, u32 k) {")
    f = f.replace("&listSize, &numLists, &numVertices, i);", "&listSize, i);")
    a = f.index("static inline void SectorMeshLists("); b = f.index("/* fn_8046B79C for a world sector")
    g = f[a:b].replace("numLists, numVertices, 1)", "&numLists, &numVertices, 1)").replace("*numVertices", "numVertices").replace("*numLists", "numLists")
    return [(o, f[:a] + g + f[b:])]
REPL = {"l_om": V2("    u32 offset;\n    u32 moff;\n"), "l_om_vl": V2("    u32 offset;\n    u32 moff;\n", nl="    s32 numVertices;\n    s32 numLists;\n"),
        "l_om_end": V2("", nl="    u32 offset;\n    u32 moff;\n    s32 numLists;\n    s32 numVertices;\n")}
