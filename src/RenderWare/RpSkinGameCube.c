/* RenderWare: RpSkin (plugin 0x116), GameCube back end: the skinning resource entries, the bone
 * matrix palette, the skinned atomic pipelines (instance, reinstance and render callbacks, with and
 * without material effects), the native skin data (weight packing, stream size, write and read),
 * the display-list instancing of native skinned geometry, and RpSkinAtomicSetType.
 *
 * 0x8044CDC4-0x80451F48 (.rodata 0x8051BD10-0x8051BD28, .bss 0x805E1560-0x805E1580,
 * .sdata2 0x805FB0A8-0x805FB0D8). The platform-neutral RpSkin.c comes before it (see there for the
 * boundary); RpUserData.c follows. Built as C with cflags_rw_c (configure.py), the flags the skin
 * code was matched with in wave 40.
 *
 * fn_80450D6C, fn_80450F68, fn_80451080, fn_80451254, fn_804513C4, fn_80451618 and fn_804517C8
 * were hand-written paired-single assembly (they save their own registers and use psq_l/psq_st)
 * and are kept as asm functions ahead of fn_80451A6C (wave 46), with the evidence.
 * fn_8044D554 (positions only) and fn_8044D6E8 (positions and normals) set GQR5-GQR7 around the
 * paired-single routines with short `asm` statements that only read or write those special
 * registers (wave 42); the saved GQR5 is a volatile local, which keeps it at 8(r1) as retail has
 * it, and the vertex-format tables are local u8[5] initializers (their templates are the
 * .sdata2 objects at 0x805FB0A8-0x805FB0D0). fn_8044D554 matches; fn_8044D6E8 has retail's
 * instructions but other registers in its format setup and its one-weight loop (W42f).
 * RpSkinAtomicSetType (fn_80451E6C) matches with a `case 0:` beside the default (MWCC then
 * splits the switch at 1, as retail does).
 * Wave 44: fn_8044DA3C matches by returning `object` instead of `atomic`: the parameter then
 * lives beside its typed copy, the copy chain is one instruction longer when the block is
 * scheduled and no longer loses to the address of lbl_8056D708, which is formed after it, in r3.
 * Near misses: fn_8044DD1C and fn_8044DE74 (retail keeps incrementing the
 * run's bone counter beside its strength-reduced matrix offset; GC/2.7 drops the dead counter),
 * fn_80451BCC (the display list address is read before the instance token is stored, and the
 * matrix index declared ahead of the counter; 2 rows left (wave 47): one scratch register;
 * probes/RenderWare_RpSkinGameCube_W42b.py). The display-list instancing functions (fn_8044EEAC-fn_8045066C, fn_80450938) are drafts, except fn_8044F740 (wave 43, the
 * mesh's bone-slot map: 3 of 169 rows; retail adds the run list's base and the run's offset before
 * the mesh's first-run offset, GC/2.7 adds the two offsets first in every spelling tried,
 * probes/RenderWare_RpSkinGameCube_W43*.py; the run counts are read into locals once, which gives
 * retail's counted and unrolled loops, and the first run is a byte offset).
 * Wave 46: shapesearch on fn_8044DE74 finds `#pragma opt_strength_reduction off` with every local
 * hoisted to the top (remaining, list, skin, i, ltm, mesh, callback) at 53 rows from 107 (not kept);
 * fn_80451BCC's mesh pointer (retail r25, GC/2.7 the loop counter's r23) does not move with the
 * mesh declared at the top either. Wave 47 (r2, alloctrace): it does with the mesh AND the
 * remaining count declared at the top, in that order (coloured ahead of the first loop's id and
 * counter, they take r25/r24 before r23 is handed out); 2 rows left: the bone index's shift takes
 * r0 where retail reuses the loaded byte's r3 (spellings of the matrix address, an index local
 * shifted in place, a matrix local, the callee's parameter types: no change,
 * probes/RenderWare_RpSkinGameCube_W47r2.py).
 * Wave 49 (r2): fn_80451BCC matches with the flag argument written `(node->flags & 0x10) >> 4`
 * (alloctrace/colsim: the bone shift wanted one more neighbour; mask-then-shift is generated so
 * that the shift is defined while the flags word is live). fn_8044DD1C under
 * `#pragma opt_strength_reduction off` keeps retail's dead bone counter and goes from 41 rows to
 * 21 (not kept: the run address is then reassociated as in fn_8044F740, (i + start) before the
 * list, under every spelling and pragma pair tried, probes/RenderWare_RpSkinGameCube_W49r2*.py).
 */
#include <dolphin/types.h>
#include "Game/rw/r2.h"

extern R2SkinGlobals lbl_8056D708;
extern s32 lbl_805F1520; /* offset of the R2VertexDesc pointer in RpGeometry */
extern s32 lbl_805F1578; /* offset of R2ResGlobals in the engine globals */
extern s32 lbl_805EDDD8; /* 1 selects fn_8044F9E4 for geometries flagged 0x02000000 */
extern s32 lbl_805F1658; /* offset of the GameCube raster extension */
extern volatile u16 lbl_805EDF40; /* the draw-sync token of the frame being built */
extern u16 lbl_805F1678;
extern u32 lbl_805F16B8;
extern R2Matrix lbl_805E31CC; /* identity */

/* The vertex format the display-list instancing builds (fn_8046FC1C and friends fill it in). */
static u32 skinVertexFormat[8];

R2Matrix *RwFrameGetLTM(void *frame);
void fn_803991E8(f32 mtx[3][4], u32 id);
void fn_80399238(f32 mtx[3][4], u32 id);
void fn_80399000(void *list, u32 size);
void fn_8039561C(u16 token);
s32 fn_8049A78C(u16 token);
void fn_8048071C(R2ResEntry *entry);
R2ResEntry *fn_80480878(void *owner, void *ownerRef, u32 size, void *destroyNotify);
void fn_8047EBB8(R2Matrix *out, const R2Matrix *a, const R2Matrix *b);
void fn_8047F0B0(R2Matrix *out, const R2Matrix *in);
R2Skin *fn_8044CCAC(const R2Geometry *geometry);
void *fn_8044CCC0(R2Geometry *geometry, R2Skin *skin);
u32 fn_8044BDBC(R2Skin *skin);
void *fn_8044BB18(void *stream, R2Skin *skin);
void *fn_8044BBFC(void *stream, R2Skin *skin);
s32 fn_8044CF68(R2Skin *skin, R2Atomic *atomic, R2SkinInstance *instance, R2ResEntry **repEntry);
void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy);
void fn_8044D554(R2Skin *skin, R2Matrix *matrices, void *srcPositions, void *dstPositions,
                 R2VertexDesc *desc, s32 numVertices);
void fn_8044D6E8(R2Skin *skin, R2Matrix *matrices, void *srcPositions, void *srcNormals,
                 void *dstPositions, void *dstNormals, R2VertexDesc *desc, s32 numVertices);
void fn_80450D6C(R2Matrix *out, const R2Matrix *skinToBone, const R2Matrix *bones,
                 const R2Matrix *last, const u8 *usedBones, u32 numUsedBones);
R2ResEntry *fn_8044F9E4(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef);
R2ResEntry *fn_8046C0D4(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef);
R2ResEntry *fn_80450938(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef);
void fn_80463840(R2Atomic *atomic, R2ResEntry **repEntry);
void fn_8046288C(R2ResEntry *entry);
void fn_80462C30(R2VertexDesc *desc, void *node);
void *fn_80462E1C(void *geometry);
void fn_804950AC(R2Matrix *ltm, s32 normals);
void fn_80394500(u32 a, u32 b);
void *fn_804655D4(u32 flags, u32 a, u32 b, u32 c);
void fn_80499C38(void *texture, u32 stage);
void fn_80497778(s32 enable);
s32 fn_8047CF50(void *stream, u32 type, u32 *length, u32 *version);
u32 fn_8047CEF0(void *stream, u32 type, u32 length, u32 version, u32 buildNum);
u32 fn_8047D868(void *stream, void *buffer, u32 size);
u32 fn_8047D784(void *stream, void *buffer, u32 size);
u32 fn_8047D458(void *stream, const void *buffer, u32 size);
u32 fn_8047D350(void *stream, const void *buffer, u32 size);
u32 fn_80480D4C(void *stream, void *buffer, u32 size);
u32 fn_80480ED0(void *stream, const void *buffer, u32 size);
s32 fn_8047DC28(s32 code, ...);
void fn_8047DB84(void *error);
void fn_8046FC1C(u32 *format);
void fn_8046FC48(u32 *format, u32 value);
void fn_8046FC50(u32 *format, u32 attr, u32 a, u32 b, u32 c);
void fn_8046FF34(u32 *format, u32 attr, u32 type);
u32 fn_8047046C(u32 *format, u32 count);
u32 *fn_80466194(u32 *, u32, u32);
u32 *fn_80465ED4(u32 *, u8 *, u32, u32);
u32 fn_80465CDC(u32 *, u32 *, u32, u32);
u32 fn_8046EE8C(u32);
u32 fn_8046EEA0(u32, u32 *);
u32 fn_8046B094(u32, u32, u32);
void fn_8046D8C8(u32, u32, u32 *, u32 *, u32);
void fn_8046B0E0(u8 *, u32, u32, u8 *);
void *fn_8046ACBC(u32);
void fn_8046E594(u32, u8 *, u32 *, u32, u32, void *, u32, u32, u32);
void fn_8046F208(u32, u8 *, u32 *, u32);
void fn_8046F6CC(u32, u8 *, u32 *, u32, u32);
void DCFlushRange(void *start, u32 size);
void fn_80394F2C(void);
void fn_8049B800(void *pipeline);
u32 fn_8046335C(u32, u32, void *, void *, void *, void *);
s32 fn_80458C90(u32 pluginId);
s32 fn_804A2064(void *atomic);
s32 fn_804A8478(void *node);
void fn_80463104(void *geometry, u32 desc);
s32 fn_80462C28(void);
void fn_80462C20(u32 state);
void fn_804A8120(void *node, void *format, u32 count);
void fn_804A2F08(void);
void fn_80463428(void);

R2Atomic *fn_8044D924(void *object, R2ResEntry **instance);
void fn_8044DC4C(R2Matrix *matrix, s32 id, s32 normals);
void fn_8044DD1C(R2Skin *skin, u32 meshIndex, s32 normals);
R2Atomic *fn_80451BCC(R2Atomic *atomic, R2GxNodeData *node);

#define SKIN_OF(geometry) R2_PLUGIN(R2Skin, geometry, lbl_8056D708.geometryOffset)
#define SKIN_ATOMIC(object) ((R2SkinAtomic *)((u8 *)(object) + lbl_8056D708.atomicOffset))
#define SKIN_GLOBALS (&lbl_8056D708)
#define VERTEX_DESC(geometry) R2_PLUGIN(R2VertexDesc, geometry, lbl_805F1520)
#define RASTER_EXT(raster) ((R2RasterExt *)((u8 *)(raster) + lbl_805F1658))
#define RES_OF(array) (((R2SkinResEntry **)(array))[-1])
#define SKIN_HINT 0x30116
#define WEIGHT(skin, vertex, n) (((f32 *)&(skin)->weights[vertex])[n])

/* Waits until the graphics processor is done with the arrays of a resource entry: a draw-sync
 * token is sent for the frame being built if the entry was used in it. */
static inline void SkinWaitForToken(R2SkinResEntry *entry) {
    if (entry->instance.token == lbl_805EDF40) {
        fn_8039561C(lbl_805EDF40);
        lbl_805EDF40 = (lbl_805EDF40 + 1) % 0xE000;
    }
    while (!fn_8049A78C(entry->instance.token)) {
    }
}

/* Destroy notify of an atomic's or geometry's skinning resource entry. */
void fn_8044CDC4(R2SkinResEntry *entry) {
    R2Geometry *owner;
    u32 flags;

    SkinWaitForToken(entry);
    if (entry->instance.positions != NULL) {
        fn_8048071C(((R2ResEntry **)entry->instance.positions)[-1]);
    }
    owner = (R2Geometry *)entry->entry.owner;
    flags = owner->flags;
    if (owner->object.type == 1) {
        R2SkinAtomic *data = SKIN_ATOMIC(owner);
        entry->instance.positions = data->positions;
        if (flags & 0x10) {
            entry->instance.normals = data->normals;
        }
        data->positions = NULL;
        data->normals = NULL;
    } else {
        R2Skin *skin = SKIN_OF(owner);
        entry->instance.positions = skin->positions;
        if (flags & 0x10) {
            entry->instance.normals = skin->normals;
        }
        skin->positions = NULL;
        skin->normals = NULL;
    }
}

/* Destroy notify of the vertex arrays' own resource entry. */
void fn_8044CEE0(R2SkinResEntry *entry) {
    SkinWaitForToken(entry);
}

#define LL_REMOVE(link) \
    ((link)->prev->next = (link)->next, (link)->next->prev = (link)->prev)
#define LL_ADD_FRONT(list, link) \
    ((link)->next = (list)->next, (link)->prev = (list), (list)->next->prev = (link), \
     (list)->next = (link))
#define RES_USED (((R2ResGlobals *)((u8 *)lbl_805F15B4 + lbl_805F1578))->usedEntries)
#define RES_OF(array) (((R2SkinResEntry **)(array))[-1])



/* Instance step of a skinned atomic: keeps the geometry's resource entry in use and makes sure
 * the skinned position (and normal) arrays exist; they live in a resource entry of their own,
 * whose address is kept in the word in front of the positions. */
