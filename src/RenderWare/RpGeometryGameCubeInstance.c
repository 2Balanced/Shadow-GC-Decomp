/* RenderWare world plugin, GameCube: instancing a geometry into display lists,
 * 0x8046B110..0x8046C4D0. fn_8046B110 merges the geometry's attribute arrays through the index
 * optimiser, fn_8046B554 and fn_8046BEC4 fill the file's scratch vertex descriptor (.bss
 * 0x805E18A0), fn_8046B79C and fn_8046C0D4 build the instance: indexed per attribute array, or
 * with one index for all. Names are inferred from behaviour.
 *
 * Source file: fn_8046B79C and fn_8046C0D4 call the small fn_8046B094 and fn_8046B0E0 out of
 * line (they are in the file before), and fn_8046C4D0 starts the world-sector twin of this file,
 * which has a scratch descriptor of its own (.bss 0x805E18C0), as the atomic and world-sector
 * instance nodes of range r3 are files of their own. Old units Game/RwCpp31 (end) and RwCpp32.
 *
 * Built as C with CodeWarrior GC 1.3.2, -O4,p, no stmw/lmw (cflags_rw_132).
 * Matching: every function (wave 56). fn_8046B110 takes the geometry as the typed first
 * parameter (a void * parameter copied into a typed local costs three saved registers). The
 * history of fn_8046B79C and fn_8046C0D4 follows.
 * Wave 44, fn_8046C0D4 (3 rows left of 255): what gives retail's registers is (1) the array and
 * index set-up through inline functions (GeometryArrays, GeometryIndices: the mesh's indices
 * are then a parameter temporary, which GC/1.3.2 ranks above the locals, r28), (2) a counter of
 * its own for the second loop (a variable's second loop is renamed and ranked with the
 * temporaries; its first is ranked by its declaration), (3) the list records walked by pointer
 * and the mesh offset as a variable stepped between data and lists, as retail orders the four
 * steps, and (4) the declaration order below: locals take descending registers in that order,
 * and a copy (instSize of size, header of the instance data) keeps a register of its own when
 * the original's is taken by a later variable, which is retail's mr r26,r23 and mr r21,r25.
 * Left: retail adds lists and listsSize before the 31 and starts the mesh offset as a copy of
 * the counter (mr r27,r25); thirty spellings of the placement leave both as they are
 * (probes/RenderWare_RpGeometryGameCubeInstance_W44*.py; build/t/hill.py-style order search).
 * Wave 47 (r2): fn_8046B79C's declarations reordered by shapesearch's climb (131 -> 110 rows).
 * Retail copies the size before the allocation (mr r23,r24) and flushes the copy; an instSize
 * local like fn_8046C0D4's (u32: folded away; s32: kept, one instruction more), an allocating
 * inline taking the size, and the counter's zero copied into the mesh offset (`offset = k`,
 * chained assignments) leave both functions as they are
 * (probes/RenderWare_RpGeometryGameCubeInstance_W47r2*.py). The world-sector twin's fn_8046CB94
 * lacks the same copy (157 rows, no climb gain).
 * Wave 49 (r2): fn_8046C0D4 keeps retail's (lists + listsSize) + 31 with the sum in a variable
 * (`end`) under `#pragma opt_dead_assignments off` (wave 47's RwFreeList lever; opt_propagation
 * off breaks the rest). One row left: the mesh offset's zero, li r27,0 for retail's mr r27,r25,
 * under copies from the counter, chained and split zeroings, k/offset type mixes, the indexed
 * mesh and pragma pairs (probes/RenderWare_RpGeometryGameCubeInstance_W49r2*.py).
 * Wave 51 (R5): the copied zero needs the mesh loop in an inline function: GC 1.3.2 (and 2.7)
 * starts a loop's second induction variable as `mr` of the counter's zero only when the loop is
 * expanded from an inline (test units; a counter reached through a pointer gives two li again, a
 * counter passed by value as the inline's parameter keeps the copy). With the loop in an inline
 * (lists, data and listSize by pointer, *&x folds back) every instruction is retail's and four
 * registers differ; with the mesh's index pointer a local of the inline declared after the
 * offset, three (instData and instSize swapped, and the counter): colsim's replay wants the
 * counter numbered just below instSize (between the caller's data and instSize) or instSize above
 * the counter, which no caller declaration order, second web of `i` or wider inline tried gives
 * (probes/RenderWare_RpGeometryGameCubeInstance_W51r5*.py).
 * Wave 52 (R2): fn_8046C0D4 matches. The whole tail from the size copy on is one inline function
 * (GeometryInstanceData) whose own locals are, in this order, the counter, the size copy, the mesh
 * offset and the mesh's index pointer: GC 1.3.2 numbers an expansion's locals upwards in declaration
 * order, so the copy sits between the counter and the offset as colsim asked, and the counter, an
 * inline's own local, gives the copied zero; the caller's other values are reached through pointers
 * (*&x folds back). fn_8046B79C is left: a tail inline of the same kind gives every instruction but
 * a few copies and two scheduling runs, yet 26 of 183 nodes coloured otherwise (needs
 * `#pragma inline_max_size` to be inlined at all, so retail's split is probably different;
 * probes/RenderWare_RpGeometryGameCubeInstance_W52r2*.py).
 * Wave 53 (R2): fn_8046B79C as a plain function under `#pragma opt_dead_assignments off` with
 * the size copy (instSize), retail's `end`, and the mesh loop as an inline (IndexedMeshLists:
 * counter by value, mesh offset and mesh-pointer offset explicit) has every instruction of retail
 * (458/458) and 44 rows (was 55); left are the colouring of 28 of 187 nodes and the scheduling of
 * fn_8046E594's arguments. autowant's greedy does not converge (14 wrong after 6 renumberings;
 * probes/RenderWare_RpGeometryGameCubeInstance_W53r2*.py, variant xi_om).
 * Wave 54 (R2): every instruction and every volatile register of fn_8046B79C is now retail's
 * (458/458 with saved registers masked: 0 rows). fn_8046E594's arguments: retail loads the mesh
 * into r5, which needs the indices' addi after the add in the first scheduling pass; a block local
 * for fn_8046ACBC's result (vertexSize) gives it (wave 54's tools/schedtrace.py trace of block 70:
 * one more class-0 copy keeps the addi out of cycle 4). The format lookups' volatile registers:
 * FillArrays and FillIndices read the texture-set count first and do not keep the format pointer.
 * Left: 23 saved-register nodes. A colouring order that gives retail's registers exists for this
 * graph (build/t/order.py-style search), and a free renumbering of the saved nodes reaches it, but
 * none that keeps the parameters lowest, the declared locals together and the inline expansions
 * in their order (anneal over declaration orders of the caller and of the three inlines, with up
 * to four added coalesced neighbours: 13 wrong at best). Retail pushes owner/ownerRef in the
 * second simplify pass, ahead of the locals, which our graph cannot do (their degree after the
 * first pass is 35); the source structure differs somewhere above the mesh loop
 * (probes/RenderWare_RpGeometryGameCubeInstance_W54r2a-c.py).
 * Wave 56 (R2): fn_8046B79C matches, so the file does. Shape: the world-sector twin's (GeometryMeshLists
 * reaches the counter and both offsets through pointers, a void * copy of the descriptor for the
 * loop, FillArrays and FillIndices declaring flags before the texture-set count, the strip flag as
 * `!= 0`), plus the strip counts passed in (retail keeps one stack pair for both loops). Colouring:
 * replaying colsim's graph with insertion moves over the numbering found orders that give every
 * register, all needing the mesh counter numbered below the size copy and both below the mesh
 * offsets. A counter of its own (k) gives that but loses the copied zero (li r25,0: the offsets
 * start as `mr` of the counter only when the counter's variable had an earlier web). What gives
 * both: the size copy is a later web of `i` (`i = size`, flushed as i) and the mesh counter a
 * later web of `end`. GC 1.3.2 numbers later webs above the declared locals, grouped by variable,
 * the variable first defined latest first: end (counter), i (size copy, free loop), size (index
 * block offset), headerSize (mesh offset)
 * (probes/RenderWare_RpGeometryGameCubeInstance_W56r2a-b.py, variant e1).
 */
