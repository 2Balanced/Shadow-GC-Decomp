/* RenderWare world plugin, GameCube: instancing a world sector into display lists,
 * 0x8046C4D0..0x8046D8C8. The twin of RpGeometryGameCubeInstance.c for the sectors of a world,
 * whose format is the world's (plugin data at lbl_805F1524): fn_8046C4D0 merges a sector's
 * attribute arrays, fn_8046C94C and fn_8046D2B8 fill the file's scratch vertex descriptor (.bss
 * 0x805E18C0), fn_8046CB94 and fn_8046D4C8 build the instance. Positions are quantised from the
 * sector's offset (+0x6C). Names are inferred from behaviour.
 *
 * Source file: its own scratch descriptor; the small list-size functions are called out of
 * line as in the geometry file. The strip counter fn_8046D8C8 that follows it, which both
 * instancing files and the skin plugin call, is a unit of its own since wave 58
 * (RpWorldGameCubeStripCount.c; it may be this file's end). Old units Game/RwCpp32
 * (end) and RwCpp33 (first part).
 *
 * Built as C with CodeWarrior GC 1.3.2, -O4,p, no stmw/lmw (cflags_rw_132).
 * Matching: every function (wave 56); fn_8046C4D0 takes the sector as a typed parameter. The
 * history of fn_8046CB94 and fn_8046D4C8 follows.
 * Wave 43: `#pragma opt_lifetimes off` around fn_8046D4C8 takes it from 125 to 118 rows (not
 * kept); the other scoped optimizer pragmas change neither function for the better
 * (probes/RenderWare_W43_pragmas.py).
 * Wave 44: fn_8046D4C8 (5 rows left of 256) takes the shape found for its twin fn_8046C0D4 in
 * RpGeometryGameCubeInstance.c (inline SectorArrays and SectorIndices, a counter of its own and
 * an explicit mesh offset in the second loop, the list records walked by pointer) and its own
 * declaration order, found by an order search; the same two differences are left (lists +
 * listsSize before the 31, the mesh offset started as a copy of the counter). fn_8046CB94 is as
 * it was.
 * Wave 49 (r2): fn_8046D4C8 takes its twin's `end` variable and `#pragma opt_dead_assignments off`
 * (end declared first): the sum is retail's; left are the mesh offset's copied zero and the
 * hoisted &sector->unk6C scheduled ahead of the sum (probes/RenderWare_RpWorldSectorGameCubeInstance_W49r2.py).
 * Wave 51 (R5): the mesh loop as an inline function gives the copied zero and every instruction of
 * retail, with the same three-to-four register residue as the twin's fn_8046C0D4 (see
 * RpGeometryGameCubeInstance.c; probes/RenderWare_RpWorldSectorGameCubeInstance_W51r5.py).
 * Wave 52 (R2): fn_8046D4C8 matches with its twin's tail inline (SectorInstanceData: counter, size
 * copy, mesh offset, mesh indices as its own locals; probes/RenderWare_RpWorldSectorGameCubeInstance_W52r2.py).
 * fn_8046CB94 is left, as its twin fn_8046B79C.
 * Wave 53 (R2): fn_8046CB94 takes its twin's wave 53 shape (SectorMeshLists inline, which must own
 * numVertices/numLists to keep retail's 432-byte frame): 457/457 instructions, 65 rows (was 79);
 * left are colouring (50 of 182 nodes; retail gives world and sector r30/r31), FillWorldIndices'
 * unrolled-loop scheduling and fn_8046E594's arguments
 * (probes/RenderWare_RpWorldSectorGameCubeInstance_W53r2.py, variant l_om_vl).
 * Wave 54 (R2): fn_8046CB94 takes its twin's wave 54 changes (the vertex size in a block local, the
 * texture-set count read first and no format pointer kept in FillWorldArrays/FillWorldIndices):
 * 173 -> 168 rows. The mesh+offset sum now lands in r5 as retail's, but retail places the clrlwi
 * before the indices' addi; FillWorldIndices' unrolled loop and the saved registers are as before
 * (probes/RenderWare_RpWorldSectorGameCubeInstance_W54r2a.py).
 * Wave 55 (R2, build/t-style pass analysis of the alloctrace graph): retail colours the sector and
 * the world first (r31/r30), alone in the last simplify pass, then in one pass the mesh offset,
 * the block offset, the counter, data, lists, entry, header, desc, primitive and listSize
 * (r29..r20), i.e. in descending index. The three loop values must be numbered above the declared
 * locals and below FillWorldIndices' locals, which is where a caller variable's later web goes:
 * SectorMeshLists takes the counter (`i`) and both offsets (`headerSize`, `size`, dead by then)
 * by pointer, which keeps the copied zero and retail's step order; the declarations put data,
 * lists, entry, header, desc, primitive and listSize first. 168 -> 100 rows, 20 -> 9 saved
 * registers wrong: left is the low group (instSize, i, size, instData, listsSize, headerSize,
 * the hoisted &sector->unk6C and FillWorldIndices' index pointer and count), which needs instSize
 * pushed before the first r16 node although it lives across the mesh loop (its degree at pass 3
 * is 32; four fewer neighbours would do it, but each coalesced copy taken away also breaks the
 * top group's pass), and the 8 scheduling rows of FillWorldIndices' unrolled loop, which may
 * follow the registers.
 * Wave 56 (R2): fn_8046CB94 matches, so the file does. The graph does get stuck: GC 1.3.2's real
 * spill costs (loop-weighted: the size copy instSize 3, the strip flag 17, the mesh loop's values
 * in the hundreds) make retail push instSize by cost at degree 34, after which it takes r15; the
 * three levers that give that pass structure are (1) a copy of the descriptor for the mesh loop
 * (`vdesc = desc`, a void * declared between end and instSize): one more real node among the
 * caller's locals, (2) FillWorldIndices declaring flags before the texture-set count (still read
 * in retail's order), and (3) the declarations ending headerSize, i, size, listsSize, instData,
 * end, vdesc, instSize. The last two rows were the strip flag's clrlwi scheduled against the
 * indices' addi: `(world->flags & 1) != 0` as fn_8046E594's argument
 * (probes/RenderWare_RpWorldSectorGameCubeInstance_W56r2a-d.py; tools/alloctrace.py costs,
 * colsim replay with build/t-style order searches).
 */