s32 fn_8044CF68(R2Skin *skin, R2Atomic *atomic, R2SkinInstance *instance, R2ResEntry **repEntry) {
    R2Geometry *geometry = atomic->geometry;
    R2Geometry *owner;
    R2ResEntry *entry;
    void *source;
    u32 size;

    if ((*repEntry)->link.next != NULL) {
        LL_REMOVE(&(*repEntry)->link);
        LL_ADD_FRONT(RES_USED, &(*repEntry)->link);
    }
    (*repEntry)->destroyNotify = (void (*)(R2ResEntry *))fn_8044CDC4;

    owner = (R2Geometry *)(*repEntry)->owner;
    if (owner->object.type == 1) {
        R2SkinAtomic *data = SKIN_ATOMIC(owner);
        if (data->positions == NULL) {
            data->positions = instance->positions;
            instance->positions = NULL;
            if (geometry->flags & 0x10) {
                data->normals = instance->normals;
                instance->normals = NULL;
            }
        }
    } else {
        if (skin->positions == NULL) {
            skin->positions = instance->positions;
            instance->positions = NULL;
            if (geometry->flags & 0x10) {
                skin->normals = instance->normals;
                instance->normals = NULL;
            }
        }
    }

    if (instance->positions != NULL) {
        if (!fn_8049A78C(RES_OF(instance->positions)->instance.token)) {
            RES_OF(instance->positions)->entry.ownerRef = NULL;
            instance->positions = NULL;
            if (geometry->flags & 0x10) {
                instance->normals = NULL;
            }
        }
    }

    if (instance->positions == NULL) {
        R2VertexDesc *desc = R2_PLUGIN(R2VertexDesc, geometry, lbl_805F1520);
        if (desc != NULL) {
            /* bytes per vertex by GX component type (u8, s8, u16, s16, f32); the initializer is this
             * file's .rodata */
            u32 sizes[5] = {3, 3, 6, 6, 12};
            size = ((geometry->numVertices * sizes[desc->type[0]] + 31) & ~31) + 6;
            if (geometry->flags & 0x10) {
                size += (geometry->numVertices *
                             (sizes[desc->type[1]] * (desc->frac[1] != 0 ? 3 : 1)) +
                         31) &
                        ~31;
            }
        } else {
            size = ((geometry->numVertices * 12 + 31) & ~31) + 6;
            if (geometry->flags & 0x10) {
                size += (geometry->numVertices * 12 + 31) & ~31;
            }
        }
        entry = fn_80480878(atomic, &instance->positions, size, fn_8044CEE0);
        if (geometry->numMorphTargets == 1) {
            source = geometry->repEntry;
        } else {
            source = atomic->repEntry;
        }
        if (entry == NULL || source == NULL) {
            if (entry != NULL) {
                fn_8048071C(entry);
            }
            return 0;
        }
        instance->positions = (void *)(((u32)instance->positions + 0x3D) & ~0x1F);
        if (geometry->flags & 0x10) {
            instance->normals = (u8 *)instance->positions +
                                ((geometry->numVertices * instance->normalStride + 31) & ~31);
        }
        RES_OF(instance->positions) = (R2SkinResEntry *)entry;
    } else {
        if (RES_OF(instance->positions)->entry.link.next != NULL) {
            LL_REMOVE(&RES_OF(instance->positions)->entry.link);
            LL_ADD_FRONT(RES_USED, &RES_OF(instance->positions)->entry.link);
        }
    }
    RES_OF(instance->positions)->instance.token = lbl_805EDF40;
    return 1;
}

/* Builds the matrix palette: skin-to-bone times bone matrix for every used bone, in the space the
 * skinning needs (the hierarchy keeps no matrices, local-space matrices or world-space ones). */
void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy) {
    if (hierarchy != NULL) {
        if (hierarchy->flags & 0x2) {
            R2Matrix inverse;
            R2Matrix boneToWorld;
            const R2Matrix *last;
            const u8 *usedBones;
            u32 i;
            const R2Matrix *matrices;
            u32 numUsedBones;
            const R2Matrix *boneLTM;

            if (skin->maxWeights > 1 || skin->unk2C == 3) {
                inverse.flags = 0;
                fn_8047F0B0(&inverse, ltm);
                last = &inverse;
            } else {
                last = &lbl_805E31CC;
            }
            usedBones = skin->usedBones;
            matrices = skin->matrices;
            numUsedBones = skin->numUsedBones;
            for (i = 0; i < numUsedBones; i++) {
                boneToWorld.flags = 0;
                boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[usedBones[i]].frame);
                fn_8047EBB8(&boneToWorld, &matrices[usedBones[i]], boneLTM);
                fn_8047EBB8(&out[usedBones[i]], &boneToWorld, last);
            }
        } else if (hierarchy->flags & 0x4000) {
            if (skin->maxWeights > 1 || skin->unk2C == 3) {
                const u8 *usedBones = skin->usedBones;
                u32 i;
                const R2Matrix *matrices = skin->matrices;
                u32 numUsedBones = skin->numUsedBones;

                for (i = 0; i < numUsedBones; i++) {
                    u32 bone = usedBones[i];
                    fn_8047EBB8(&out[bone], &matrices[bone], &hierarchy->matrixArray[bone]);
                }
            } else {
                R2Matrix last;
                last.flags = 0;
                fn_8047EBB8(&last, ltm, &lbl_805E31CC);
                fn_80450D6C(out, skin->matrices, hierarchy->matrixArray, &last, skin->usedBones,
                            skin->numUsedBones);
            }
        } else {
            R2Matrix inverse;
            const R2Matrix *last;

            if (skin->maxWeights > 1 || skin->unk2C == 3) {
                inverse.flags = 0;
                fn_8047F0B0(&inverse, ltm);
                last = &inverse;
            } else {
                last = &lbl_805E31CC;
            }
            fn_80450D6C(out, skin->matrices, hierarchy->matrixArray, last, skin->usedBones,
                        skin->numUsedBones);
        }
    }
}

