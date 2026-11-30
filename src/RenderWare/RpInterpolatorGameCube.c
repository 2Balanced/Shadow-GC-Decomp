/* RenderWare 3.7 world plugin, GameCube: morph-target interpolation of instance data,
 * 0x80464814-0x80464A94 (wave 41 re-cut of the size-cut Game/RwCpp27). fn_80464814 interpolates an
 * atomic's two morph targets into its instanced vertex arrays: it programs GQR6 for each array's
 * format and calls fn_804649C0, a hand-written paired-single loop (no compiler prologue, psq_lux/
 * psq_stux through GQR6), kept as an asm function at the end of the file (wave 46). The file owns
 * the GQR settings (.sdata 0x805EDDE0-0x805EDDF0) and the format tables copied to the stack
 * (.sdata2 0x805FB1C0-0x805FB1D8).
 * NonMatching: fn_80464814, 30 rows, all volatile register numbers (shapesearch regb 4): retail
 * gives the positions' GQR value r6 and the morph-target base r8 (GC/2.7: r8, r6), and numbers the
 * normals' table addresses and values otherwise. What wave 46 found (58 -> 30 rows, and the pool
 * and frame are now retail's):
 * - the normals' three tables are inline lookups (NormalType, NormalSize, NormalScale): retail's
 *   .sdata2 has them types, sizes, scales and its frame types lowest, which a function's own
 *   arrays cannot give together (pool in declaration order, frame descending); an inline's array
 *   is pooled where the inline is defined and a later expansion lies lower, so the lookups are
 *   expanded scales, sizes, types;
 * - `#pragma opt_propagation off` gives the size, the morph targets, the header, the geometry and
 *   the padding retail's r31, r30/r29, r28, r27 and r26;
 * - GQR6 is written by an inline SetGQR6(register u32) (the asm statement with the inline's
 *   parameter): with the asm statement in place the one gqr variable needs an extra `mr`.
 * Declaration orders, the position of `gqr = 0`, register/u8/u32 spellings and every scoped
 * pragma change nothing under opt_propagation off (probes/RenderWare_RpInterpolatorGameCube_W46a1*.py).
 */
#include <dolphin/types.h>
#include <dolphin/gx.h>
#include <dolphin/os.h>
#include "Game/rw/r3.h"

extern s32 lbl_805F1690;            /* offset of the world plugin's globals in the engine block */

/* The world plugin keeps its default pipelines in its engine globals (an array of pointers). */
#define RPWORLDGLOBALPIPE(offset) \
    (((void **)((u8 *)lbl_805F15B4 + lbl_805F1690))[(offset) / sizeof(void *)])

s32 fn_80485D78(s32, u32, void *, void *);                 /* RwEngineRegisterPlugin */
s32 fn_8045994C(s32, u32, void *, void *, void *);         /* RpGeometryRegisterPlugin */
s32 fn_80460790(s32, u32, void *, void *, void *);         /* RpWorldSectorRegisterPlugin */
s32 fn_804647C8(void);
void fn_804626F8(void *pipeline);
void fn_80462734(void *pipeline);
void fn_8049B800(void *pipeline);                          /* RxPipelineDestroy */

void *fn_80462914(void *object, RxGCInstanceData *data);
void *fn_80463428(void *object, RxGCInstanceData *data);
void *fn_80463840(void *object, RxGCInstanceData *data);
void *fn_804639AC(void *object, RxGCInstanceData *data);
void *fn_80463DF4(void *object, RxGCInstanceData *data);
void *fn_80463F10(void *object, RxGCInstanceData *data);
RxPipeline *fn_8046335C(u32, u32, RxGCNodeCallBack, RxGCNodeCallBack, RxGCNodeCallBack,
                        RxGCNodeCallBack);
RxPipeline *fn_80463D28(u32, u32, RxGCNodeCallBack, RxGCNodeCallBack, RxGCNodeCallBack,
                        RxGCNodeCallBack);
RxPipeline *fn_8049B76C(void);                                            /* RxPipelineCreate */
RxPipeline *fn_8049CCB8(RxPipeline *pipeline);                            /* RxPipelineLock */
RxPipeline *fn_8049D0D0(RxPipeline *pipeline, u32 *firstIndex, RxNodeDefinition *nodeDef, ...);
RxPipeline *fn_8049C1E0(RxPipeline *pipeline);                            /* RxLockedPipeUnlock */
RxPipelineNode *fn_8049CFCC(RxPipeline *pipeline, const char *name, RxPipelineNode *start,
                            s32 *nodeIndex);                              /* RxPipelineFindNodeByName */