#include <dolphin/types.h>
#include "Game/rw/r4.h"

/* The scratch vertex descriptor of a world sector's instance. */
static RwGameCubeVtxDesc worldSectorVtxDesc;

/* An array of 255 entries or more needs 16-bit indices (0xFF is not used as a byte index).
 * The enumerators keep the choice a branch, as in retail. */
#define INDEX_TYPE(num) (((num) >= 0xFF) ? GX_INDEX16 : GX_INDEX8)

/* fn_8046B110 for a world sector: the sector's arrays (its packed normals get their pad byte
 * cleared first), merged by the index optimiser, and one index block per mesh. */
s32 fn_8046C4D0(RpWorld *world, RpWorldSector *sector, void **vertexData, void ***meshData) {
    RwGameCubeVtxStream streams[16];
    s32 i;
    u32 total;
    u32 size;
    void *table;
    u16 **indices;
    s32 numStreams;
    s32 numMeshes;

    if (RWGAMECUBEWORLDFORMAT(world) == NULL) {
        fn_80462E1C();
    }

    numStreams = 0;
    streams[numStreams].data = sector->vertices;
    streams[numStreams].type = 8;
    streams[numStreams].link = -1;
    numStreams++;
    if (world->flags & 0x10) {
        for (i = 0; i < sector->numVertices; i++) {
            sector->normals[i].pad = 0;
        }
        streams[numStreams].data = sector->normals;
        streams[numStreams].type = 4;
        streams[numStreams].link = -1;
        numStreams++;
    }
    if (world->flags & 8) {
        streams[numStreams].data = sector->preLitLum;
        streams[numStreams].type = 4;
        streams[numStreams].link = -1;
        numStreams++;
    }
    if (world->flags & 0x84) {
        for (i = 0; i < world->numTexCoordSets; i++) {
            streams[numStreams].data = sector->texCoords[i];
            streams[numStreams].type = 7;
            streams[numStreams].link = -1;
            numStreams++;
        }
    }

    total = numStreams;
    table = fn_80466194(streams, total, sector->numVertices);
    if (table == NULL) {
        return 0;
    }
    *vertexData = fn_80465ED4(table, streams, numStreams, sector->numVertices);
    if (*vertexData == NULL) {
        RwFree(table);
        return 0;
    }

    numMeshes = sector->mesh->numMeshes;
    size = numMeshes * 4;
    indices = (u16 **)RwMalloc(numStreams * size, 0x1050D);
    if (indices == NULL) {
        RwFree(*vertexData);
        RwFree(table);
        return 0;
    }
    memset(indices, 0, numStreams * size);
    for (i = 0; i < numMeshes; i++) {
        RpMesh *mesh = &RPMESHES(sector->mesh)[i];
        s32 j;
        for (j = 0; j < numStreams; j++) {
            indices[i * numStreams + j] = mesh->indices;
        }
    }

    *meshData = (void **)RwMalloc(size, 0x1050D);
    if (*meshData == NULL) {
        RwFree(indices);
        RwFree(*vertexData);
        RwFree(table);
        return 0;
    }
    for (i = 0; i < numMeshes; i++) {
        (*meshData)[i] = fn_80465CDC(table, &indices[i * numStreams], total,
                                     RPMESHES(sector->mesh)[i].numIndices);
        if ((*meshData)[i] == NULL) {
            while (--i > 0) {
                RwFree((*meshData)[i]);
            }
            return 0;
        }
    }
    RwFree(indices);
    RwFree(table);
    return 1;
}