void fn_80450F68(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_80451254(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_80451618(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_80482458(R2V3d *out, const R2V3d *in, const R2Matrix *matrix);

/* Skins the positions on the CPU: one weight per vertex here, two to four in the paired-single
 * routines, which read the source through GQR6 (set up for the vertex format) and write floats
 * through GQR5. */
void fn_8044D554(R2Skin *skin, R2Matrix *matrices, void *srcPositions, void *dstPositions,
                 R2VertexDesc *desc, s32 numVertices) {
    R2SkinBlendJob job;
    volatile u32 savedGqr5;
    register u32 gqr;
    register u32 gqr5 = 0x07040000;
    register u32 gqr6 = 0;

    job.dst = dstPositions;
    job.src = srcPositions;
    job.numVertices = numVertices;
    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 sizes[5] = {1, 1, 2, 2, 4};

        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr6 |= gqr6 << 16;
        job.componentSize = sizes[desc->type[0]];
    } else {
        job.componentSize = 4;
    }
    /* The GQRs are special registers C cannot reach. */
    asm {
        mfspr gqr, GQR5
    }
    savedGqr5 = gqr;
    asm {
        mtspr GQR5, gqr5
        mtspr GQR6, gqr6
    }
    switch (skin->maxWeights) {
    case 1: {
        R2V3d *dst = dstPositions;
        s32 i;

        for (i = 0; i < numVertices; i++) {
            fn_80482458(&dst[i], &((R2V3d *)skin->positions)[i],
                        &matrices[(u8)skin->indices[i]]);
        }
        break;
    }
    case 2:
        fn_80450F68(matrices, skin, &job);
        break;
    case 3:
        fn_80451254(matrices, skin, &job);
        break;
    case 4:
        fn_80451618(matrices, skin, &job);
        break;
    }
    gqr = savedGqr5;
    asm {
        mtspr GQR5, gqr
    }
    DCFlushRange(dstPositions, (numVertices * (job.componentSize * 3) + 31) & ~31);
    fn_80394F2C();
}

void fn_80451080(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_804513C4(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_804517C8(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job);
void fn_80482504(R2V3d *out, const R2V3d *in, const R2Matrix *matrix);

/* As fn_8044D554, with the normals: their format goes to GQR7, with the scale their type implies. */
void fn_8044D6E8(R2Skin *skin, R2Matrix *matrices, void *srcPositions, void *srcNormals,
                 void *dstPositions, void *dstNormals, R2VertexDesc *desc, s32 numVertices) {
    R2SkinBlendJob job;
    volatile u32 savedGqr5;
    register u32 gqr;
    register u32 gqr5 = 0x07040000;
    register u32 gqr6 = 0;
    register u32 gqr7 = 0;

    job.dst = dstPositions;
    job.unk04 = (u32)dstNormals;
    job.src = srcPositions;
    job.unk0C = (u32)srcNormals;
    job.numVertices = numVertices;
    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 sizes[5] = {1, 1, 2, 2, 4};
        u8 normalFrac[5] = {0, 6, 0, 14, 0};

        job.componentSize = sizes[desc->type[0]];
        job.unk14 = sizes[desc->type[1]];
        gqr6 = types[desc->type[0]] | (desc->frac[0] << 8);
        gqr7 = types[desc->type[1]] | (normalFrac[desc->type[1]] << 8);
        gqr6 |= gqr6 << 16;
        gqr7 |= gqr7 << 16;
        job.unk18 = desc->frac[1] != 0 ? job.unk14 * 6 : 0;
    } else {
        job.componentSize = 4;
        job.unk14 = 4;
        job.unk18 = 0;
    }
    /* The GQRs are special registers C cannot reach. */
    asm {
        mfspr gqr, GQR5
    }
    savedGqr5 = gqr;
    asm {
        mtspr GQR5, gqr5
        mtspr GQR6, gqr6
        mtspr GQR7, gqr7
    }
    switch (skin->maxWeights) {
    case 1: {
        R2V3d *srcNrm = srcNormals;
        R2V3d *dstNrm = dstNormals;
        R2V3d *srcPos = srcPositions;
        R2V3d *dstPos = dstPositions;
        const R2Matrix *matrix;
        s32 i;

        for (i = 0; i < numVertices; i++) {
            matrix = &matrices[(u8)skin->indices[i]];
            fn_80482458(dstPos, srcPos, matrix);
            fn_80482504(dstNrm, srcNrm, matrix);
            srcPos++;
            dstPos++;
            srcNrm++;
            dstNrm++;
        }
        break;
    }
    case 2:
        fn_80451080(matrices, skin, &job);
        break;
    case 3:
        fn_804513C4(matrices, skin, &job);
        break;
    case 4:
        fn_804517C8(matrices, skin, &job);
        break;
    }
    gqr = savedGqr5;
    asm {
        mtspr GQR5, gqr
    }
    DCFlushRange(dstPositions, ((numVertices * (job.componentSize * 3) + 31) & ~31) +
                                   numVertices * (job.unk18 + job.unk14 * 3));
    fn_80394F2C();
}

/* Instance callback of the skinned atomic pipeline. */
R2Atomic *fn_8044D924(void *object, R2ResEntry **instance) {
    R2Atomic *atomic = object;
    R2Geometry *geometry = atomic->geometry;
    R2Skin *skin = fn_8044CCAC(geometry);
    void *owner;
    R2ResEntry **ownerRef;

    if (geometry->numMorphTargets != 1) {
        owner = atomic;
        ownerRef = &atomic->repEntry;
    } else {
        owner = geometry;
        ownerRef = &geometry->repEntry;
    }
    if (skin->maxWeights > 1 || skin->unk2C == 3) {
        if (geometry->flags & 0x02000000) {
            if (lbl_805EDDD8 == 1) {
                *instance = fn_8044F9E4(geometry, owner, ownerRef);
            } else {
                *instance = fn_8046C0D4(geometry, owner, ownerRef);
            }
        } else {
            *instance = fn_8046C0D4(geometry, owner, ownerRef);
        }
    } else {
        if (geometry->flags & 0x02000000) {
            if (lbl_805EDDD8 == 1) {
                *instance = fn_8044F9E4(geometry, owner, ownerRef);
            } else {
                *instance = fn_80450938(geometry, owner, ownerRef);
            }
        } else {
            *instance = fn_80450938(geometry, owner, ownerRef);
        }
    }
    geometry->lockedSinceLastInst = 0;
    return atomic;
}

/* Reinstance callback: skins the vertices on the CPU (more than one weight) or uploads the
 * bone matrices. */
R2Atomic *fn_8044DA3C(void *object, R2ResEntry **repEntry) {
    R2SkinInstance *instance;
    R2Atomic *atomic = object;
    R2Geometry *geometry;
    R2Skin *skin;
    R2Geometry *owner;
    void **positions;
    void **normals;
    void *savedPositions;
    void *savedNormals;

    geometry = atomic->geometry;
    skin = SKIN_OF(geometry);
    if (skin->maxWeights > 1 || skin->unk2C == 3) {
        instance = &((R2SkinResEntry *)*repEntry)->instance;
        owner = (R2Geometry *)(*repEntry)->owner;

        if (owner->object.type == 1) {
            R2SkinAtomic *data = SKIN_ATOMIC(owner);
            positions = &data->positions;
            normals = &data->normals;
        } else {
            positions = &skin->positions;
            normals = &skin->normals;
        }
        if (*positions == NULL) {
            if (!(geometry->flags & 0x01000000)) {
                fn_80463840(atomic, repEntry);
            }
            *positions = instance->positions;
            instance->positions = NULL;
            if (geometry->flags & 0x10) {
                *normals = instance->normals;
                instance->normals = NULL;
            }
        } else if (!(geometry->flags & 0x01000000)) {
            savedPositions = instance->positions;
            instance->positions = *positions;
            if (geometry->flags & 0x10) {
                savedNormals = instance->normals;
                instance->normals = *normals;
                fn_80463840(atomic, repEntry);
                instance->normals = savedNormals;
            } else {
                fn_80463840(atomic, repEntry);
            }
            instance->positions = savedPositions;
        }
        if (!fn_8044CF68(skin, atomic, instance, repEntry)) {
            return NULL;
        }
        fn_8044D344(lbl_8056D708.matrixCache, skin, RwFrameGetLTM(atomic->object.parent),
                    SKIN_ATOMIC(atomic)->hierarchy);
        if (geometry->flags & 0x10) {
            fn_8044D6E8(skin, lbl_8056D708.matrixCache, *positions, *normals, instance->positions,
                        instance->normals, VERTEX_DESC(geometry), geometry->numVertices);
        } else {
            fn_8044D554(skin, lbl_8056D708.matrixCache, *positions, instance->positions,
                        VERTEX_DESC(geometry), geometry->numVertices);
        }
    } else {
        fn_8044D344(lbl_8056D708.matrixCache, skin, RwFrameGetLTM(atomic->object.parent),
                    SKIN_ATOMIC(atomic)->hierarchy);
    }
    return object;
}

/* fn_8044DC4C and fn_8044DD1C are inlined into fn_8044DE74 below and also emitted out of line. */
#pragma auto_inline on

/* Loads a matrix of the palette into GX position (and normal) matrix memory: transposed to GX's
 * three rows, with x and z negated. */
void fn_8044DC4C(R2Matrix *matrix, s32 id, s32 normals) {
    f32 mtx[3][4];

    mtx[0][0] = -matrix->right.x;
    mtx[0][1] = -matrix->up.x;
    mtx[0][2] = -matrix->at.x;
    mtx[0][3] = -matrix->pos.x;
    mtx[1][0] = matrix->right.y;
    mtx[1][1] = matrix->up.y;
    mtx[1][2] = matrix->at.y;
    mtx[1][3] = matrix->pos.y;
    mtx[2][0] = -matrix->right.z;
    mtx[2][1] = -matrix->up.z;
    mtx[2][2] = -matrix->at.z;
    mtx[2][3] = -matrix->pos.z;
    fn_803991E8(mtx, id);
    if (normals) {
        fn_80399238(mtx, id);
    }
}

/* Loads the bone matrices one mesh of a split skin uses, run by run. */
void fn_8044DD1C(R2Skin *skin, u32 meshIndex, s32 normals) {
    const u8 *counts = (const u8 *)skin->split.meshRLECount;
    u32 start = counts[meshIndex * 2] & 0x7F;
    u32 numRuns = counts[meshIndex * 2 + 1];
    u32 id = 0;
    u8 i;

    for (i = 0; i < numRuns; i++) {
        const R2SkinRLE *run = (const R2SkinRLE *)skin->split.meshRLE + i + start;
        u32 bone = run->start;
        u32 count = run->length;
        u32 j;

        for (j = 0; j < count; j++) {
            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + bone, id, normals);
            id += 3;
            bone++;
        }
    }
}

#pragma auto_inline reset

/* Render callback: sets up the vertex format and the lighting, then draws the display list of
 * every mesh, loading the bone matrices of split skins mesh by mesh. */
R2Atomic *fn_8044DE74(R2Atomic *atomic, R2GxNodeData *node) {
    R2SkinInstance *instance = &node->resEntry->instance;
    R2DisplayList *list;
    R2Matrix *ltm;
    R2Skin *skin;
    R2GxLightCallback callback;
    u32 remaining;
    R2Mesh *mesh;

    list = (R2DisplayList *)&instance->normals + (instance->numArrays - 1);
    node->resEntry->instance.token = lbl_805EDF40;
    ltm = RwFrameGetLTM(atomic->object.parent);
    fn_80462C30(VERTEX_DESC(atomic->geometry), node);
    skin = fn_8044CCAC(atomic->geometry);
    if (skin->maxWeights > 1 || skin->unk2C == 3) {
        fn_804950AC(ltm, (node->flags >> 4) & 1);
    } else {
        fn_80394500(0, 1);
    }
    if (VERTEX_DESC(atomic->geometry) == NULL) {
        fn_80462E1C(atomic->geometry);
    }
    callback = (R2GxLightCallback)fn_804655D4(node->flags, node->unk20, node->unk1C,
                                              instance->flags & 1);
    remaining = node->meshHeader->numMeshes;
    mesh = (R2Mesh *)(node->meshHeader + 1);
    if (skin->maxWeights == 1 && skin->split.numMeshes == 0) {
        u32 id = 0;
        u32 i;

        for (i = 0; i < skin->numUsedBones; i++) {
            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,
                        (node->flags >> 4) & 1);
            id += 3;
        }
    }
    if (node->flags & 0x84) {
        while (remaining-- != 0) {
            R2Texture *texture = mesh->material->texture;

            fn_80499C38(texture, 0);
            if (texture != NULL && texture->raster != NULL) {
                fn_80497778((RASTER_EXT(texture->raster->parent)->flags & 1) ^ 1);
            } else {
                fn_80497778(1);
            }
            if (callback != NULL) {
                callback(node->lighting, &mesh->material->color,
                         mesh->material->surfaceProps.ambient);
            }
            if (skin->maxWeights == 1 && skin->split.numMeshes != 0) {
                fn_8044DD1C(skin, node->meshHeader->numMeshes - (remaining + 1),
                            (node->flags >> 4) & 1);
            }
            fn_80399000(list->data, list->size);
            list++;
            mesh++;
        }
    } else {
        fn_80497778(1);
        while (remaining-- != 0) {
            if (callback != NULL) {
                callback(node->lighting, &mesh->material->color,
                         mesh->material->surfaceProps.ambient);
            }
            if (skin->maxWeights == 1 && skin->split.numMeshes != 0) {
                fn_8044DD1C(skin, node->meshHeader->numMeshes - (remaining + 1),
                            (node->flags >> 4) & 1);
            }
            fn_80399000(list->data, list->size);
            list++;
            mesh++;
        }
    }
    return atomic;
}

/* Sorts every vertex's weights in decreasing order (with its bone indices) and, for more than one
 * weight per vertex, packs them for the CPU skinning: the weights scaled to 128 so that they sum
 * to 128, then the indices, a byte each. */
R2Skin *fn_8044E408(R2Skin *skin, u32 numVertices) {
    u32 i;
    u32 j;
    u32 k;
    u32 m;
    u8 *packed;
    u32 total;
    u32 n;

    skin->positions = NULL;
    skin->normals = NULL;
    skin->packedWeights = NULL;
    skin->packedIndices = NULL;
    for (i = 0; i < numVertices; i++) {
        for (j = 0; j < 3; j++) {
            for (k = 1; k < 4 - j; k++) {
                if (((f32 *)skin->weights + i * 4 + j)[k] > ((f32 *)skin->weights + i * 4 + j)[0]) {
                    f32 swap = ((f32 *)skin->weights + i * 4 + j)[0];
                    u32 a;
                    u32 b;

                    ((f32 *)skin->weights + i * 4 + j)[0] = ((f32 *)skin->weights + i * 4 + j)[k];
                    ((f32 *)skin->weights + i * 4 + j)[k] = swap;
                    a = (skin->indices[i] >> ((j + k) * 8)) & 0xFF;
                    b = (skin->indices[i] >> (j * 8)) & 0xFF;
                    skin->indices[i] &= ~(0xFF << (j * 8));
                    skin->indices[i] |= a << (j * 8);
                    skin->indices[i] &= ~(0xFF << ((j + k) * 8));
                    skin->indices[i] |= b << ((j + k) * 8);
                }
            }
        }
    }
    if (skin->maxWeights > 1) {
        skin->packedWeights =
            lbl_805F15B4->memAlloc(numVertices * (skin->maxWeights * 2) + 3, SKIN_HINT);
        packed = skin->packedWeights;
        for (i = 0; i < numVertices; i++) {
            total = 0;
            for (m = 0; m < skin->maxWeights; m++) {
                *packed = (u8)(128.0f * ((f32 *)skin->weights + i * 4)[m]);
                total += *packed++;
            }
            if ((u8)total < 0x80) {
                for (k = 0; k < skin->maxWeights; k++) {
                    total++;
                    *(packed - (skin->maxWeights - k)) += 1;
                    if ((u8)total == 0x80) {
                        break;
                    }
                }
            }
        }
        skin->packedIndices = skin->packedWeights + skin->maxWeights * numVertices;
        skin->packedIndices = (u8 *)(((u32)skin->packedIndices + 3) & ~3);
        packed = skin->packedIndices;
        for (i = 0; i < numVertices; i++) {
            for (n = 0; n < skin->maxWeights; n++) {
                *packed++ = skin->indices[i] >> (n * 8);
            }
        }
    }
    return skin;
}

/* Native skin data of a geometry being prepared. */
R2Geometry *fn_8044E6BC(R2Geometry *geometry) {
    R2Skin *skin = SKIN_OF(geometry);

    if (skin != NULL) {
        if (geometry->flags & 0x01000000) {
            if (geometry->flags & 0x10) {
                geometry->lockedSinceLastInst |= 6;
            } else {
                geometry->lockedSinceLastInst |= 2;
            }
            skin->positions = NULL;
            skin->normals = NULL;
        } else if (fn_8044E408(skin, geometry->numVertices) == NULL) {
            return NULL;
        }
    }
    return geometry;
}

/* Frees the packed weights of a geometry's skin. */
R2Geometry *fn_8044E758(R2Geometry *geometry) {
    R2Skin *skin = SKIN_OF(geometry);

    if (skin->packedWeights != NULL) {
        lbl_805F15B4->memFree(skin->packedWeights);
        skin->packedWeights = NULL;
        skin->packedIndices = NULL;
    }
    skin->positions = NULL;
    skin->normals = NULL;
    return geometry;
}

#pragma auto_inline on

/* Stream size of a geometry's native skin data. The vertex arrays the skin kept are handed back
 * to the geometry's instance first. */
s32 fn_8044E7D0(const R2Geometry *geometry) {
    R2Skin *skin = SKIN_OF(geometry);
    s32 size = skin->numUsedBones + 0x14;

    if (skin->maxWeights > 1) {
        size += geometry->numVertices * (skin->maxWeights * 2);
    }
    size += skin->numBones * 64;
    if (skin->positions != NULL) {
        R2SkinInstance *instance = &((R2SkinResEntry *)geometry->repEntry)->instance;

        RES_OF(instance->positions)->entry.ownerRef = NULL;
        instance->positions = skin->positions;
        if (geometry->flags & 0x10) {
            instance->normals = skin->normals;
        }
        geometry->repEntry->destroyNotify = fn_8046288C;
        skin->positions = NULL;
        skin->normals = NULL;
    }
    size += fn_8044BDBC(skin);
    return size;
}

#pragma auto_inline reset

/* Writes a geometry's native skin data. */
void *fn_8044E89C(void *stream, const R2Geometry *geometry) {
    s32 numVertices;
    u32 maxWeights;
    R2Skin *skin;
    s32 format = 6;
    u32 header;

    if (!fn_8047CEF0(stream, 1, fn_8044E7D0(geometry) - 12, 0x37002, 0x37)) {
        return NULL;
    }
    if (!fn_8047D458(stream, &format, sizeof(s32))) {
        return NULL;
    }
    numVertices = geometry->numVertices;
    skin = SKIN_OF(geometry);
    maxWeights = skin->maxWeights;
    header = ((maxWeights & 0xFF) << 16) | ((skin->numUsedBones & 0xFF) << 8) |
             (skin->numBones & 0xFF);
    if (!fn_8047D458(stream, &header, sizeof(u32))) {
        return NULL;
    }
    if (!fn_80480ED0(stream, skin->usedBones, skin->numUsedBones)) {
        return NULL;
    }
    if (skin->maxWeights > 1) {
        u32 size = maxWeights * numVertices;

        if (!fn_80480ED0(stream, skin->packedIndices, size)) {
            return NULL;
        }
        if (!fn_80480ED0(stream, skin->packedWeights, size)) {
            return NULL;
        }
    }
    if (!fn_80480ED0(stream, skin->matrices, skin->numBones << 6)) {
        return NULL;
    }
    if (!fn_8044BB18(stream, skin)) {
        return NULL;
    }
    return stream;
}

/* Reads a geometry's native skin data. */
void *fn_8044EAD0(void *stream, R2Geometry *geometry) {
    s32 numVertices;
    R2Skin *skin;
    R2Error error;
    u32 version;
    u32 length;
    u32 header;
    s32 format;

    if (!fn_8047CF50(stream, 1, &length, &version)) {
        return NULL;
    }
    if (version < 0x35000 || version > 0x37002) {
        error.pluginID = 0x116;
        error.errorCode = fn_8047DC28(0x80000004, version);
        fn_8047DB84(&error);
        return NULL;
    }
    if (!fn_8047D868(stream, &format, sizeof(s32))) {
        return NULL;
    }
    if (format != 6) {
        return NULL;
    }
    skin = lbl_805F15B4->freeListAlloc(lbl_8056D708.freeList, SKIN_HINT);
    memset(skin, 0, sizeof(R2Skin));
    if (!fn_8047D868(stream, &header, sizeof(u32))) {
        return NULL;
    }
    skin->numBones = header & 0xFF;
    skin->numUsedBones = (header >> 8) & 0xFF;
    skin->maxWeights = (header >> 16) & 0xFF;
    numVertices = geometry->numVertices;
    length -= 8;
    if (skin->maxWeights > 1) {
        skin->packedWeights = lbl_805F15B4->memAlloc(length + 5, SKIN_HINT);
        skin->packedIndices = skin->packedWeights + skin->maxWeights * numVertices;
        skin->packedIndices = (u8 *)(((u32)skin->packedIndices + 3) & ~3);
        skin->matrices = (R2Matrix *)(skin->packedIndices + skin->maxWeights * numVertices);
        skin->matrices = (R2Matrix *)(((u32)skin->matrices + 3) & ~3);
        skin->usedBones = (u8 *)(skin->matrices + skin->numBones);
        length = skin->numUsedBones;
        if (fn_80480D4C(stream, skin->usedBones, length) != length) {
            return NULL;
        }
        length = skin->maxWeights * numVertices;
        if (fn_80480D4C(stream, skin->packedIndices, length) != length) {
            return NULL;
        }
        length = skin->maxWeights * numVertices;
        if (fn_80480D4C(stream, skin->packedWeights, length) != length) {
            return NULL;
        }
        length = skin->numBones << 6;
        if (fn_80480D4C(stream, skin->matrices, length) != length) {
            return NULL;
        }
    } else {
        skin->packedWeights = lbl_805F15B4->memAlloc(length + 3, SKIN_HINT);
        skin->matrices = (R2Matrix *)skin->packedWeights;
        skin->matrices = (R2Matrix *)(((u32)skin->matrices + 3) & ~3);
        skin->usedBones = (u8 *)(skin->matrices + skin->numBones);
        length = skin->numUsedBones;
        if (fn_80480D4C(stream, skin->usedBones, length) != length) {
            return NULL;
        }
        length = skin->numBones << 6;
        if (fn_80480D4C(stream, skin->matrices, length) != length) {
            return NULL;
        }
    }
    if (!fn_8044BBFC(stream, skin)) {
        return NULL;
    }
    fn_8044CCC0(geometry, skin);
    return stream;
}

/* Stream size of a skinned atomic: nothing is written. The vertex arrays the atomic kept are
 * handed back to its instance first. */
s32 fn_8044EE3C(const R2Atomic *atomic) {
    R2SkinAtomic *data = SKIN_ATOMIC(atomic);

    if (data->positions != NULL) {
        R2SkinInstance *instance = &((R2SkinResEntry *)atomic->repEntry)->instance;

        RES_OF(instance->positions)->entry.ownerRef = NULL;
        instance->positions = data->positions;
        if (atomic->geometry->flags & 0x10) {
            instance->normals = data->normals;
        }
        atomic->repEntry->destroyNotify = fn_8046288C;
        data->positions = NULL;
        data->normals = NULL;
    }
    return 0;
}

struct RwCpp14Descriptor {
    u32 data;
    u32 type;
    s8 links[16];
};

static inline u32 RwCpp14ValueType(u32 value) {
    u32 type = 2;
    if (value >= 0xFF) {
        type = 3;
    }
    return type;
}

u32 fn_8044EEAC(u32 *object, u32 *outObject, u32 *outValues) {
    if (*(u32 *)((u8 *)object + lbl_805F1520) == 0) fn_80462E1C(object);

    { struct RwCpp14Descriptor entries[16];
    u32 *context = (u32 *)object[0x17];
    u32 streams = 1;
    entries[0].data = context[5];
    entries[0].type = 8;
    entries[0].links[0] = -1;
    if ((object[2] & 0x10) != 0) {
        entries[1].data = context[6];
        entries[1].type = 8;
        entries[1].links[0] = -1;
        streams = 2;
    }
    if ((object[2] & 0x8) != 0) {
        entries[streams].data = object[0x0C];
        entries[streams].type = 4;
        entries[streams].links[0] = -1;
        streams++;
    }
    if ((object[2] & 0x84) != 0) {
        { u32 i; for (i = 0; (s32)i < (s32)object[7]; i++) {
            entries[streams + i].data = object[0x0D + i];
            entries[streams + i].type = 7;
            entries[streams + i].links[0] = -1;
        } }
        streams += object[7];
    }

    { u32 *record = (u32 *)fn_8044CCAC((const R2Geometry *)object);
    u32 base = streams;
    if (record[4] > 1) {
        entries[base].data = record[10];
        switch (record[4]) {
        case 1: entries[base].type = 1; break;
        case 2: entries[base].type = 2; break;
        case 3: entries[base].type = 3; break;
        case 4: entries[base].type = 4; break;
        default: entries[base].type = 0; break;
        }
        entries[base + 1].data = record[9];
        entries[base + 1].type = entries[base].type;
        entries[base].links[0] = -1;
        entries[base + 1].links[0] = -1;
    } else {
        entries[base].data = record[5];
        entries[base].type = 4;
        entries[base + 1].data = record[6];
        entries[base + 1].type = 9;
        entries[base].links[0] = -1;
        entries[base + 1].links[0] = -1;
    }
    streams += 2;

    if ((object[2] & 0x10) != 0) {
        entries[streams - 2].links[0] = 0;
        entries[streams - 2].links[1] = 1;
        entries[streams - 2].links[2] = (s8)(streams - 1);
        entries[streams - 2].links[3] = -1;
        entries[streams - 1].links[0] = 0;
        entries[streams - 1].links[1] = 1;
        entries[streams - 1].links[2] = (s8)(streams - 2);
        entries[streams - 1].links[3] = -1;
    } else {
        entries[streams - 2].links[0] = 0;
        entries[streams - 2].links[1] = (s8)(streams - 1);
        entries[streams - 2].links[2] = -1;
        entries[streams - 1].links[0] = 0;
        entries[streams - 1].links[1] = (s8)(streams - 2);
        entries[streams - 1].links[2] = -1;
    }

    { u32 *indices = fn_80466194((u32 *)entries, streams, object[5]);
    if (indices == NULL) return 0;
    { u32 *packed = fn_80465ED4(indices, (u8 *)entries, streams, object[5]);
    *outObject = (u32)packed;
    if (packed == NULL) {
        lbl_805F15B4->memFree(indices);
        return 0;
    }

    { u32 vertices = *(u16 *)((u8 *)object[0x15] + 4);
    u32 customStreams = streams - 2;
    u32 rowBytes = vertices * 4;
    u32 tableBytes = customStreams * rowBytes;
    u32 *table = (u32 *)lbl_805F15B4->memAlloc(tableBytes, 0x30116);
    if (table == NULL) {
        lbl_805F15B4->memFree(packed);
        lbl_805F15B4->memFree(indices);
        return 0;
    }
    memset(table, 0, tableBytes);
    { u32 vertex; for (vertex = 0; vertex < vertices; vertex++) {
        u32 *source = (u32 *)((u8 *)object[0x15] + vertex * 0xC);
        { u32 stream; for (stream = 0; stream < customStreams; stream++) {
            table[vertex * customStreams + stream] = source[4];
        } }
    } }

    { u32 *result = (u32 *)lbl_805F15B4->memAlloc(rowBytes, 0x30116);
    *outValues = (u32)result;
    if (result == NULL) {
        lbl_805F15B4->memFree(table);
        lbl_805F15B4->memFree(packed);
        lbl_805F15B4->memFree(indices);
        return 0;
    }

    { u32 vertex; for (vertex = 0; vertex < vertices; vertex++) {
        u32 *source = (u32 *)((u8 *)object[0x15] + vertex * 0xC);
        u32 value = fn_80465CDC(indices, table + vertex * customStreams, customStreams, source[5]);
        result[vertex] = value;
        if (value == 0) {
            { s32 i; for (i = (s32)vertex; i >= 0; i--) {
                lbl_805F15B4->memFree((void *)result[i]);
            } }
            lbl_805F15B4->memFree(table);
            lbl_805F15B4->memFree(packed);
            lbl_805F15B4->memFree(indices);
            return 0;
        }
    } }
    lbl_805F15B4->memFree(table);
    lbl_805F15B4->memFree(indices);
    return 1;
 } } } } } }}



u32 fn_8044F4D0(u32 *object, u32 *table) {
    u32 *record = (u32 *)fn_8044CCAC((const R2Geometry *)object);
    u8 *format = *(u8 **)((u8 *)object + lbl_805F1520);
    if (format == NULL) format = (u8 *)fn_80462E1C(record);

    fn_8046FC1C(skinVertexFormat);
    fn_8046FC48(skinVertexFormat, 0);
    if (record[4] == 1) fn_8046FF34(skinVertexFormat, 0, 1);
    fn_8046FC50(skinVertexFormat, 9, 1, format[0], format[0xC]);

    { u32 value = table[1];
    fn_8046FF34(skinVertexFormat, 9, RwCpp14ValueType(value));
    { u32 index = 1;
    if ((object[2] & 0x10) != 0) {
        if (format[0xD] != 0) {
            fn_8046FC50(skinVertexFormat, 0x19, 1, format[1], 0);
            value = table[index * 2 + 1];
            fn_8046FF34(skinVertexFormat, 0x19, RwCpp14ValueType(value));
        } else {
            fn_8046FC50(skinVertexFormat, 0xA, 0, format[1], 0);
            value = table[index * 2 + 1];
            fn_8046FF34(skinVertexFormat, 0xA, RwCpp14ValueType(value));
        }
        index = 2;
    }

    if ((object[2] & 0x8) != 0) {
        u32 byte = format[0xA];
        fn_8046FC50(skinVertexFormat, 0xB, (2 - byte) >> 31, byte, 0);
        value = table[index * 2 + 1];
        fn_8046FF34(skinVertexFormat, 0xB, RwCpp14ValueType(value));
        index++;
    }

    if ((object[2] & 0x84) != 0) {
        u32 *entry = table + index * 2;
        { u32 i; for (i = 0; (s32)i < (s32)object[7]; i++) {
            fn_8046FC50(skinVertexFormat, i + 0xD, 1, format[i + 2], format[i + 0xE]);
            value = entry[1];
            fn_8046FF34(skinVertexFormat, i + 0xD, RwCpp14ValueType(value));
            entry += 2;
            index++;
        } }
    }
    fn_8047046C(skinVertexFormat, index & 0xFF);
    return (u32)skinVertexFormat;
 } }}

/* Maps a mesh's vertex indices to bone slots: for every index, three times the slot of the
 * vertex's first bone in the mesh's bone list (the bones of the split's runs for the mesh, or the
 * skin's used bones), in a block of its own. */
u16 *fn_8044F740(R2Skin *skin, const u16 *indices, const u32 *vertexBones, s32 numIndices,
                 u32 meshIndex) {
    u16 *result;
    s32 i;

    if (skin->split.numMeshes != 0) {
        u8 bones[10];
        u8 *cursor = bones;
        u8 *meshes = (u8 *)skin->split.meshRLECount;
        u32 first = (meshes[meshIndex * 2] & 0x7F) * 2;
        s32 numRuns = meshes[meshIndex * 2 + 1];
        s32 k;

        for (k = 0; k < numRuns; k++) {
            R2SkinRLE *run = (R2SkinRLE *)((u8 *)(skin->split.meshRLE + k) + first);
            u8 start = run->start;
            u8 length = run->length;
            u8 j;

            for (j = 0; j < length; j++) {
                *cursor++ = start + j;
            }
        }
        result = lbl_805F15B4->memAlloc(numIndices * 2, SKIN_HINT);
        for (i = 0; i < numIndices; i++) {
            u32 b;

            for (b = 0; b < 10; b++) {
                if (bones[b] == (u8)vertexBones[indices[i]]) {
                    result[i] = b * 3;
                    break;
                }
            }
        }
    } else {
        result = lbl_805F15B4->memAlloc(numIndices * 2, SKIN_HINT);
        for (i = 0; i < numIndices; i++) {
            u32 b;

            for (b = 0; b < skin->numUsedBones; b++) {
                if (skin->usedBones[b] == (u8)vertexBones[indices[i]]) {
                    result[i] = b * 3;
                    break;
                }
            }
        }
    }
    return result;
}

R2ResEntry *fn_8044F9E4(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {
    u32 *object = (u32 *)geometry;
    u32 arg2 = (u32)owner;
    u32 *out = (u32 *)ownerRef;
{
    u32 packedStorage;
    u32 valuesStorage;
    fn_8044EEAC(object, &packedStorage, &valuesStorage);
    { u32 *packed = (u32 *)packedStorage;
    u32 *values = (u32 *)valuesStorage;
    u32 context = fn_8044F4D0(object, packed);

    u32 second[52];
    u32 streams = 1;
    u32 optional = 1;
    second[9] = packed[1];
    second[35] = packed[0];
    if ((object[2] & 0x10) != 0) {
        second[9 + optional] = packed[optional * 2 + 1];
        second[35 + optional] = packed[optional * 2];
        optional++;
        streams++;
    }
    if ((object[2] & 0x8) != 0) {
        second[9 + optional] = packed[optional * 2 + 1];
        second[35 + optional] = packed[optional * 2];
        optional++;
        streams++;
    }
    if ((object[2] & 0x84) != 0) {
        u32 i = 0;
        u32 *packedPair = packed + 8;
        u32 *secondA = second + 13;
        u32 *secondB = second + 39;
        for (; i + 8 <= object[7]; i += 8) {
            { u32 j; for (j = 0; j < 8; j++) {
                secondA[j] = packedPair[j * 2 + 1];
                secondB[j] = packedPair[j * 2];
            } }
            secondA += 8;
            secondB += 8;
            packedPair += 16;
            streams += 8;
        }
        for (; i < object[7]; i++) {
            *secondA++ = packedPair[1];
            *secondB++ = packedPair[0];
            packedPair += 2;
            streams++;
        }
    }

    { u32 base = fn_8046EE8C(context);
    u32 vertices = *(u16 *)((u8 *)object[0x15] + 4);
    u32 stride = (object[2] & 1) != 0 ? 0x98 : 0x90;
    u32 size = base + vertices * 8 + 0x1F;
    { u32 i; for (i = 0; i < vertices; i++) {
        u32 *descriptor = (u32 *)((u8 *)object[0x15] + i * 0xC);
        if ((object[2] & 1) != 0) {
            u32 tempA;
            u32 tempB;
            fn_8046D8C8(*(u32 *)values[i], descriptor[5], &tempA, &tempB, 1);
            size += fn_8046B094(context, tempA, tempB);
        } else {
            size += fn_8046B094(context, 1, descriptor[5]);
        }
    } }
    size += fn_8046EEA0(context, second);

    { u32 *block = (u32 *)lbl_805F15B4->memAlloc(size + 0x18, 0x30116);
    block[0] = 0;
    block[1] = 0;
    block[2] = size;
    block[3] = arg2;
    block[4] = (u32)out;
    block[5] = (u32)fn_8046288C;
    *out = (u32)block;
    { u8 *payload = (u8 *)(block + 6);
    memset(payload, 0, size);
    *(u16 *)(payload + 0) = lbl_805F1678;
    *(u16 *)(payload + 2) = *(u16 *)((u8 *)object[0x15] + 6);
    *(u32 *)(payload + 4) = 0;

    if ((object[2] & 0x8) != 0) {
        u8 *format = *(u8 **)((u8 *)object + lbl_805F1520);
        if (format == NULL) {
            *(u32 *)(payload + 4) &= ~1;
            { u8 *bytes = (u8 *)object[0x0C];
            { s32 i; for (i = 0; i < (s32)object[5]; i++) {
                if (bytes[i * 4 + 3] < 0xFF) {
                    *(u32 *)(payload + 4) |= 1;
                    break;
                }
            } }
         }} else if (format[0xA] > 2) {
            *(u32 *)(payload + 4) |= 1;
        } else {
            *(u32 *)(payload + 4) &= ~1;
        }
    }

    { u8 *data = payload + base;
    u8 *end = (u8 *)(((u32)data + vertices * 8 + 0x1F) & ~0x1F);
    u32 *record = (u32 *)fn_8044CCAC((const R2Geometry *)object);
    u32 descriptorOffset = 0;
    u32 valuesIndex = 0;
    u8 *currentData = data;
    { u32 vertex; for (vertex = 0; vertex < vertices; vertex++) {
        u32 *descriptor = (u32 *)((u8 *)object[0x15] + descriptorOffset);
        u32 tempA;
        u32 tempB;
        if ((object[2] & 1) != 0) {
            fn_8046D8C8(*(u32 *)values[valuesIndex / 4], descriptor[5], &tempA, &tempB, 1);
        } else {
            tempA = descriptor[5];
            tempB = 1;
        }
        { u32 part = fn_8046B094(context, tempA, tempB);
        fn_8046B0E0(currentData, vertex, part, end);

        { u32 *vertexValues = (u32 *)values[valuesIndex / 4];
        u32 *lookup = NULL;
        if (record[4] <= 1) {
            u32 streamIndex = 1;
            if ((object[2] & 0x10) != 0) streamIndex++;
            if ((object[2] & 0x8) != 0) streamIndex++;
            if ((object[2] & 0x84) != 0) streamIndex += object[7];
            lookup = (u32 *)fn_8044F740((R2Skin *)record, (u16 *)vertexValues[0],
                                        (u32 *)packed[streamIndex], descriptor[5], vertex);
        }
        if (*(u32 *)((u8 *)object + lbl_805F1520) == 0) {
            fn_80462E1C(lookup);
        }
        if (lookup != NULL) {
            second[0] = (u32)lookup;
        }
        second[9] = vertexValues[0];
        if ((object[2] & 0x10) != 0) {
            second[10] = vertexValues[1];
        }
        if ((object[2] & 0x8) != 0) {
            second[11] = vertexValues[2];
        }
        if ((object[2] & 0x84) != 0) {
            u32 i = 0;
            u32 *valuesPair = vertexValues + 4;
            u32 *secondValues = second + 13;
            for (; i + 8 <= (u8)object[7]; i += 8) {
                { u32 j; for (j = 0; j < 8; j++) {
                    secondValues[j] = valuesPair[j];
                } }
                secondValues += 8;
                valuesPair += 8;
            }
            for (; i < (u8)object[7]; i++) {
                *secondValues++ = *valuesPair++;
            }
        }
        { void *acbc = fn_8046ACBC(context);
        fn_8046E594(context, currentData, second, descriptor[5], object[2] & 1, acbc, 1, stride, 0);
        if (lookup != NULL) {
            lbl_805F15B4->memFree(lookup);
        }
        end += part;
        currentData += 8;
        descriptorOffset += 0xC;
        valuesIndex += 4;
     } } }} }

    fn_8046F208(context, payload, second, (u32)end);
    fn_8046F6CC(context, payload, second, 0, 0);
    if (record[4] > 1) {
        u32 streamIndex = 1;
        if ((object[2] & 0x10) != 0) streamIndex++;
        if ((object[2] & 0x8) != 0) streamIndex++;
        if ((object[2] & 0x84) != 0) streamIndex += object[7];
        memcpy((void *)record[10], (void *)packed[streamIndex], record[4] * packed[streamIndex + 1]);
        memcpy((void *)record[9], (void *)packed[streamIndex + 2], record[4] * packed[streamIndex + 3]);
    }
    object[5] = packed[1];
    DCFlushRange(payload, size);
    fn_80394F2C();
    { u32 i; for (i = 0; i < vertices; i++) {
        lbl_805F15B4->memFree((void *)values[i]);
    } }
    lbl_805F15B4->memFree(values);
    lbl_805F15B4->memFree(packed);
    return (R2ResEntry *)block;
 } } } } }}
}

u32 fn_80450448(u32 *object) {
    u32 value = object[5];
    u8 *format = *(u8 **)((u8 *)object + lbl_805F1520);
    if (format == NULL) format = (u8 *)fn_80462E1C(object);

    fn_8046FC1C(skinVertexFormat);
    fn_8046FC48(skinVertexFormat, 0);
    fn_8046FF34(skinVertexFormat, 0, 1);
    fn_8046FC50(skinVertexFormat, 9, 1, format[0], format[0xC]);
    fn_8046FF34(skinVertexFormat, 9, RwCpp14ValueType(value));

    { u32 index = 1;
    if ((object[2] & 0x10) != 0) {
        if (format[0xD] != 0) {
            fn_8046FC50(skinVertexFormat, 0x19, 1, format[1], 0);
            fn_8046FF34(skinVertexFormat, 0x19, RwCpp14ValueType(value));
        } else {
            fn_8046FC50(skinVertexFormat, 0xA, 0, format[1], 0);
            fn_8046FF34(skinVertexFormat, 0xA, RwCpp14ValueType(value));
        }
        index = 2;
    }
    if ((object[2] & 0x8) != 0) {
        u32 byte = format[0xA];
        fn_8046FC50(skinVertexFormat, 0xB, (2 - byte) >> 31, byte, 0);
        fn_8046FF34(skinVertexFormat, 0xB, RwCpp14ValueType(value));
        index++;
    }
    if ((object[2] & 0x84) != 0) {
        { u32 i; for (i = 0; (s32)i < (s32)object[7]; i++) {
            fn_8046FC50(skinVertexFormat, i + 0xD, 1, format[i + 2], format[i + 0xE]);
            fn_8046FF34(skinVertexFormat, i + 0xD, RwCpp14ValueType(value));
            index++;
        } }
    }
    fn_8047046C(skinVertexFormat, index & 0xFF);
    return (u32)skinVertexFormat;
 }}

u32 fn_8045066C(u32 *object, u32 *descriptor, u32 index) {
    u32 count = descriptor[1];
    u16 *output;
    u16 *entries = (u16 *)descriptor[0];
    u32 *table = (u32 *)object[5];
    if (object[13] != 0) {
        u8 local[0x28];
        u32 written = 0;
        u8 *source = (u8 *)object[16];
        u32 pair = index * 2;
        u32 first = source[pair];
        u32 outerCount = source[pair + 1];
        u32 tableOffset = (first & 0x7F) * 2;
        { u32 outer; for (outer = 0; outer < outerCount; outer++) {
            u8 *entry = (u8 *)object[17] + outer * 2 + tableOffset;
            u32 base = entry[0];
            u32 innerCount = entry[1];
            u8 *cursor = local + written;
            { u32 i; for (i = 0; i < innerCount; i++) {
                *cursor++ = (u8)(base + i);
            } }
            written += innerCount;
        } }

        output = (u16 *)lbl_805F15B4->memAlloc(count * 2, 0x30116);
        { u32 i; for (i = 0; i < count; i++) {
            u32 expected = table[entries[i]] & 0xFF;
            u32 candidate = 0;
            int found = 0;
            { u32 round; for (round = 0; round < 2 && !found; round++) {
                { u32 j; for (j = 0; j < 5; j++) {
                    if (local[round * 5 + j] == expected) {
                        output[i] = (u16)(candidate * 3);
                        found = 1;
                        break;
                    }
                    candidate++;
                } }
            } }
        } }
    } else {
        u8 *candidates = (u8 *)object[2];
        output = (u16 *)lbl_805F15B4->memAlloc(count * 2, 0x30116);
        { u32 i; for (i = 0; i < count; i++) {
            u32 expected = table[entries[i]] & 0xFF;
            { u32 j; for (j = 0; j < object[1]; j++) {
                if (candidates[j] == expected) {
                    output[i] = (u16)(j * 3);
                    break;
                }
            } }
        } }
    }
    return (u32)output;
}

R2ResEntry *fn_80450938(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {
    u32 *object = (u32 *)geometry;
    u32 arg2 = (u32)owner;
    u32 *out = (u32 *)ownerRef;
{
    u32 record = (u32)fn_8044CCAC((R2Geometry *)arg2);
    u32 context = fn_80450448(object);
    if (*(u32 *)((u8 *)object + lbl_805F1520) == 0) {
        fn_80462E1C((void *)context);
    }

    { u32 second[52];
    second[9] = object[5];
    second[35] = ((u32 *)object[0x17])[5];
    if ((object[2] & 0x10) != 0) {
        second[10] = object[5];
        second[36] = ((u32 *)object[0x17])[6];
    }
    if ((object[2] & 0x8) != 0) {
        second[11] = object[5];
        second[37] = object[0x0C];
    }
    if ((object[2] & 0x84) != 0) {
        { s32 i; for (i = 0; i < (s32)object[7]; i++) {
            second[13 + i] = object[5];
            second[39 + i] = object[0x0D + i];
        } }
    }

    { u32 base = fn_8046EE8C(context);
    u32 vertices = *(u16 *)((u8 *)object[0x15] + 4);
    u32 stride = (object[2] & 1) != 0 ? 0x98 : 0x90;
    u32 size = base + vertices * 8 + 0x1F;
    u32 sizeOffset = 0;
    { u32 i; for (i = 0; i < vertices; i++) {
        u32 *descriptor = (u32 *)((u8 *)object[0x15] + sizeOffset);
        size += fn_8046B094(context, 1, descriptor[5]);
        sizeOffset += 0xC;
    } }
    size += fn_8046EEA0(context, second);

    { u32 *block;
    if ((object[2] & 0x02000000) != 0) {
        block = (u32 *)((void *(*)(u32, u32))*(u32 *)((u8 *)lbl_805F15B4 + 0x108))(size + 0x18, 0x30116);
        block[0] = 0;
        block[1] = 0;
        block[2] = size;
        block[3] = arg2;
        block[4] = (u32)out;
        block[5] = (u32)fn_8046288C;
        *out = (u32)block;
    } else {
        block = (u32 *)fn_80480878((void *)arg2, out, size, (void *)fn_8046288C);
    }

    { u8 *payload = (u8 *)(block + 6);
    memset(payload, 0, size);
    *(u16 *)(payload + 0) = lbl_805F1678;
    *(u16 *)(payload + 2) = *(u16 *)((u8 *)object[0x15] + 6);
    *(u32 *)(payload + 4) = 0;

    if ((object[2] & 0x8) != 0) {
        u8 *format = *(u8 **)((u8 *)object + lbl_805F1520);
        if (format == NULL) {
            fn_80462E1C(format);
            *(u32 *)(payload + 4) &= ~1;
            { u8 *bytes = (u8 *)object[0x0C];
            { s32 i; for (i = 0; i < (s32)object[5]; i++) {
                if (bytes[i * 4 + 3] < 0xFF) {
                    *(u32 *)(payload + 4) |= 1;
                    break;
                }
            } }
         }} else if (format[0xA] > 2) {
            *(u32 *)(payload + 4) |= 1;
        } else {
            *(u32 *)(payload + 4) &= ~1;
        }
    }

    { u8 *data = payload + base;
    u8 *end = (u8 *)(((u32)data + vertices * 8 + 0x1F) & ~0x1F);
    u32 descriptorOffset = 0;
    u8 *currentData = data;
    { u32 vertex; for (vertex = 0; vertex < vertices; vertex++) {
        u32 *descriptor = (u32 *)((u8 *)object[0x15] + descriptorOffset);
        u32 part = fn_8046B094(context, 1, descriptor[5]);
        fn_8046B0E0(currentData, vertex, part, end);
        { u32 lookup = fn_8045066C((u32 *)record, descriptor + 4, vertex);
        if (*(u32 *)((u8 *)object + lbl_805F1520) == 0) {
            fn_80462E1C((void *)lookup);
        }

        { u32 values[26];
        values[0] = lookup;
        values[9] = descriptor[4];
        if ((object[2] & 0x10) != 0) {
            values[10] = descriptor[4];
        }
        if ((object[2] & 0x8) != 0) {
            values[11] = descriptor[4];
        }
        if ((object[2] & 0x84) != 0) {
            { s32 i; for (i = 0; i < (s32)object[7]; i++) {
                values[13 + i] = descriptor[4];
            } }
        }

        { void *acbc = fn_8046ACBC(context);
        fn_8046E594(context, currentData, values, descriptor[5], 0, acbc, 1, stride, 0);
        ((void (*)(void *))*(u32 *)((u8 *)lbl_805F15B4 + 0x10C))((void *)lookup);
        end += part;
        currentData += 8;
        descriptorOffset += 0xC;
     } } }} }

    fn_8046F208(context, payload, second, (u32)end);
    fn_8046F6CC(context, payload, second, 0, 0);
    DCFlushRange(payload, size);
    fn_80394F2C();
    return (R2ResEntry *)block;
 } } } } }}
}

/* The skinning loops, hand-written paired-single assembly in the original. None has a compiler
 * prologue: each builds a bare frame (stwu, then stfd/stw of exactly the registers it uses at the
 * bottom of the frame, no LR save), reads the vertex streams through GQR5/GQR6 with
 * psq_lux/psq_lu, transforms with ps_madds0/ps_madds1 blocks, compares weights into cr5-cr7
 * (ps_cmpo1) and writes back with psq_stux.
 * fn_80450D6C: the bone matrix palette, skin-to-bone times bone for each used bone. */
asm void fn_80450D6C(R2Matrix *out, const R2Matrix *skinToBone, const R2Matrix *bones,
                     const R2Matrix *last, const u8 *usedBones, u32 numUsedBones) {
    nofralloc
    stwu r1, -152(r1)
    stfd f14, 8(r1)
    stfd f15, 16(r1)
    stfd f16, 24(r1)
    stfd f17, 32(r1)
    stfd f18, 40(r1)
    stfd f19, 48(r1)
    stfd f20, 56(r1)
    stfd f21, 64(r1)
    stfd f22, 72(r1)
    stfd f23, 80(r1)
    stfd f24, 88(r1)
    stfd f25, 96(r1)
    stfd f26, 104(r1)
    stfd f27, 112(r1)
    stfd f28, 120(r1)
    stfd f29, 128(r1)
    stfd f30, 136(r1)
    stfd f31, 144(r1)
    mtctr r8
    psq_l f0, 0(r6), 0, 0
    psq_l f1, 8(r6), 1, 0
    psq_l f2, 16(r6), 0, 0
    psq_l f3, 24(r6), 1, 0
    psq_l f4, 32(r6), 0, 0
    psq_l f5, 40(r6), 1, 0
    psq_l f6, 48(r6), 0, 0
    psq_l f7, 56(r6), 1, 0
    subi r7, r7, 1
L_80450DE0:
    lbzu r11, 1(r7)
    rotlwi r11, r11, 6
    add r12, r5, r11
    psq_l f8, 0(r12), 0, 0
    psq_l f10, 16(r12), 0, 0
    ps_muls0 f24, f0, f8
    psq_l f9, 8(r12), 1, 0
    ps_muls0 f25, f1, f8
    psq_l f11, 24(r12), 1, 0
    ps_muls0 f26, f0, f10
    psq_l f12, 32(r12), 0, 0
    ps_muls0 f27, f1, f10
    psq_l f13, 40(r12), 1, 0
    ps_madds1 f24, f2, f8, f24
    psq_l f14, 48(r12), 0, 0
    ps_madds1 f25, f3, f8, f25
    psq_l f15, 56(r12), 1, 0
    ps_madds1 f26, f2, f10, f26
    ps_madds1 f27, f3, f10, f27
    ps_madds0 f24, f4, f9, f24
    ps_madds0 f25, f5, f9, f25
    ps_madds0 f26, f4, f11, f26
    add r12, r4, r11
    psq_l f16, 0(r12), 0, 0
    ps_madds0 f27, f5, f11, f27
    psq_l f17, 8(r12), 1, 0
    ps_muls0 f28, f0, f12
    psq_l f18, 16(r12), 0, 0
    ps_muls0 f29, f1, f12
    psq_l f19, 24(r12), 1, 0
    ps_madds0 f30, f0, f14, f6
    psq_l f20, 32(r12), 0, 0
    ps_madds0 f31, f1, f14, f7
    psq_l f21, 40(r12), 1, 0
    ps_madds1 f28, f2, f12, f28
    psq_l f22, 48(r12), 0, 0
    ps_madds1 f29, f3, f12, f29
    psq_l f23, 56(r12), 1, 0
    ps_madds1 f30, f2, f14, f30
    ps_madds1 f31, f3, f14, f31
    ps_madds0 f28, f4, f13, f28
    ps_madds0 f29, f5, f13, f29
    ps_madds0 f30, f4, f15, f30
    ps_madds0 f31, f5, f15, f31
    ps_muls0 f8, f24, f16
    ps_muls0 f9, f25, f16
    ps_muls0 f10, f24, f18
    ps_muls0 f11, f25, f18
    ps_madds1 f8, f26, f16, f8
    ps_madds1 f9, f27, f16, f9
    ps_madds1 f10, f26, f18, f10
    ps_madds1 f11, f27, f18, f11
    ps_madds0 f8, f28, f17, f8
    ps_madds0 f9, f29, f17, f9
    ps_madds0 f10, f28, f19, f10
    add r12, r3, r11
    psq_st f8, 0(r12), 0, 0
    ps_madds0 f11, f29, f19, f11
    psq_st f9, 8(r12), 1, 0
    ps_muls0 f12, f24, f20
    psq_st f10, 16(r12), 0, 0
    ps_muls0 f13, f25, f20
    psq_st f11, 24(r12), 1, 0
    ps_madds0 f14, f24, f22, f30
    ps_madds0 f15, f25, f22, f31
    ps_madds1 f12, f26, f20, f12
    ps_madds1 f13, f27, f20, f13
    ps_madds1 f14, f26, f22, f14
    ps_madds1 f15, f27, f22, f15
    ps_madds0 f12, f28, f21, f12
    ps_madds0 f13, f29, f21, f13
    ps_madds0 f14, f28, f23, f14
    ps_madds0 f15, f29, f23, f15
    psq_st f12, 32(r12), 0, 0
    psq_st f13, 40(r12), 1, 0
    psq_st f14, 48(r12), 0, 0
    psq_st f15, 56(r12), 1, 0
    bdnz L_80450DE0
    lfd f14, 8(r1)
    lfd f15, 16(r1)
    lfd f16, 24(r1)
    lfd f17, 32(r1)
    lfd f18, 40(r1)
    lfd f19, 48(r1)
    lfd f20, 56(r1)
    lfd f21, 64(r1)
    lfd f22, 72(r1)
    lfd f23, 80(r1)
    lfd f24, 88(r1)
    lfd f25, 96(r1)
    lfd f26, 104(r1)
    lfd f27, 112(r1)
    lfd f28, 120(r1)
    lfd f29, 128(r1)
    lfd f30, 136(r1)
    lfd f31, 144(r1)
    addi r1, r1, 152
    blr
}

/* fn_80450F68: the blend job, positions only, two weights per vertex. */
asm void fn_80450F68(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job) {
    nofralloc
    stwu r1, -24(r1)
    stfd f30, 8(r1)
    stfd f31, 16(r1)
    lwz r0, 28(r5)
    cmpwi r0, 0
    mtctr r0
    ble L_80451070
    lwz r6, 0(r5)
    lwz r7, 8(r5)
    lwz r8, 16(r5)
    lwz r5, 40(r4)
    lwz r4, 36(r4)
    rotlwi r9, r8, 1
    subf r6, r8, r6
    subf r7, r8, r7
    ps_sub f30, f30, f30
    subi r5, r5, 2
    subi r4, r4, 2
    lhzu r0, 2(r5)
    psq_lux f8, r7, r8, 0, 6
    psq_lux f9, r7, r9, 1, 6
L_80450FBC:
    rlwinm r10, r0, 30, 18, 25
    add r10, r10, r3
    psq_l f0, 0(r10), 0, 0
    psq_l f1, 8(r10), 1, 0
    psq_l f6, 48(r10), 0, 0
    psq_l f7, 56(r10), 1, 0
    psq_l f2, 16(r10), 0, 0
    psq_l f3, 24(r10), 1, 0
    ps_madds0 f10, f0, f8, f6
    ps_madds0 f11, f1, f8, f7
    psq_l f4, 32(r10), 0, 0
    psq_l f5, 40(r10), 1, 0
    ps_madds1 f10, f2, f8, f10
    ps_madds1 f11, f3, f8, f11
    psq_lu f31, 2(r4), 0, 5
    ps_madds0 f10, f4, f9, f10
    ps_madds0 f11, f5, f9, f11
    ps_cmpo1 cr5, f31, f30
    ps_muls0 f10, f10, f31
    ps_muls0 f11, f11, f31
    ble cr5, L_80451058
    clrlslwi r10, r0, 24, 6
    add r10, r10, r3
    psq_l f0, 0(r10), 0, 0
    psq_l f1, 8(r10), 1, 0
    psq_l f6, 48(r10), 0, 0
    psq_l f7, 56(r10), 1, 0
    psq_l f2, 16(r10), 0, 0
    psq_l f3, 24(r10), 1, 0
    ps_madds0 f12, f0, f8, f6
    ps_madds0 f13, f1, f8, f7
    psq_l f4, 32(r10), 0, 0
    psq_l f5, 40(r10), 1, 0
    ps_madds1 f12, f2, f8, f12
    ps_madds1 f13, f3, f8, f13
    ps_madds0 f12, f4, f9, f12
    ps_madds0 f13, f5, f9, f13
    ps_madds1 f10, f12, f31, f10
    ps_madds1 f11, f13, f31, f11
L_80451058:
    lhzu r0, 2(r5)
    psq_lux f8, r7, r8, 0, 6
    psq_lux f9, r7, r9, 1, 6
    psq_stux f10, r6, r8, 0, 6
    psq_stux f11, r6, r9, 1, 6
    bdnz L_80450FBC
L_80451070:
    lfd f30, 8(r1)
    lfd f31, 16(r1)
    addi r1, r1, 24
    blr
}

/* fn_80451080: the blend job, positions and normals, two weights per vertex. */
asm void fn_80451080(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job) {
    nofralloc
    stwu r1, -88(r1)
    stw r29, 8(r1)
    stw r30, 12(r1)
    stw r31, 16(r1)
    stfd f24, 24(r1)
    stfd f25, 32(r1)
    stfd f26, 40(r1)
    stfd f27, 48(r1)
    stfd f28, 56(r1)
    stfd f29, 64(r1)
    stfd f30, 72(r1)
    stfd f31, 80(r1)
    lwz r0, 28(r5)
    cmpwi r0, 0
    mtctr r0
    ble L_80451220
    lwz r6, 0(r5)
    lwz r7, 4(r5)
    lwz r8, 8(r5)
    lwz r9, 12(r5)
    lwz r10, 16(r5)
    lwz r11, 20(r5)
    lwz r12, 24(r5)
    lwz r5, 40(r4)
    lwz r4, 36(r4)
    rotlwi r30, r10, 1
    rotlwi r31, r11, 1
    subi r5, r5, 2
    subi r4, r4, 2
    subf r6, r10, r6
    subf r7, r11, r7
    subf r8, r10, r8
    subf r9, r11, r9
    ps_sub f13, f13, f13
    lhzu r0, 2(r5)
    psq_lux f8, r8, r10, 0, 6
    psq_lux f9, r8, r30, 1, 6
L_80451114:
    rlwinm r29, r0, 30, 18, 25
    add r29, r29, r3
    psq_lux f10, r9, r11, 0, 7
    psq_lux f11, r9, r31, 1, 7
    add r9, r9, r12
    psq_l f0, 0(r29), 0, 0
    psq_l f1, 8(r29), 1, 0
    psq_l f6, 48(r29), 0, 0
    psq_l f7, 56(r29), 1, 0
    ps_muls0 f26, f0, f10
    ps_muls0 f27, f1, f10
    psq_l f2, 16(r29), 0, 0
    psq_l f3, 24(r29), 1, 0
    ps_madds0 f24, f0, f8, f6
    ps_madds0 f25, f1, f8, f7
    psq_l f4, 32(r29), 0, 0
    psq_l f5, 40(r29), 1, 0
    ps_madds1 f26, f2, f10, f26
    ps_madds1 f27, f3, f10, f27
    psq_lu f12, 2(r4), 0, 5
    ps_madds1 f24, f2, f8, f24
    ps_madds1 f25, f3, f8, f25
    ps_cmpo1 cr7, f12, f13
    ps_madds0 f26, f4, f11, f26
    ps_madds0 f27, f5, f11, f27
    ps_madds0 f24, f4, f9, f24
    ps_madds0 f25, f5, f9, f25
    ps_muls0 f26, f26, f12
    ps_muls0 f27, f27, f12
    ps_muls0 f24, f24, f12
    ps_muls0 f25, f25, f12
    ble cr7, L_804511FC
    clrlslwi r29, r0, 24, 6
    add r29, r29, r3
    psq_l f0, 0(r29), 0, 0
    psq_l f1, 8(r29), 1, 0
    psq_l f6, 48(r29), 0, 0
    psq_l f7, 56(r29), 1, 0
    ps_muls0 f30, f0, f10
    ps_muls0 f31, f1, f10
    psq_l f2, 16(r29), 0, 0
    psq_l f3, 24(r29), 1, 0
    ps_madds0 f28, f0, f8, f6
    ps_madds0 f29, f1, f8, f7
    psq_l f4, 32(r29), 0, 0
    psq_l f5, 40(r29), 1, 0
    ps_madds1 f30, f2, f10, f30
    ps_madds1 f31, f3, f10, f31
    ps_madds1 f28, f2, f8, f28
    ps_madds1 f29, f3, f8, f29
    ps_madds0 f30, f4, f11, f30
    ps_madds0 f31, f5, f11, f31
    ps_madds0 f28, f4, f9, f28
    ps_madds0 f29, f5, f9, f29
    ps_madds1 f26, f30, f12, f26
    ps_madds1 f27, f31, f12, f27
    ps_madds1 f24, f28, f12, f24
    ps_madds1 f25, f29, f12, f25
L_804511FC:
    lhzu r0, 2(r5)
    psq_lux f8, r8, r10, 0, 6
    psq_lux f9, r8, r30, 1, 6
    psq_stux f26, r7, r11, 0, 7
    psq_stux f27, r7, r31, 1, 7
    add r7, r7, r12
    psq_stux f24, r6, r10, 0, 6
    psq_stux f25, r6, r30, 1, 6
    bdnz L_80451114
L_80451220:
    lwz r29, 8(r1)
    lwz r30, 12(r1)
    lwz r31, 16(r1)
    lfd f24, 24(r1)
    lfd f25, 32(r1)
    lfd f26, 40(r1)
    lfd f27, 48(r1)
    lfd f28, 56(r1)
    lfd f29, 64(r1)
    lfd f30, 72(r1)
    lfd f31, 80(r1)
    addi r1, r1, 88
    blr
}

/* fn_80451254: the blend job, positions only, three weights per vertex. */
asm void fn_80451254(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job) {
    nofralloc
    stwu r1, -24(r1)
    stfd f30, 8(r1)
    stfd f31, 16(r1)
    lwz r0, 28(r5)
    cmpwi r0, 0
    mtctr r0
    ble L_804513B4
    lwz r6, 0(r5)
    lwz r7, 8(r5)
    lwz r8, 16(r5)
    lwz r5, 40(r4)
    lwz r4, 36(r4)
    rotlwi r9, r8, 1
    subi r5, r5, 1
    subi r4, r4, 1
    subf r6, r8, r6
    subf r7, r8, r7
L_80451298:
    ps_sub f0, f0, f0
    psq_lu f30, 1(r4), 1, 5
    psq_lu f31, 1(r4), 1, 5
    ps_merge00 f30, f30, f31
    psq_lu f31, 1(r4), 1, 5
    lbzu r10, 1(r5)
    lbzu r11, 1(r5)
    lbzu r12, 1(r5)
    ps_cmpo1 cr5, f30, f0
    ps_cmpo0 cr6, f31, f0
    psq_lux f8, r7, r8, 0, 6
    psq_lux f9, r7, r9, 1, 6
    clrlslwi r10, r10, 24, 6
    add r10, r10, r3
    psq_l f0, 0(r10), 0, 0
    psq_l f1, 8(r10), 1, 0
    psq_l f6, 48(r10), 0, 0
    psq_l f7, 56(r10), 1, 0
    psq_l f2, 16(r10), 0, 0
    psq_l f3, 24(r10), 1, 0
    ps_madds0 f10, f0, f8, f6
    ps_madds0 f11, f1, f8, f7
    psq_l f4, 32(r10), 0, 0
    psq_l f5, 40(r10), 1, 0
    ps_madds1 f10, f2, f8, f10
    ps_madds1 f11, f3, f8, f11
    ps_madds0 f10, f4, f9, f10
    ps_madds0 f11, f5, f9, f11
    ps_muls0 f10, f10, f30
    ps_muls0 f11, f11, f30
    ble cr5, L_804513A8
    clrlslwi r11, r11, 24, 6
    add r11, r11, r3
    psq_l f0, 0(r11), 0, 0
    psq_l f1, 8(r11), 1, 0
    psq_l f6, 48(r11), 0, 0
    psq_l f7, 56(r11), 1, 0
    psq_l f2, 16(r11), 0, 0
    psq_l f3, 24(r11), 1, 0
    ps_madds0 f12, f0, f8, f6
    ps_madds0 f13, f1, f8, f7
    psq_l f4, 32(r11), 0, 0
    psq_l f5, 40(r11), 1, 0
    ps_madds1 f12, f2, f8, f12
    ps_madds1 f13, f3, f8, f13
    ps_madds0 f12, f4, f9, f12
    ps_madds0 f13, f5, f9, f13
    ps_madds1 f10, f12, f30, f10
    ps_madds1 f11, f13, f30, f11
    ble cr6, L_804513A8
    clrlslwi r12, r12, 24, 6
    add r12, r12, r3
    psq_l f0, 0(r12), 0, 0
    psq_l f1, 8(r12), 1, 0
    psq_l f6, 48(r12), 0, 0
    psq_l f7, 56(r12), 1, 0
    psq_l f2, 16(r12), 0, 0
    psq_l f3, 24(r12), 1, 0
    ps_madds0 f12, f0, f8, f6
    ps_madds0 f13, f1, f8, f7
    psq_l f4, 32(r12), 0, 0
    psq_l f5, 40(r12), 1, 0
    ps_madds1 f12, f2, f8, f12
    ps_madds1 f13, f3, f8, f13
    ps_madds0 f12, f4, f9, f12
    ps_madds0 f13, f5, f9, f13
    ps_madds0 f10, f12, f31, f10
    ps_madds0 f11, f13, f31, f11
L_804513A8:
    psq_stux f10, r6, r8, 0, 6
    psq_stux f11, r6, r9, 1, 6
    bdnz L_80451298
L_804513B4:
    lfd f30, 8(r1)
    lfd f31, 16(r1)
    addi r1, r1, 24
    blr
}

/* fn_804513C4: the blend job, positions and normals, three weights per vertex. */
asm void fn_804513C4(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job) {
    nofralloc
    stwu r1, -88(r1)
    stw r27, 8(r1)
    stw r28, 12(r1)
    stw r29, 16(r1)
    stw r30, 20(r1)
    stw r31, 24(r1)
    stfd f25, 32(r1)
    stfd f26, 40(r1)
    stfd f27, 48(r1)
    stfd f28, 56(r1)
    stfd f29, 64(r1)
    stfd f30, 72(r1)
    stfd f31, 80(r1)
    lwz r0, 28(r5)
    cmpwi r0, 0
    mtctr r0
    ble L_804515E0
    lwz r6, 0(r5)
    lwz r7, 4(r5)
    lwz r8, 8(r5)
    lwz r9, 12(r5)
    lwz r10, 16(r5)
    lwz r11, 20(r5)
    lwz r12, 24(r5)
    lwz r5, 40(r4)
    lwz r4, 36(r4)
    rotlwi r27, r10, 1
    rotlwi r28, r11, 1
    subi r5, r5, 1
    subi r4, r4, 1
    subf r6, r10, r6
    subf r7, r11, r7
    subf r8, r10, r8
    subf r9, r11, r9
L_8045144C:
    ps_sub f0, f0, f0
    psq_lu f12, 1(r4), 1, 5
    psq_lu f13, 1(r4), 1, 5
    ps_merge00 f12, f12, f13
    psq_lu f13, 1(r4), 1, 5
    psq_lux f8, r8, r10, 0, 6
    psq_lux f9, r8, r27, 1, 6
    ps_cmpo1 cr5, f12, f0
    ps_cmpo0 cr6, f13, f0
    psq_lux f10, r9, r11, 0, 7
    psq_lux f11, r9, r28, 1, 7
    add r9, r9, r12
    lbzu r29, 1(r5)
    clrlslwi r29, r29, 24, 6
    add r29, r29, r3
    lbzu r30, 1(r5)
    clrlslwi r30, r30, 24, 6
    add r30, r30, r3
    lbzu r31, 1(r5)
    clrlslwi r31, r31, 24, 6
    add r31, r31, r3
    psq_l f0, 0(r29), 0, 0
    psq_l f1, 8(r29), 1, 0
    psq_l f6, 48(r29), 0, 0
    psq_l f7, 56(r29), 1, 0
    ps_muls0 f26, f0, f10
    ps_muls0 f27, f1, f10
    psq_l f2, 16(r29), 0, 0
    psq_l f3, 24(r29), 1, 0
    ps_madds0 f24, f0, f8, f6
    ps_madds0 f25, f1, f8, f7
    psq_l f4, 32(r29), 0, 0
    psq_l f5, 40(r29), 1, 0
    ps_madds1 f26, f2, f10, f26
    ps_madds1 f27, f3, f10, f27
    ps_madds1 f24, f2, f8, f24
    ps_madds1 f25, f3, f8, f25
    ps_madds0 f26, f4, f11, f26
    ps_madds0 f27, f5, f11, f27
    ps_madds0 f24, f4, f9, f24
    ps_madds0 f25, f5, f9, f25
    ps_muls0 f26, f26, f12
    ps_muls0 f27, f27, f12
    ps_muls0 f24, f24, f12
    ps_muls0 f25, f25, f12
    ble cr5, L_804515C8
    psq_l f0, 0(r30), 0, 0
    psq_l f1, 8(r30), 1, 0
    psq_l f6, 48(r30), 0, 0
    psq_l f7, 56(r30), 1, 0
    ps_muls0 f30, f0, f10
    ps_muls0 f31, f1, f10
    psq_l f2, 16(r30), 0, 0
    psq_l f3, 24(r30), 1, 0
    ps_madds0 f28, f0, f8, f6
    ps_madds0 f29, f1, f8, f7
    psq_l f4, 32(r30), 0, 0
    psq_l f5, 40(r30), 1, 0
    ps_madds1 f30, f2, f10, f30
    ps_madds1 f31, f3, f10, f31
    ps_madds1 f28, f2, f8, f28
    ps_madds1 f29, f3, f8, f29
    ps_madds0 f30, f4, f11, f30
    ps_madds0 f31, f5, f11, f31
    ps_madds0 f28, f4, f9, f28
    ps_madds0 f29, f5, f9, f29
    ps_madds1 f26, f30, f12, f26
    ps_madds1 f27, f31, f12, f27
    ps_madds1 f24, f28, f12, f24
    ps_madds1 f25, f29, f12, f25
    ble cr6, L_804515C8
    psq_l f0, 0(r31), 0, 0
    psq_l f1, 8(r31), 1, 0
    psq_l f6, 48(r31), 0, 0
    psq_l f7, 56(r31), 1, 0
    ps_muls0 f30, f0, f10
    ps_muls0 f31, f1, f10
    psq_l f2, 16(r31), 0, 0
    psq_l f3, 24(r31), 1, 0
    ps_madds0 f28, f0, f8, f6
    ps_madds0 f29, f1, f8, f7
    psq_l f4, 32(r31), 0, 0
    psq_l f5, 40(r31), 1, 0
    ps_madds1 f30, f2, f10, f30
    ps_madds1 f31, f3, f10, f31
    ps_madds1 f28, f2, f8, f28
    ps_madds1 f29, f3, f8, f29
    ps_madds0 f30, f4, f11, f30
    ps_madds0 f31, f5, f11, f31
    ps_madds0 f28, f4, f9, f28
    ps_madds0 f29, f5, f9, f29
    ps_madds0 f26, f30, f13, f26
    ps_madds0 f27, f31, f13, f27
    ps_madds0 f24, f28, f13, f24
    ps_madds0 f25, f29, f13, f25
L_804515C8:
    psq_stux f26, r7, r11, 0, 7
    psq_stux f27, r7, r28, 1, 7
    add r7, r7, r12
    psq_stux f24, r6, r10, 0, 6
    psq_stux f25, r6, r27, 1, 6
    bdnz L_8045144C
L_804515E0:
    lwz r27, 8(r1)
    lwz r28, 12(r1)
    lwz r29, 16(r1)
    lwz r30, 20(r1)
    lwz r31, 24(r1)
    lfd f25, 32(r1)
    lfd f26, 40(r1)
    lfd f27, 48(r1)
    lfd f28, 56(r1)
    lfd f29, 64(r1)
    lfd f30, 72(r1)
    lfd f31, 80(r1)
    addi r1, r1, 88
    blr
}

/* fn_80451618: the blend job, positions only, four weights per vertex. */
asm void fn_80451618(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job) {
    nofralloc
    stwu r1, -24(r1)
    stfd f30, 8(r1)
    stfd f31, 16(r1)
    lwz r0, 28(r5)
    cmpwi r0, 0
    mtctr r0
    ble L_804517B8
    lwz r6, 0(r5)
    lwz r7, 8(r5)
    lwz r8, 16(r5)
    lwz r5, 40(r4)
    lwz r4, 36(r4)
    rotlwi r9, r8, 1
    subi r5, r5, 4
    subi r4, r4, 2
    subf r6, r8, r6
    subf r7, r8, r7
L_8045165C:
    ps_sub f0, f0, f0
    psq_lu f30, 2(r4), 0, 5
    psq_lu f31, 2(r4), 0, 5
    lwzu r0, 4(r5)
    psq_lux f8, r7, r8, 0, 6
    psq_lux f9, r7, r9, 1, 6
    ps_cmpo1 cr5, f30, f0
    ps_cmpo0 cr6, f31, f0
    ps_cmpo1 cr7, f31, f0
    rlwinm r10, r0, 14, 18, 25
    add r10, r10, r3
    psq_l f0, 0(r10), 0, 0
    psq_l f1, 8(r10), 1, 0
    psq_l f6, 48(r10), 0, 0
    psq_l f7, 56(r10), 1, 0
    psq_l f2, 16(r10), 0, 0
    psq_l f3, 24(r10), 1, 0
    ps_madds0 f10, f0, f8, f6
    ps_madds0 f11, f1, f8, f7
    psq_l f4, 32(r10), 0, 0
    psq_l f5, 40(r10), 1, 0
    ps_madds1 f10, f2, f8, f10
    ps_madds1 f11, f3, f8, f11
    ps_madds0 f10, f4, f9, f10
    ps_madds0 f11, f5, f9, f11
    ps_muls0 f10, f10, f30
    ps_muls0 f11, f11, f30
    ble cr5, L_804517AC
    rlwinm r10, r0, 22, 18, 25
    add r10, r10, r3
    psq_l f0, 0(r10), 0, 0
    psq_l f1, 8(r10), 1, 0
    psq_l f6, 48(r10), 0, 0
    psq_l f7, 56(r10), 1, 0
    psq_l f2, 16(r10), 0, 0
    psq_l f3, 24(r10), 1, 0
    ps_madds0 f12, f0, f8, f6
    ps_madds0 f13, f1, f8, f7
    psq_l f4, 32(r10), 0, 0
    psq_l f5, 40(r10), 1, 0
    ps_madds1 f12, f2, f8, f12
    ps_madds1 f13, f3, f8, f13
    ps_madds0 f12, f4, f9, f12
    ps_madds0 f13, f5, f9, f13
    ps_madds1 f10, f12, f30, f10
    ps_madds1 f11, f13, f30, f11
    ble cr6, L_804517AC
    rlwinm r10, r0, 30, 18, 25
    add r10, r10, r3
    psq_l f0, 0(r10), 0, 0
    psq_l f1, 8(r10), 1, 0
    psq_l f6, 48(r10), 0, 0
    psq_l f7, 56(r10), 1, 0
    psq_l f2, 16(r10), 0, 0
    psq_l f3, 24(r10), 1, 0
    ps_madds0 f12, f0, f8, f6
    ps_madds0 f13, f1, f8, f7
    psq_l f4, 32(r10), 0, 0
    psq_l f5, 40(r10), 1, 0
    ps_madds1 f12, f2, f8, f12
    ps_madds1 f13, f3, f8, f13
    ps_madds0 f12, f4, f9, f12
    ps_madds0 f13, f5, f9, f13
    ps_madds0 f10, f12, f31, f10
    ps_madds0 f11, f13, f31, f11
    ble cr7, L_804517AC
    clrlslwi r10, r0, 24, 6
    add r10, r10, r3
    psq_l f0, 0(r10), 0, 0
    psq_l f1, 8(r10), 1, 0
    psq_l f6, 48(r10), 0, 0
    psq_l f7, 56(r10), 1, 0
    psq_l f2, 16(r10), 0, 0
    psq_l f3, 24(r10), 1, 0
    ps_madds0 f12, f0, f8, f6
    ps_madds0 f13, f1, f8, f7
    psq_l f4, 32(r10), 0, 0
    psq_l f5, 40(r10), 1, 0
    ps_madds1 f12, f2, f8, f12
    ps_madds1 f13, f3, f8, f13
    ps_madds0 f12, f4, f9, f12
    ps_madds0 f13, f5, f9, f13
    ps_madds1 f10, f12, f31, f10
    ps_madds1 f11, f13, f31, f11
L_804517AC:
    psq_stux f10, r6, r8, 0, 6
    psq_stux f11, r6, r9, 1, 6
    bdnz L_8045165C
L_804517B8:
    lfd f30, 8(r1)
    lfd f31, 16(r1)
    addi r1, r1, 24
    blr
}

/* fn_804517C8: the blend job, positions and normals, four weights per vertex. */
asm void fn_804517C8(const R2Matrix *matrices, R2Skin *skin, R2SkinBlendJob *job) {
    nofralloc
    stwu r1, -80(r1)
    stw r29, 8(r1)
    stw r30, 12(r1)
    stw r31, 16(r1)
    stfd f25, 24(r1)
    stfd f26, 32(r1)
    stfd f27, 40(r1)
    stfd f28, 48(r1)
    stfd f29, 56(r1)
    stfd f30, 64(r1)
    stfd f31, 72(r1)
    lwz r0, 28(r5)
    cmpwi r0, 0
    mtctr r0
    ble L_80451A3C
    lwz r6, 0(r5)
    lwz r7, 4(r5)
    lwz r8, 8(r5)
    lwz r9, 12(r5)
    lwz r10, 16(r5)
    lwz r11, 20(r5)
    lwz r12, 24(r5)
    lwz r5, 40(r4)
    lwz r4, 36(r4)
    rotlwi r29, r10, 1
    rotlwi r30, r11, 1
    subi r5, r5, 4
    subi r4, r4, 2
    subf r6, r10, r6
    subf r7, r11, r7
    subf r8, r10, r8
    subf r9, r11, r9
L_80451848:
    ps_sub f0, f0, f0
    psq_lu f12, 2(r4), 0, 5
    psq_lu f13, 2(r4), 0, 5
    lwzu r0, 4(r5)
    psq_lux f8, r8, r10, 0, 6
    psq_lux f9, r8, r29, 1, 6
    ps_cmpo1 cr5, f12, f0
    ps_cmpo0 cr6, f13, f0
    ps_cmpo1 cr7, f13, f0
    psq_lux f10, r9, r11, 0, 7
    psq_lux f11, r9, r30, 1, 7
    add r9, r9, r12
    rlwinm r31, r0, 14, 18, 25
    add r31, r31, r3
    psq_l f0, 0(r31), 0, 0
    psq_l f1, 8(r31), 1, 0
    psq_l f6, 48(r31), 0, 0
    psq_l f7, 56(r31), 1, 0
    ps_muls0 f26, f0, f10
    ps_muls0 f27, f1, f10
    psq_l f2, 16(r31), 0, 0
    psq_l f3, 24(r31), 1, 0
    ps_madds0 f24, f0, f8, f6
    ps_madds0 f25, f1, f8, f7
    psq_l f4, 32(r31), 0, 0
    psq_l f5, 40(r31), 1, 0
    ps_madds1 f26, f2, f10, f26
    ps_madds1 f27, f3, f10, f27
    ps_madds1 f24, f2, f8, f24
    ps_madds1 f25, f3, f8, f25
    ps_madds0 f26, f4, f11, f26
    ps_madds0 f27, f5, f11, f27
    ps_madds0 f24, f4, f9, f24
    ps_madds0 f25, f5, f9, f25
    ps_muls0 f26, f26, f12
    ps_muls0 f27, f27, f12
    ps_muls0 f24, f24, f12
    ps_muls0 f25, f25, f12
    ble cr5, L_80451A24
    rlwinm r31, r0, 22, 18, 25
    add r31, r31, r3
    psq_l f0, 0(r31), 0, 0
    psq_l f1, 8(r31), 1, 0
    psq_l f6, 48(r31), 0, 0
    psq_l f7, 56(r31), 1, 0
    ps_muls0 f30, f0, f10
    ps_muls0 f31, f1, f10
    psq_l f2, 16(r31), 0, 0
    psq_l f3, 24(r31), 1, 0
    ps_madds0 f28, f0, f8, f6
    ps_madds0 f29, f1, f8, f7
    psq_l f4, 32(r31), 0, 0
    psq_l f5, 40(r31), 1, 0
    ps_madds1 f30, f2, f10, f30
    ps_madds1 f31, f3, f10, f31
    ps_madds1 f28, f2, f8, f28
    ps_madds1 f29, f3, f8, f29
    ps_madds0 f30, f4, f11, f30
    ps_madds0 f31, f5, f11, f31
    ps_madds0 f28, f4, f9, f28
    ps_madds0 f29, f5, f9, f29
    ps_madds1 f26, f30, f12, f26
    ps_madds1 f27, f31, f12, f27
    ps_madds1 f24, f28, f12, f24
    ps_madds1 f25, f29, f12, f25
    ble cr6, L_80451A24
    rlwinm r31, r0, 30, 18, 25
    add r31, r31, r3
    psq_l f0, 0(r31), 0, 0
    psq_l f1, 8(r31), 1, 0
    psq_l f6, 48(r31), 0, 0
    psq_l f7, 56(r31), 1, 0
    ps_muls0 f30, f0, f10
    ps_muls0 f31, f1, f10
    psq_l f2, 16(r31), 0, 0
    psq_l f3, 24(r31), 1, 0
    ps_madds0 f28, f0, f8, f6
    ps_madds0 f29, f1, f8, f7
    psq_l f4, 32(r31), 0, 0
    psq_l f5, 40(r31), 1, 0
    ps_madds1 f30, f2, f10, f30
    ps_madds1 f31, f3, f10, f31
    ps_madds1 f28, f2, f8, f28
    ps_madds1 f29, f3, f8, f29
    ps_madds0 f30, f4, f11, f30
    ps_madds0 f31, f5, f11, f31
    ps_madds0 f28, f4, f9, f28
    ps_madds0 f29, f5, f9, f29
    ps_madds0 f26, f30, f13, f26
    ps_madds0 f27, f31, f13, f27
    ps_madds0 f24, f28, f13, f24
    ps_madds0 f25, f29, f13, f25
    ble cr7, L_80451A24
    clrlslwi r31, r0, 24, 6
    add r31, r31, r3
    psq_l f0, 0(r31), 0, 0
    psq_l f1, 8(r31), 1, 0
    psq_l f6, 48(r31), 0, 0
    psq_l f7, 56(r31), 1, 0
    ps_muls0 f30, f0, f10
    ps_muls0 f31, f1, f10
    psq_l f2, 16(r31), 0, 0
    psq_l f3, 24(r31), 1, 0
    ps_madds0 f28, f0, f8, f6
    ps_madds0 f29, f1, f8, f7
    psq_l f4, 32(r31), 0, 0
    psq_l f5, 40(r31), 1, 0
    ps_madds1 f30, f2, f10, f30
    ps_madds1 f31, f3, f10, f31
    ps_madds1 f28, f2, f8, f28
    ps_madds1 f29, f3, f8, f29
    ps_madds0 f30, f4, f11, f30
    ps_madds0 f31, f5, f11, f31
    ps_madds0 f28, f4, f9, f28
    ps_madds0 f29, f5, f9, f29
    ps_madds1 f26, f30, f13, f26
    ps_madds1 f27, f31, f13, f27
    ps_madds1 f24, f28, f13, f24
    ps_madds1 f25, f29, f13, f25
L_80451A24:
    psq_stux f26, r7, r11, 0, 7
    psq_stux f27, r7, r30, 1, 7
    add r7, r7, r12
    psq_stux f24, r6, r10, 0, 6
    psq_stux f25, r6, r29, 1, 6
    bdnz L_80451848
L_80451A3C:
    lwz r29, 8(r1)
    lwz r30, 12(r1)
    lwz r31, 16(r1)
    lfd f25, 24(r1)
    lfd f26, 32(r1)
    lfd f27, 40(r1)
    lfd f28, 48(r1)
    lfd f29, 56(r1)
    lfd f30, 64(r1)
    lfd f31, 72(r1)
    addi r1, r1, 80
    blr
}

void *fn_80451A6C(u32 *context, u32 *node) {
    if (fn_804A8478(node) != 0) {
        u32 *owner = (u32 *)context[6];
        if (*(u32 *)((u8 *)owner + lbl_805F1520) == 0) {
            fn_80463104(owner, lbl_805F16B8);
        }
        { s32 state = fn_80462C28();
        if (state == 1) fn_80462C20(0);
        context = (u32 *)fn_8044D924(context, (R2ResEntry **)node);
        if (state == 1) fn_80462C20(1);
        return context;
     }}
    return fn_8044D924(context, (R2ResEntry **)node);
}

void *fn_80451B20(u32 *context, u32 *node) {
    if (fn_8044DA3C(context, (R2ResEntry **)node) == NULL) return NULL;
    { u32 *owner = (u32 *)context[6];
    u8 *format = *(u8 **)((u8 *)owner + lbl_805F1520);
    u32 *record = (u32 *)fn_8044CCAC((R2Geometry *)owner);
    if (record[4] > 1 && format != NULL && format[0xD] != 0 && (owner[2] & 0x10) != 0) {
        fn_804A8120(node, format, owner[5]);
    }
    return context;
 }}

/* Retail calls fn_8044DC4C and fn_8044DD1C out of line here, which the inlining above would not do
 * in one translation unit: the material-effects pipeline (from fn_80451A6C) may be a file of its own,
 * though no data shows it. */
#pragma dont_inline on
/* Render callback of the skinned atomic pipeline with material effects: as fn_8044DE74, with each
 * mesh drawn by the material effects' renderer. */
R2Atomic *fn_80451BCC(R2Atomic *atomic, R2GxNodeData *node) {
    R2DisplayList *list;
    R2MeshHeader *meshHeader;
    R2Skin *skin;
    R2Matrix *ltm;
    R2SkinInstance *instance = &node->resEntry->instance;
    R2Mesh *mesh;
    s32 remaining;

    list = (R2DisplayList *)&instance->normals + (instance->numArrays - 1);
    node->resEntry->instance.token = lbl_805EDF40;
    meshHeader = atomic->geometry->mesh;
    ltm = RwFrameGetLTM(atomic->object.parent);
    fn_80462C30(R2_PLUGIN(R2VertexDesc, atomic->geometry, lbl_805F1520), node);
    skin = fn_8044CCAC(atomic->geometry);
    if (skin->maxWeights > 1) {
        fn_804950AC(ltm, (node->flags >> 4) & 1);
    } else {
        fn_80394500(0, 1);
    }
    if (skin->maxWeights == 1 && skin->split.numMeshes == 0) {
        s32 id;
        u32 i;

        for (i = 0, id = 0; i < skin->numUsedBones; i++) {
            /* Mask, then shift (wave 49): the bone's shift is then generated while the flags
             * word is live and takes the loaded byte's r3, as retail (`>> 4 & 1` gave r0). */
            fn_8044DC4C((R2Matrix *)SKIN_GLOBALS->matrixCache + skin->usedBones[i], id,
                        (node->flags & 0x10) >> 4);
            id += 3;
        }
    }
    fn_804A2F08();
    {
        mesh = (R2Mesh *)(meshHeader + 1);
        remaining = meshHeader->numMeshes;

        while (remaining-- != 0) {
            if (skin->maxWeights == 1 && skin->split.numMeshes != 0) {
                fn_8044DD1C(skin, node->meshHeader->numMeshes - (remaining + 1),
                            (node->flags >> 4) & 1);
            }
            fn_804A457C(mesh, list, atomic, ltm, node);
            list++;
            mesh++;
        }
    }
    return atomic;
}
#pragma dont_inline reset


u32 fn_80451D60(u32 mode) {
    u32 *callbacks = (u32 *)&lbl_8056D708;
    if ((mode & 1) != 0) {
        callbacks[10] = fn_8046335C(0x116, 1, (void *)fn_8044D924, (void *)fn_8044DA3C,
                                    (void *)fn_80463428, (void *)fn_8044DE74);
    }
    if ((mode & 2) != 0) {
        callbacks[11] = fn_8046335C(0x116, 2, (void *)fn_80451A6C, (void *)fn_80451B20,
                                    (void *)fn_80463428, (void *)fn_80451BCC);
    }
    return 1;
}

u32 fn_80451E0C(void) {
    u32 *callbacks = (u32 *)&lbl_8056D708;
    if (callbacks[10] != 0) {
        fn_8049B800((void *)callbacks[10]);
        callbacks[10] = 0;
    }
    if (callbacks[11] != 0) {
        fn_8049B800((void *)callbacks[11]);
        callbacks[11] = 0;
    }
    return 1;
}

u32 *fn_80451E6C(u32 *object, s32 mode) {
    u32 *record = (u32 *)fn_8044CCAC((R2Geometry *)object[6]);
    s32 value;

    switch (mode) {
    case 1:
        record[11] = 1;
        value = 1;
        break;
    case 2:
        record[11] = 2;
        value = 2;
        break;
    case 0:
    default:
        if (fn_80458C90(0x120) > 0 && fn_804A2064(object) != 0) {
            record[11] = 2;
            value = 2;
        } else {
            record[11] = 1;
            value = 1;
        }
        break;
    }
    object[0x1B] = (u32)lbl_8056D708.pipelines[value];
    return object;
}