RxNodeDefinition *fn_80463D1C(void);
RxNodeDefinition *fn_804641C0(void);
void fn_80462BF0(RxPipelineNode *node, RxGCNodeCallBack callback);
void fn_80462BFC(RxPipelineNode *node, RxGCNodeCallBack callback);
void fn_80462C08(RxPipelineNode *node, RxGCNodeCallBack callback);
void fn_80462C14(RxPipelineNode *node, RxGCNodeCallBack callback);

void fn_80462FAC(RxGCVertexDesc *desc);
void fn_804630C0(RxGCVertexDesc *desc);

void fn_804641CC(u8 lightFlags, RxGCInstanceData *data);
void fn_804643E8(RpLight *light, RxGCInstanceData *data);
RwMatrix *RwFrameGetLTM(RwFrame *frame);
RwSphere *fn_804566D0(RpAtomic *atomic); /* RpAtomicGetWorldBoundingSphere */
extern s32 lbl_805F1658; /* offset of the GameCube raster extension in a raster */
void fn_80462C30(RxGCVertexDesc *desc, RxGCInstanceData *data);
void fn_804950AC(RwMatrix *matrix, s32 normals); /* load the object's matrix */
void fn_80499C38(RwTexture *texture, s32 stage); /* set a texture on GX */
void fn_80497778(s32 enable);
double fmod(double x, double y);

/* Sets a material's colour registers: the ambient colour, the material colour and the material's
 * ambient coefficient (the colour setters of RenderWare/RpMaterialGameCube.c). */
typedef void (*RpGCColourCallBack)(RwRGBAReal *ambient, RwRGBA *color, f32 scale);
RpGCColourCallBack fn_804655D4(u32 flags, u32 lightMask, s32 ambientSet, u32 alpha);
extern RwMatrix lbl_805E31CC;      /* the camera's view matrix */
s32 fn_8045AAA0(s32 size, u32 pluginID, void *constructCB, void *destructCB, void *copyCB);
RpWorld *fn_8045FEA0(const RpWorldSector *sector); /* RpWorldSectorGetWorld */
void fn_8046288C(RwResEntry *repEntry);           /* instance data destroy notify */
s32 fn_8047CF50(RwStream *stream, u32 type, u32 *lengthOut, u32 *versionOut); /* RwStreamFindChunk */
RwStream *fn_8047CEF0(RwStream *stream, u32 type, u32 size, u32 version, u32 buildNum);
RwStream *fn_8047D458(RwStream *stream, const void *ints, u32 numBytes); /* RwStreamWriteInt32 */
RwStream *fn_8047D868(RwStream *stream, void *ints, u32 numBytes);       /* RwStreamReadInt32 */
u32 fn_80480D4C(RwStream *stream, void *buffer, u32 length);             /* RwStreamRead */
RwStream *fn_80480ED0(RwStream *stream, const void *buffer, u32 length); /* RwStreamWrite */
RwV3d *fn_80482458(RwV3d *pointOut, const RwV3d *pointIn, const RwMatrix *matrix);  /* RwV3dTransformPoint */
RwV3d *fn_80482504(RwV3d *vectorOut, const RwV3d *vectorIn, const RwMatrix *matrix); /* RwV3dTransformVector */
f32 fn_8045A818(RpLight *light); /* RpLightGetConeAngle */

extern s32 lbl_805F1520; /* offset of the descriptor pointer in a geometry (render file) */

/* GQR load types and component sizes of the vertex descriptor's attribute types (u8, s8, u16,
 * s16, f32) for the positions. */
static u8 lbl_805EDDE0[8] = { 4, 6, 5, 7, 0 };
static u8 lbl_805EDDE8[8] = { 1, 1, 2, 2, 4 };

/* The paired-single interpolation loop (hand-written assembly, at the end of the file):
 * out = start + (end - start) * *scale for count vertices, through GQR6. */
void fn_804649C0(void *out, const void *start, const void *end, const f32 *scale, s32 count,
                 s32 inStride, s32 outSize, s32 outExtra);

/* GQR6 is a special register C cannot reach: set it as the SDK's headers set the GQRs. */
static inline void SetGQR6(register u32 value) {
    asm { mtspr 918, value }
}

/* The normals' format tables, one lookup each (the GQR load type, the component size and the
 * dequantisation scale): as inline functions their initializers are pooled types, sizes, scales
 * and laid out on the stack by expansion, which is retail's .sdata2 and frame. */
static inline u8 NormalType(u32 i) {
    u8 types[5] = { 4, 6, 5, 7, 0 };
    return types[i];
}

static inline u8 NormalSize(u32 i) {
    u8 sizes[5] = { 1, 1, 2, 2, 4 };
    return sizes[i];
}

static inline u8 NormalScale(u32 i) {
    u8 scales[5] = { 0, 6, 0, 14, 0 };
    return scales[i];
}