/* The world's version of fn_8046B554 (it has its own scratch descriptor, worldSectorVtxDesc). */
RwGameCubeVtxDesc *fn_8046C94C(RpWorld *world, RwGameCubeVtxArray *arrays) {
    RwGameCubeGeomFormat *format = RWGAMECUBEWORLDFORMAT(world);
    s32 numArrays;
    s32 i;

    if (format == NULL) {
        format = fn_80462E1C();
    }
    fn_8046FC1C(&worldSectorVtxDesc);
    fn_8046FC48(&worldSectorVtxDesc, 0);
    numArrays = 0;

    fn_8046FC50(&worldSectorVtxDesc, GX_VA_POS, 1, format->posType, format->posFrac);
    fn_8046FF34(&worldSectorVtxDesc, GX_VA_POS, INDEX_TYPE(arrays[numArrays].num));
    numArrays++;
    if (world->flags & 0x10) {
        if (format->nbt) {
            fn_8046FC50(&worldSectorVtxDesc, GX_VA_NBT, 1, format->nrmType, 0);
            fn_8046FF34(&worldSectorVtxDesc, GX_VA_NBT, INDEX_TYPE(arrays[numArrays].num));
        } else {
            fn_8046FC50(&worldSectorVtxDesc, GX_VA_NRM, 0, format->nrmType, 0);
            fn_8046FF34(&worldSectorVtxDesc, GX_VA_NRM, INDEX_TYPE(arrays[numArrays].num));
        }
        numArrays++;
    }
    if (world->flags & 8) {
        fn_8046FC50(&worldSectorVtxDesc, GX_VA_CLR0, format->clrType > 2, format->clrType, 0);
        fn_8046FF34(&worldSectorVtxDesc, GX_VA_CLR0, INDEX_TYPE(arrays[numArrays].num));
        numArrays++;
    }
    if (world->flags & 0x84) {
        for (i = 0; i < world->numTexCoordSets; i++) {
            fn_8046FC50(&worldSectorVtxDesc, GX_VA_TEX0 + i, 1, format->texType[i], format->texFrac[i]);
            fn_8046FF34(&worldSectorVtxDesc, GX_VA_TEX0 + i, INDEX_TYPE(arrays[numArrays].num));
            numArrays++;
        }
    }
    fn_8047046C(&worldSectorVtxDesc, numArrays);
    return &worldSectorVtxDesc;
}

/* The attribute arrays of an indexed instance: the merged arrays of fn_8046C4D0, one per
 * attribute the geometry has, in the order fn_8046C94C declares them. */
