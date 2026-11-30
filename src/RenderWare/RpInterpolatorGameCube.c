/* RenderWare 3.7 world plugin, GameCube: morph-target interpolation of instance data,
 * 0x80464814-0x80464A94 (wave 41 re-cut of the size-cut Game/RwCpp27). fn_80464814 interpolates an
 * atomic's two morph targets into its instanced vertex arrays: it programs GQR6 for each array's
 * format and calls fn_804649C0, a hand-written paired-single loop (no compiler prologue, psq_l/psq_st
 * through GQR6), which stays unwritten. The file owns the GQR settings (.sdata 0x805EDDE0-0x805EDDF0)
 * and the format tables copied to the stack (.sdata2 0x805FB1C0-0x805FB1D8).
 * fn_80464814 (wave 42) sets GQR6 with a short asm statement (mtspr, a special register C cannot
 * reach); it has retail's instructions and stack, but GC/2.7 gives the component size r27 where
 * retail has r31 above the morph targets and the parameters (declaration orders and scopes probed:
 * probes/RenderWare_RpInterpolatorGameCube.py).
 * NonMatching: fn_804649C0 is assembly in the original and stays unwritten.
 * Wave 43: `#pragma opt_lifetimes off` around fn_80464814 gives the size retail's r31 (58 -> 41
 * rows; the normals' scratch registers and table copies still differ, 40 declaration orders
 * tried, probes/RenderWare_RpInterpolatorGameCube_W43.py); not kept, as it does not match.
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

/* The paired-single interpolation loop (hand-written assembly in the original, not written):
 * out = start + (end - start) * *scale for count vertices, through GQR6. */
void fn_804649C0(void *out, const void *start, const void *end, const f32 *scale, s32 count,
                 s32 inStride, s32 outSize, s32 outExtra);

/* Interpolates an atomic's two morph targets straight into its instanced position and normal
 * arrays, with each array's quantised format programmed into GQR6. */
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
    /* GQR6 is a special register C cannot reach: set it as the SDK's headers set the GQRs. */
    asm { mtspr 918, gqr }
    fn_804649C0(out, start->verts, end->verts, &scale, geometry->numVertices, 4, size, 0);
    DCFlushRange(header->arrays[0].data, geometry->numVertices * (size * 3));
    if (geometry->flags & rpGEOMETRYNORMALS) {
        out = header->arrays[1].data;
        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);
        gqr = 0;
        if (desc != NULL) {
            u8 scales[5] = { 0, 6, 0, 14, 0 };
            u8 sizes[5] = { 1, 1, 2, 2, 4 };
            u8 types[5] = { 4, 6, 5, 7, 0 };
            size = sizes[desc->type[1]];
            extra = (size * 6) & -(desc->size[1] != 0);
            gqr = types[desc->type[1]] | (scales[desc->type[1]] << 8);
        } else {
            size = 4;
            extra = 0;
        }
        /* GQR6 again (special register), for the normals. */
        asm { mtspr 918, gqr }
        fn_804649C0(out, start->normals, end->normals, &scale, geometry->numVertices, 4, size, extra);
        DCFlushRange(header->arrays[1].data, geometry->numVertices * (extra + size * 3));
    }
    GXInvalidateVtxCache();
}


/* fn_804649C0: hand-written assembly in the original, not written (declared above). */