/* Interpolates an atomic's two morph targets straight into its instanced position and normal
 * arrays, with each array's quantised format programmed into GQR6. */
#pragma opt_propagation off
void fn_80464814(RpGeometry *geometry, RxGCInstanceHeader *header, RpInterpolator *interpolator) {
    u32 size;
    RpMorphTarget *start;
    RpMorphTarget *end;
    u32 extra;
    f32 scale;
    void *out;
    RxGCVertexDesc *desc;
    register u32 gqr;

    start = &geometry->morphTarget[interpolator->startMorphTarget];
    end = &geometry->morphTarget[interpolator->endMorphTarget];
    out = header->arrays[0].data;
    scale = interpolator->recipTime * interpolator->position;
    desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);
    gqr = 0;
    if (desc != NULL) {
        gqr = lbl_805EDDE0[desc->type[0]] | (desc->size[0] << 8);
        size = lbl_805EDDE8[desc->type[0]];
    } else {
        size = 4;
    }
    SetGQR6(gqr);
    fn_804649C0(out, start->verts, end->verts, &scale, geometry->numVertices, 4, size, 0);
    DCFlushRange(header->arrays[0].data, geometry->numVertices * (size * 3));
    if (geometry->flags & rpGEOMETRYNORMALS) {
        out = header->arrays[1].data;
        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);
        gqr = 0;
        if (desc != NULL) {
            u32 scaleBits = NormalScale(desc->type[1]);
            size = NormalSize(desc->type[1]);
            gqr = NormalType(desc->type[1]) | (scaleBits << 8);
            extra = (size * 6) & -(desc->size[1] != 0);
        } else {
            size = 4;
            extra = 0;
        }
        SetGQR6(gqr);
        fn_804649C0(out, start->normals, end->normals, &scale, geometry->numVertices, 4, size, extra);
        DCFlushRange(header->arrays[1].data, geometry->numVertices * (extra + size * 3));
    }
    GXInvalidateVtxCache();
}
#pragma opt_propagation reset


/* The paired-single interpolation loop: out = start + (end - start) * *scale for count vertices,
 * read and written through GQR6. Hand-written assembly in the original: no compiler prologue or
 * frame, psq_lux/psq_stux through GQR6 with indexed updates, a software-pipelined ps_madd loop and
 * a blelr exit, none of which GC/2.7 generates from C. */
asm void fn_804649C0(register void *out, register const void *start, register const void *end,
                     register const f32 *scale, register s32 count, register s32 inStride,
                     register s32 outSize, register s32 outExtra) {
    nofralloc
    andi. r11, count, 1
    srawi count, count, 1
    lfs f0, 0(scale)
    rotlwi r11, inStride, 1
    rotlwi r12, outSize, 1
    subf out, r12, out
    subf start, r11, start
    subf end, r11, end
    beq pairs
    psq_lux f1, start, r11, 1, 6
    psq_lux f2, start, inStride, 0, 6
    psq_lux f3, end, r11, 1, 6
    psq_lux f4, end, inStride, 0, 6
    ps_sub f3, f3, f1
    ps_sub f4, f4, f2
    ps_madd f1, f3, f0, f1
    ps_madd f2, f4, f0, f2
    psq_stux f1, out, r12, 1, 6
    psq_stux f2, out, outSize, 0, 6
    add out, out, outExtra
pairs:
    cmpwi count, 0
    mtctr count
    blelr
    psq_lux f1, start, r11, 0, 6
    psq_lux f2, start, r11, 0, 6
    psq_lux f3, start, r11, 0, 6
    psq_lux f4, end, r11, 0, 6
    psq_lux f5, end, r11, 0, 6
    psq_lux f6, end, r11, 0, 6
    ps_sub f4, f4, f1
    ps_sub f5, f5, f2
    ps_sub f6, f6, f3
loop:
    ps_madd f7, f4, f0, f1
    psq_lux f1, start, r11, 0, 6
    psq_lux f4, end, r11, 0, 6
    psq_stux f7, out, r12, 0, 6
    ps_madd f8, f5, f0, f2
    psq_lux f2, start, r11, 0, 6
    psq_lux f5, end, r11, 0, 6
    ps_madd f9, f6, f0, f3
    psq_lux f3, start, r11, 0, 6
    psq_lux f6, end, r11, 0, 6
    psq_stux f8, out, r12, 1, 6
    add out, out, outExtra
    ps_merge10 f8, f8, f8
    psq_stux f8, out, outSize, 1, 6
    psq_stux f9, out, outSize, 0, 6
    add out, out, outExtra
    ps_sub f4, f4, f1
    ps_sub f5, f5, f2
    ps_sub f6, f6, f3
    bdnz loop
    blr
}