static inline void FillWorldArrays(RpWorld *world, RpWorldSector *sector, RwGameCubeVtxArray *vtx, RwGameCubeArrays *arrays) {
    u8 numTexCoords = world->numTexCoordSets;
    u32 flags = world->flags;
    u32 n;
    u32 i;

    if (RWGAMECUBEWORLDFORMAT(world) == NULL) {
        fn_80462E1C();
    }
    n = 0;
    arrays->num[GX_VA_POS] = vtx[n].num;
    arrays->data[GX_VA_POS] = vtx[n].data;
    n++;
    if (flags & 0x10) {
        arrays->num[GX_VA_NRM] = vtx[n].num;
        arrays->data[GX_VA_NRM] = vtx[n].data;
        n++;
    }
    if (flags & 8) {
        arrays->num[GX_VA_CLR0] = vtx[n].num;
        arrays->data[GX_VA_CLR0] = vtx[n].data;
        n++;
    }
    if (flags & 0x84) {
        for (i = 0; i < numTexCoords; i++) {
            arrays->num[GX_VA_TEX0 + i] = vtx[n].num;
            arrays->data[GX_VA_TEX0 + i] = vtx[n].data;
            n++;
        }
    }
}

/* The index arrays of one mesh of an indexed instance (one per attribute array). */
static inline void FillWorldIndices(RpWorld *world, RpWorldSector *sector, u16 **idx, u16 **indices) {
    u32 flags;
    u8 numTexCoords;
    u32 n;
    u32 i;

    numTexCoords = world->numTexCoordSets;
    flags = world->flags;

    if (RWGAMECUBEWORLDFORMAT(world) == NULL) {
        fn_80462E1C();
    }
    n = 0;
    indices[GX_VA_POS] = idx[n];
    n++;
    if (flags & 0x10) {
        indices[GX_VA_NRM] = idx[n];
        n++;
    }
    if (flags & 8) {
        indices[GX_VA_CLR0] = idx[n];
        n++;
    }
    if (flags & 0x84) {
        for (i = 0; i < numTexCoords; i++) {
            indices[GX_VA_TEX0 + i] = idx[n];
            n++;
        }
    }
}

/* Whether a sector's prelight colours are all opaque, into bit 0 of the instance's flags:
 * the native format says so when there is one, else the colours are searched. */
#define SET_ALPHA_FLAG(header, world, sector)                                                     \
    if ((world)->flags & 8) {                                                             \
        RwGameCubeGeomFormat *format = RWGAMECUBEWORLDFORMAT(world);                       \
        if (format == NULL) {                                                            \
            s32 v;                                                                       \
            (header)->flags &= ~1;                                                       \
            for (v = 0; v < (sector)->numVertices; v++) {                                  \
                if ((sector)->preLitLum[v].alpha < 0xFF) {                                 \
                    (header)->flags |= 1;                                                \
                    break;                                                               \
                }                                                                        \
            }                                                                            \
        } else if (format->clrType > 2) {                                                \
            (header)->flags |= 1;                                                        \
        } else {                                                                         \
            (header)->flags &= ~1;                                                       \
        }                                                                                \
    }

/* The display lists of the sector's meshes. The counter and the two byte offsets (into the mesh
 * array and into the index blocks) are the caller's variables, reached through pointers: the
 * counter is its `i`, the offsets reuse `headerSize` and `size`, whose earlier values are dead by
 * then. A variable's later web is numbered with the back end's temporaries, above the declared
 * locals, which is where retail's colouring puts these three (wave 55). */