#include <dolphin/types.h>
#include "Game/rw/r4.h"

/* The scratch vertex descriptor of a geometry's instance. */
static RwGameCubeVtxDesc geometryVtxDesc;

/* Builds the indexed vertex data of a geometry: one stream per attribute array (positions,
 * normals, prelight colours, texture coordinate sets), merged by the index optimiser into
 * `*vertexData`, and one index block per mesh in `*meshData`. Returns 0 when out of memory.
 * The failure path of the last loop leaks as retail does. */
s32 fn_8046B110(RpGeometry *geom, void **vertexData, void ***meshData) {
    RwGameCubeVtxStream streams[16];
    s32 i;
    u32 total;
    u32 size;
    void *table;
    u16 **indices;
    s32 numStreams;
    s32 numMeshes;

    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {
        fn_80462E1C();
    }

    numStreams = 0;
    streams[numStreams].data = geom->morphTarget->verts;
    streams[numStreams].type = 8;
    streams[numStreams].link = -1;
    numStreams++;
    if (geom->flags & 0x10) {
        streams[numStreams].data = geom->morphTarget->normals;
        streams[numStreams].type = 8;
        streams[numStreams].link = -1;
        numStreams++;
    }
    if (geom->flags & 8) {
        streams[numStreams].data = geom->preLitLum;
        streams[numStreams].type = 4;
        streams[numStreams].link = -1;
        numStreams++;
    }
    if (geom->flags & 0x84) {
        for (i = 0; i < geom->numTexCoordSets; i++) {
            streams[numStreams].data = geom->texCoords[i];
            streams[numStreams].type = 7;
            streams[numStreams].link = -1;
            numStreams++;
        }
    }

    total = numStreams;
    table = fn_80466194(streams, total, geom->numVertices);
    if (table == NULL) {
        return 0;
    }
    *vertexData = fn_80465ED4(table, streams, numStreams, geom->numVertices);
    if (*vertexData == NULL) {
        RwFree(table);
        return 0;
    }

    numMeshes = geom->mesh->numMeshes;
    size = numMeshes * 4;
    indices = (u16 **)RwMalloc(numStreams * size, 0x1050D);
    if (indices == NULL) {
        RwFree(*vertexData);
        RwFree(table);
        return 0;
    }
    memset(indices, 0, numStreams * size);
    for (i = 0; i < numMeshes; i++) {
        RpMesh *mesh = &RPMESHES(geom->mesh)[i];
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
                                     RPMESHES(geom->mesh)[i].numIndices);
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

/* An array of 255 entries or more needs 16-bit indices (0xFF is not used as a byte index).
 * The enumerators keep the choice a branch, as in retail. */
#define INDEX_TYPE(num) (((num) >= 0xFF) ? GX_INDEX16 : GX_INDEX8)

/* Fills the driver's scratch vertex descriptor for a geometry whose merged attribute arrays
 * are `arrays`: every attribute is indexed, by bytes while its array is short enough. */
RwGameCubeVtxDesc *fn_8046B554(RpGeometry *geom, RwGameCubeVtxArray *arrays) {
    RwGameCubeGeomFormat *format = RWGAMECUBEGEOMFORMAT(geom);
    s32 numArrays;
    s32 i;

    if (format == NULL) {
        format = fn_80462E1C();
    }
    fn_8046FC1C(&geometryVtxDesc);
    fn_8046FC48(&geometryVtxDesc, 0);
    numArrays = 0;

    fn_8046FC50(&geometryVtxDesc, GX_VA_POS, 1, format->posType, format->posFrac);
    fn_8046FF34(&geometryVtxDesc, GX_VA_POS, INDEX_TYPE(arrays[numArrays].num));
    numArrays++;
    if (geom->flags & 0x10) {
        if (format->nbt) {
            fn_8046FC50(&geometryVtxDesc, GX_VA_NBT, 1, format->nrmType, 0);
            fn_8046FF34(&geometryVtxDesc, GX_VA_NBT, INDEX_TYPE(arrays[numArrays].num));
        } else {
            fn_8046FC50(&geometryVtxDesc, GX_VA_NRM, 0, format->nrmType, 0);
            fn_8046FF34(&geometryVtxDesc, GX_VA_NRM, INDEX_TYPE(arrays[numArrays].num));
        }
        numArrays++;
    }
    if (geom->flags & 8) {
        fn_8046FC50(&geometryVtxDesc, GX_VA_CLR0, format->clrType > 2, format->clrType, 0);
        fn_8046FF34(&geometryVtxDesc, GX_VA_CLR0, INDEX_TYPE(arrays[numArrays].num));
        numArrays++;
    }
    if (geom->flags & 0x84) {
        for (i = 0; i < geom->numTexCoordSets; i++) {
            fn_8046FC50(&geometryVtxDesc, GX_VA_TEX0 + i, 1, format->texType[i], format->texFrac[i]);
            fn_8046FF34(&geometryVtxDesc, GX_VA_TEX0 + i, INDEX_TYPE(arrays[numArrays].num));
            numArrays++;
        }
    }
    fn_8047046C(&geometryVtxDesc, numArrays);
    return &geometryVtxDesc;
}

/* The attribute arrays of an indexed instance: the merged arrays of fn_8046B110, one per
 * attribute the geometry has, in the order fn_8046B554 declares them. */
static inline void FillArrays(RpGeometry *geom, RwGameCubeVtxArray *vtx, RwGameCubeArrays *arrays) {
    u32 flags;
    u8 numTexCoords;
    u32 n;
    u32 i;

    numTexCoords = geom->numTexCoordSets;
    flags = geom->flags;

    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {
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
static inline void FillIndices(RpGeometry *geom, u16 **idx, u16 **indices) {
    u32 flags;
    u8 numTexCoords;
    u32 n;
    u32 i;

    numTexCoords = geom->numTexCoordSets;
    flags = geom->flags;

    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {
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

/* Whether a geometry's prelight colours are all opaque, into bit 0 of the instance's flags:
 * the native format says so when there is one, else the colours are searched. */
#define SET_ALPHA_FLAG(header, geom)                                                     \
    if ((geom)->flags & 8) {                                                             \
        RwGameCubeGeomFormat *format = RWGAMECUBEGEOMFORMAT(geom);                       \
        if (format == NULL) {                                                            \
            s32 v;                                                                       \
            (header)->flags &= ~1;                                                       \
            for (v = 0; v < (geom)->numVertices; v++) {                                  \
                if ((geom)->preLitLum[v].alpha < 0xFF) {                                 \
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

/* The display lists of the geometry's meshes. The counter and the two byte offsets (into the mesh
 * array and into the index blocks) are the caller's variables, reached through pointers: the
 * counter reuses `end`, the offsets `headerSize` and `size`, whose earlier values are dead by then,
 * so each is a later web of its variable, numbered above the declared locals (wave 56). The strip
 * counts are the caller's too: retail keeps one stack pair for both loops. */
static inline void GeometryMeshLists(RpGeometry *geom, RwGameCubeVtxDesc *desc, void ***meshData, u16 **indices,
                                     RwGameCubeDisplayList **lists, u8 **data, u32 primitive, u32 *listSize,
                                     s32 *numLists, s32 *numVertices, u32 *k, u32 *offset, u32 *moff) {
    for (*offset = 0, *moff = 0; *k < geom->mesh->numMeshes; (*k)++) {
        if (geom->flags & 1) {
            fn_8046D8C8(*(u16 **)*(void **)((u8 *)*meshData + *moff), ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + *offset))->numIndices, numLists, numVertices, 1);
        } else {
            *numVertices = ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + *offset))->numIndices;
            *numLists = 1;
        }
        *listSize = fn_8046B094(desc, *numLists, *numVertices);
        fn_8046B0E0((void **)*lists, *k, *listSize, *data);
        FillIndices(geom, (u16 **)*(void **)((u8 *)*meshData + *moff), indices);
        {
            u32 vertexSize = fn_8046ACBC(desc);
            fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + *offset))->numIndices,
                        (geom->flags & 1) != 0, vertexSize, 1, primitive, NULL);
        }
        *data += *listSize;
        *offset += sizeof(RpMesh);
        *moff += sizeof(void *);
        (*lists)++;
    }
}

/* Instances a geometry into display lists that index each attribute array separately (the
 * arrays and index blocks of fn_8046B110), one list per mesh and, for triangle strips, one
 * strip per list record, in a resource entry of `owner`. Returns the entry. */
#pragma opt_dead_assignments off
RwResEntry *fn_8046B79C(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {
    u32 i;
    u32 size;
    void *vdesc;
    u8 *data;
    RwGameCubeDisplayList *lists;
    u32 listsSize;
    RwResEntry *entry;
    RwGameCubeInstHeader *header;
    RwGameCubeVtxDesc *desc;
    u32 primitive;
    u32 listSize;
    u8 *instData;
    u32 headerSize;
    u32 end;
    RwGameCubeArrays arrays;
    u16 *indices[26];
    void *vertexData;
    void **meshData;
    s32 numLists;
    s32 numVertices;

    fn_8046B110(geom, &vertexData, &meshData);
    desc = fn_8046B554(geom, (RwGameCubeVtxArray *)vertexData);
    FillArrays(geom, (RwGameCubeVtxArray *)vertexData, &arrays);

    headerSize = fn_8046EE8C(desc);
    listsSize = geom->mesh->numMeshes * 8;
    size = headerSize + listsSize;
    size += 31;
    primitive = (geom->flags & 1) ? 0x98 : 0x90;
    for (i = 0; i < geom->mesh->numMeshes; i++) {
        if (geom->flags & 1) {
            fn_8046D8C8(*(u16 **)meshData[i], RPMESHES(geom->mesh)[i].numIndices, &numLists,
                        &numVertices, 1);
            size += fn_8046B094(desc, numLists, numVertices);
        } else {
            numVertices = RPMESHES(geom->mesh)[i].numIndices;
            size += fn_8046B094(desc, 1, numVertices);
        }
    }
    size += fn_8046EEA0(desc, &arrays);

    i = size; /* the flushed size, a later web of i */
    entry = (RwResEntry *)RwMalloc(size + sizeof(RwResEntry), 0x3050D);
    entry->link.next = NULL;
    entry->link.prev = NULL;
    entry->owner = owner;
    entry->size = size;
    entry->ownerRef = ownerRef;
    entry->destroyNotify = fn_8046288C;
    *ownerRef = entry;

    instData = (u8 *)(entry + 1);
    memset(instData, 0, size);
    header = (RwGameCubeInstHeader *)instData;
    header->serial = lbl_805F1678;
    header->meshSerial = geom->mesh->serialNum;
    header->flags = 0;
    SET_ALPHA_FLAG(header, geom);

    lists = (RwGameCubeDisplayList *)(instData + headerSize);
    end = (u32)lists + listsSize;
    data = (u8 *)((end + 31) & ~31);
    end = 0;
    vdesc = desc;
    GeometryMeshLists(geom, vdesc, &meshData, indices, &lists, &data, primitive, &listSize, &numLists, &numVertices,
                      &end, &headerSize, &size);
    fn_8046F208(desc, header, &arrays, data);
    fn_8046F6CC(desc, header, &arrays, 0, 0);
    DCFlushRange(header, i);
    fn_80394F2C();

    for (i = 0; i < geom->mesh->numMeshes; i++) {
        RwFree(meshData[i]);
    }
    RwFree(meshData);
    RwFree(vertexData);
    return entry;
}
#pragma opt_dead_assignments reset

/* The same for a geometry drawn with its own arrays: one index, of the size the vertex count
 * needs, addresses every attribute. */
RwGameCubeVtxDesc *fn_8046BEC4(RpGeometry *geom) {
    RwGameCubeGeomFormat *format = RWGAMECUBEGEOMFORMAT(geom);
    u32 numVertices = geom->numVertices;
    s32 numArrays;
    s32 i;

    if (format == NULL) {
        format = fn_80462E1C();
    }
    fn_8046FC1C(&geometryVtxDesc);
    fn_8046FC48(&geometryVtxDesc, 0);
    numArrays = 0;

    fn_8046FC50(&geometryVtxDesc, GX_VA_POS, 1, format->posType, format->posFrac);
    fn_8046FF34(&geometryVtxDesc, GX_VA_POS, INDEX_TYPE(numVertices));
    numArrays++;
    if (geom->flags & 0x10) {
        if (format->nbt) {
            fn_8046FC50(&geometryVtxDesc, GX_VA_NBT, 1, format->nrmType, 0);
            fn_8046FF34(&geometryVtxDesc, GX_VA_NBT, INDEX_TYPE(numVertices));
        } else {
            fn_8046FC50(&geometryVtxDesc, GX_VA_NRM, 0, format->nrmType, 0);
            fn_8046FF34(&geometryVtxDesc, GX_VA_NRM, INDEX_TYPE(numVertices));
        }
        numArrays++;
    }
    if (geom->flags & 8) {
        fn_8046FC50(&geometryVtxDesc, GX_VA_CLR0, format->clrType > 2, format->clrType, 0);
        fn_8046FF34(&geometryVtxDesc, GX_VA_CLR0, INDEX_TYPE(numVertices));
        numArrays++;
    }
    if (geom->flags & 0x84) {
        for (i = 0; i < geom->numTexCoordSets; i++) {
            fn_8046FC50(&geometryVtxDesc, GX_VA_TEX0 + i, 1, format->texType[i], format->texFrac[i]);
            fn_8046FF34(&geometryVtxDesc, GX_VA_TEX0 + i, INDEX_TYPE(numVertices));
            numArrays++;
        }
    }
    fn_8047046C(&geometryVtxDesc, numArrays);
    return &geometryVtxDesc;
}

/* Instances a geometry drawn with its own arrays into display lists, one per mesh, in a
 * resource entry of `owner`: allocated here for rpGEOMETRYNATIVEINSTANCE geometries, from
 * the resource arena otherwise. Returns the entry. */
/* The attribute arrays of a geometry, by GX attribute. */
static inline void GeometryArrays(RpGeometry *geom, RwGameCubeArrays *arrays) {
    RpMorphTarget *morph;
    s32 j;

    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {
        fn_80462E1C();
    }
    morph = geom->morphTarget;
    arrays->num[GX_VA_POS] = geom->numVertices;
    arrays->data[GX_VA_POS] = morph->verts;
    if (geom->flags & 0x10) {
        arrays->num[GX_VA_NRM] = geom->numVertices;
        arrays->data[GX_VA_NRM] = morph->normals;
    }
    if (geom->flags & 8) {
        arrays->num[GX_VA_CLR0] = geom->numVertices;
        arrays->data[GX_VA_CLR0] = geom->preLitLum;
    }
    if (geom->flags & 0x84) {
        for (j = 0; j < geom->numTexCoordSets; j++) {
            arrays->num[GX_VA_TEX0 + j] = geom->numVertices;
            arrays->data[GX_VA_TEX0 + j] = geom->texCoords[j];
        }
    }
}

/* One index list for every attribute array a geometry has. */
static inline void GeometryIndices(RpGeometry *geom, u16 **indices, u16 *meshIndices) {
    s32 j;

    if (RWGAMECUBEGEOMFORMAT(geom) == NULL) {
        fn_80462E1C();
    }
    indices[GX_VA_POS] = meshIndices;
    if (geom->flags & 0x10) {
        indices[GX_VA_NRM] = meshIndices;
    }
    if (geom->flags & 8) {
        indices[GX_VA_CLR0] = meshIndices;
    }
    if (geom->flags & 0x84) {
        for (j = 0; j < geom->numTexCoordSets; j++) {
            indices[GX_VA_TEX0 + j] = meshIndices;
        }
    }
}

/* Writes the instance data of a geometry into `entry`: the header, one display list per mesh
 * after the list records, then the vertex arrays, and flushes it. The caller's working values
 * are reached through pointers. */
static inline void GeometryInstanceData(RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeArrays *arrays,
                                        u16 **indices, RwResEntry *entry, u8 **instData,
                                        RwGameCubeInstHeader **header, RwGameCubeDisplayList **lists,
                                        u8 **data, u32 *end, u32 *size, u32 headerSize, u32 listsSize,
                                        u32 primitive, u32 *listSize) {
    u32 k;
    s32 instSize;
    u32 offset;
    u16 *meshIndices;

    instSize = *size;
    *instData = (u8 *)(entry + 1);
    memset(*instData, 0, *size);
    *header = (RwGameCubeInstHeader *)*instData;
    (*header)->serial = lbl_805F1678;
    (*header)->meshSerial = geom->mesh->serialNum;
    (*header)->flags = 0;
    SET_ALPHA_FLAG(*header, geom);

    *lists = (RwGameCubeDisplayList *)(*instData + headerSize);
    *end = (u32)*lists + listsSize;
    *data = (u8 *)((*end + 31) & ~31);
    for (k = 0, offset = 0; k < geom->mesh->numMeshes; k++) {
        *listSize = fn_8046B094(desc, 1, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices);
        fn_8046B0E0((void **)*lists, k, *listSize, *data);
        meshIndices = ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->indices;
        GeometryIndices(geom, indices, meshIndices);
        fn_8046E594(desc, *lists, indices, ((RpMesh *)((u8 *)RPMESHES(geom->mesh) + offset))->numIndices, 0,
                    fn_8046ACBC(desc), 1, primitive, NULL);
        *data += *listSize;
        offset += sizeof(RpMesh);
        (*lists)++;
    }
    fn_8046F208(desc, *header, arrays, *data);
    fn_8046F6CC(desc, *header, arrays, 0, 0);
    DCFlushRange(*header, instSize);
}

#pragma opt_dead_assignments off
RwResEntry *fn_8046C0D4(RpGeometry *geom, void *owner, RwResEntry **ownerRef) {
    RwGameCubeArrays arrays;
    u16 *indices[26];
    u8 *data;
    RwGameCubeDisplayList *lists;
    u32 size;
    u32 listsSize;
    u8 *instData;
    RwResEntry *entry;
    RwGameCubeVtxDesc *desc;
    u32 primitive;
    u32 headerSize;
    RwGameCubeInstHeader *header;
    u32 i;
    u32 listSize;
    u32 end;

    desc = fn_8046BEC4(geom);
    GeometryArrays(geom, &arrays);

    headerSize = fn_8046EE8C(desc);
    listsSize = geom->mesh->numMeshes * 8;
    size = headerSize + listsSize;
    size += 31;
    primitive = (geom->flags & 1) ? 0x98 : 0x90;
    for (i = 0; i < geom->mesh->numMeshes; i++) {
        size += fn_8046B094(desc, 1, RPMESHES(geom->mesh)[i].numIndices);
    }
    size += fn_8046EEA0(desc, &arrays);

    if (geom->flags & 0x02000000) {
        entry = (RwResEntry *)RwMalloc(size + sizeof(RwResEntry), 0x3050D);
        entry->link.next = NULL;
        entry->link.prev = NULL;
        entry->owner = owner;
        entry->size = size;
        entry->ownerRef = ownerRef;
        entry->destroyNotify = fn_8046288C;
        *ownerRef = entry;
    } else {
        entry = fn_80480878(owner, ownerRef, size, fn_8046288C);
    }

    GeometryInstanceData(geom, desc, &arrays, indices, entry, &instData, &header, &lists, &data, &end, &size,
                         headerSize, listsSize, primitive, &listSize);
    fn_80394F2C();
    return entry;
}
#pragma opt_dead_assignments reset