static inline void SectorMeshLists(RpWorld *world, RpWorldSector *sector, RwGameCubeVtxDesc *desc, void ***meshData,
                                   u16 **indices, RwGameCubeDisplayList **lists, u8 **data, u32 primitive,
                                   u32 *listSize, u32 *k, u32 *offset, u32 *moff) {
    s32 numVertices;
    s32 numLists;
    for (*offset = 0, *moff = 0; *k < sector->mesh->numMeshes; (*k)++) {
        if (world->flags & 1) {
            fn_8046D8C8(*(u16 **)*(void **)((u8 *)*meshData + *moff), ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + *offset))->numIndices, &numLists, &numVertices, 1);
        } else {
            numVertices = ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + *offset))->numIndices;
            numLists = 1;
        }
        *listSize = fn_8046B094(desc, numLists, numVertices);
        fn_8046B0E0((void **)*lists, *k, *listSize, *data);
        FillWorldIndices(world, sector, (u16 **)*(void **)((u8 *)*meshData + *moff), indices);
        {
            /* the vertex size in a local of its own: retail's argument scheduling */
            u32 vertexSize = fn_8046ACBC(desc);
            fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + *offset))->numIndices,
                        (world->flags & 1) != 0, vertexSize, 1, primitive, &sector->unk6C);
        }
        *data += *listSize;
        *offset += sizeof(RpMesh);
        *moff += sizeof(void *);
        (*lists)++;
    }
}

/* fn_8046B79C for a world sector: the sector's display lists, indexed per attribute array,
 * in a resource entry of the sector (its repEntry). */
#pragma opt_dead_assignments off
RwResEntry *fn_8046CB94(RpWorld *world, RpWorldSector *sector) {
    u8 *data;
    RwGameCubeDisplayList *lists;
    RwResEntry *entry;
    RwGameCubeInstHeader *header;
    RwGameCubeVtxDesc *desc;
    u32 primitive;
    u32 listSize;
    RwGameCubeArrays arrays;
    u16 *indices[26];
    void *vertexData;
    void **meshData;
    s32 numLists;
    s32 numVertices;
    u32 headerSize;
    u32 i;
    u32 size;
    u32 listsSize;
    u8 *instData;
    u32 end;
    void *vdesc;
    s32 instSize;

    fn_8046C4D0(world, sector, &vertexData, &meshData);
    desc = fn_8046C94C(world, (RwGameCubeVtxArray *)vertexData);
    FillWorldArrays(world, sector, (RwGameCubeVtxArray *)vertexData, &arrays);

    headerSize = fn_8046EE8C(desc);
    listsSize = sector->mesh->numMeshes * 8;
    size = headerSize + listsSize;
    size += 31;
    primitive = (world->flags & 1) ? 0x98 : 0x90;
    for (i = 0; i < sector->mesh->numMeshes; i++) {
        if (world->flags & 1) {
            fn_8046D8C8(*(u16 **)meshData[i], RPMESHES(sector->mesh)[i].numIndices, &numLists,
                        &numVertices, 1);
            size += fn_8046B094(desc, numLists, numVertices);
        } else {
            size += fn_8046B094(desc, 1, RPMESHES(sector->mesh)[i].numIndices);
        }
    }
    size += fn_8046EEA0(desc, &arrays);

    instSize = size;
    entry = (RwResEntry *)RwMalloc(size + sizeof(RwResEntry), 0x3050D);
    entry->link.next = NULL;
    entry->link.prev = NULL;
    entry->owner = sector;
    entry->size = size;
    entry->ownerRef = &sector->repEntry;
    entry->destroyNotify = fn_8046288C;
    sector->repEntry = entry;

    instData = (u8 *)(entry + 1);
    memset(instData, 0, size);
    header = (RwGameCubeInstHeader *)instData;
    header->serial = lbl_805F1678;
    header->meshSerial = sector->mesh->serialNum;
    header->flags = 0;
    SET_ALPHA_FLAG(header, world, sector);

    lists = (RwGameCubeDisplayList *)(instData + headerSize);
    end = (u32)lists + listsSize;
    data = (u8 *)((end + 31) & ~31);
    i = 0;
    vdesc = desc;
    SectorMeshLists(world, sector, vdesc, &meshData, indices, &lists, &data, primitive, &listSize, &i, &headerSize, &size); /* counter, mesh offset, block offset */
    fn_8046F208(desc, header, &arrays, data);
    fn_8046F6CC(desc, header, &arrays, 1, &sector->unk6C);
    DCFlushRange(header, instSize);
    fn_80394F2C();

    for (i = 0; i < sector->mesh->numMeshes; i++) {
        RwFree(meshData[i]);
    }
    RwFree(meshData);
    RwFree(vertexData);
    return entry;
}
#pragma opt_dead_assignments reset

/* Fills the world's scratch vertex descriptor for a sector drawn with its own arrays: one
 * index, of the size the vertex count needs, addresses every attribute. */
RwGameCubeVtxDesc *fn_8046D2B8(RpWorld *world, RpWorldSector *sector) {
    RwGameCubeGeomFormat *format = RWGAMECUBEWORLDFORMAT(world);
    u32 numVertices = sector->numVertices;
    s32 numArrays;
    s32 i;

    if (format == NULL) {
        format = fn_80462E1C();
    }
    fn_8046FC1C(&worldSectorVtxDesc);
    fn_8046FC48(&worldSectorVtxDesc, 0);
    numArrays = 0;

    fn_8046FC50(&worldSectorVtxDesc, GX_VA_POS, 1, format->posType, format->posFrac);
    fn_8046FF34(&worldSectorVtxDesc, GX_VA_POS, INDEX_TYPE(numVertices));
    numArrays++;
    if (world->flags & 0x10) {
        if (format->nbt) {
            fn_8046FC50(&worldSectorVtxDesc, GX_VA_NBT, 1, format->nrmType, 0);
            fn_8046FF34(&worldSectorVtxDesc, GX_VA_NBT, INDEX_TYPE(numVertices));
        } else {
            fn_8046FC50(&worldSectorVtxDesc, GX_VA_NRM, 0, format->nrmType, 0);
            fn_8046FF34(&worldSectorVtxDesc, GX_VA_NRM, INDEX_TYPE(numVertices));
        }
        numArrays++;
    }
    if (world->flags & 8) {
        fn_8046FC50(&worldSectorVtxDesc, GX_VA_CLR0, format->clrType > 2, format->clrType, 0);
        fn_8046FF34(&worldSectorVtxDesc, GX_VA_CLR0, INDEX_TYPE(numVertices));
        numArrays++;
    }
    if (world->flags & 0x84) {
        for (i = 0; i < world->numTexCoordSets; i++) {
            fn_8046FC50(&worldSectorVtxDesc, GX_VA_TEX0 + i, 1, format->texType[i], format->texFrac[i]);
            fn_8046FF34(&worldSectorVtxDesc, GX_VA_TEX0 + i, INDEX_TYPE(numVertices));
            numArrays++;
        }
    }
    fn_8047046C(&worldSectorVtxDesc, numArrays);
    return &worldSectorVtxDesc;
}

/* fn_8046C0D4 for a world sector drawn with its own arrays. */
/* The attribute arrays of a world sector, by GX attribute. */
static inline void SectorArrays(RpWorld *world, RpWorldSector *sector, RwGameCubeArrays *arrays) {
    s32 j;

    if (RWGAMECUBEWORLDFORMAT(world) == NULL) {
        fn_80462E1C();
    }
    arrays->num[GX_VA_POS] = sector->numVertices;
    arrays->data[GX_VA_POS] = sector->vertices;
    if (world->flags & 0x10) {
        arrays->num[GX_VA_NRM] = sector->numVertices;
        arrays->data[GX_VA_NRM] = sector->normals;
    }
    if (world->flags & 8) {
        arrays->num[GX_VA_CLR0] = sector->numVertices;
        arrays->data[GX_VA_CLR0] = sector->preLitLum;
    }
    if (world->flags & 0x84) {
        for (j = 0; j < world->numTexCoordSets; j++) {
            arrays->num[GX_VA_TEX0 + j] = sector->numVertices;
            arrays->data[GX_VA_TEX0 + j] = sector->texCoords[j];
        }
    }
}

/* One index list for every attribute array a world has. */
static inline void SectorIndices(RpWorld *world, u16 **indices, u16 *meshIndices) {
    s32 j;

    if (RWGAMECUBEWORLDFORMAT(world) == NULL) {
        fn_80462E1C();
    }
    indices[GX_VA_POS] = meshIndices;
    if (world->flags & 0x10) {
        indices[GX_VA_NRM] = meshIndices;
    }
    if (world->flags & 8) {
        indices[GX_VA_CLR0] = meshIndices;
    }
    if (world->flags & 0x84) {
        for (j = 0; j < world->numTexCoordSets; j++) {
            indices[GX_VA_TEX0 + j] = meshIndices;
        }
    }
}

/* Writes the instance data of a world sector into `entry`: the header, one display list per mesh
 * after the list records, then the vertex arrays, and flushes it. The caller's working values
 * are reached through pointers. */
static inline void SectorInstanceData(RpWorld *world, RpWorldSector *sector, RwGameCubeVtxDesc *desc,
                                      RwGameCubeArrays *arrays, u16 **indices, RwResEntry *entry,
                                      u8 **instData, RwGameCubeInstHeader **header,
                                      RwGameCubeDisplayList **lists, u8 **data, u32 *end, u32 *size,
                                      u32 headerSize, u32 listsSize, u32 primitive, u32 *listSize) {
    u32 k;
    s32 instSize;
    u32 offset;
    u16 *meshIndices;

    instSize = *size;
    *instData = (u8 *)(entry + 1);
    memset(*instData, 0, *size);
    *header = (RwGameCubeInstHeader *)*instData;
    (*header)->serial = lbl_805F1678;
    (*header)->meshSerial = sector->mesh->serialNum;
    (*header)->flags = 0;
    SET_ALPHA_FLAG(*header, world, sector);

    *lists = (RwGameCubeDisplayList *)(*instData + headerSize);
    *end = (u32)*lists + listsSize;
    *data = (u8 *)((*end + 31) & ~31);
    for (k = 0, offset = 0; k < sector->mesh->numMeshes; k++) {
        *listSize = fn_8046B094(desc, 1, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->numIndices);
        fn_8046B0E0((void **)*lists, k, *listSize, *data);
        meshIndices = ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->indices;
        SectorIndices(world, indices, meshIndices);
        fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(sector->mesh) + offset))->numIndices, 0,
                    fn_8046ACBC(desc), 1, primitive, &sector->unk6C);
        *data += *listSize;
        offset += sizeof(RpMesh);
        (*lists)++;
    }
    fn_8046F208(desc, *header, arrays, *data);
    fn_8046F6CC(desc, *header, arrays, 1, &sector->unk6C);
    DCFlushRange(*header, instSize);
}

#pragma opt_dead_assignments off
RwResEntry *fn_8046D4C8(RpWorld *world, RpWorldSector *sector, void *owner, RwResEntry **ownerRef) {
    u32 end;
    RwGameCubeArrays arrays;
    u16 *indices[26];
    u32 headerSize;
    u8 *instData;
    u8 *data;
    RwGameCubeDisplayList *lists;
    u32 listsSize;
    RwResEntry *entry;
    u32 size;
    u32 listSize;
    u32 i;
    RwGameCubeInstHeader *header;
    RwGameCubeVtxDesc *desc;
    u32 primitive;

    desc = fn_8046D2B8(world, sector);
    SectorArrays(world, sector, &arrays);

    headerSize = fn_8046EE8C(desc);
    listsSize = sector->mesh->numMeshes * 8;
    size = headerSize + listsSize;
    size += 31;
    primitive = (world->flags & 1) ? 0x98 : 0x90;
    for (i = 0; i < sector->mesh->numMeshes; i++) {
        size += fn_8046B094(desc, 1, RPMESHES(sector->mesh)[i].numIndices);
    }
    size += fn_8046EEA0(desc, &arrays);

    if (world->flags & 0x02000000) {
        entry = (RwResEntry *)RwMalloc(size + sizeof(RwResEntry), 0x3050D);
        entry->link.next = NULL;
        entry->link.prev = NULL;
        entry->owner = sector;
        entry->size = size;
        entry->ownerRef = &sector->repEntry;
        entry->destroyNotify = fn_8046288C;
        sector->repEntry = entry;
    } else {
        entry = fn_80480878(owner, ownerRef, size, fn_8046288C);
    }

    SectorInstanceData(world, sector, desc, &arrays, indices, entry, &instData, &header, &lists, &data, &end,
                       &size, headerSize, listsSize, primitive, &listSize);
    fn_80394F2C();
    return entry;
}
#pragma opt_dead_assignments reset
