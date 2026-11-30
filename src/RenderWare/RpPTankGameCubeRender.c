/* RenderWare: RpPTank (particle tank, plugin 0x12F), GameCube rendering: the pipeline's render
 * callback and the vertex writers it calls.
 *
 * 0x80448D04-0x8044BAB4 (.rodata 0x8051BCF0-0x8051BD10, .sdata 0x805EDD78-0x805EDD80,
 * .sdata2 0x805FB078-0x805FB0A8). A file of its own: its .sdata2 starts on the 8-byte group at
 * 0x805FB078, behind a 4-byte hole after RpPTankGameCube.c's last constant (-1.0f at 0x805FB070),
 * which one translation unit would not leave (GC/2.7 packs a 4-byte GXColor initializer straight
 * behind a float constant).
 *
 * fn_80448D04, the render callback, is ordinary C that sets GQR6/GQR7 (special registers C cannot
 * reach) with a short asm statement before it calls the vertex writer; its constants are the first
 * 0x20 bytes of this file's .sdata2 (white and black, the vertex format's GX types and normal
 * scales, 0.5f and 255.0f). It matches (wave 43) with the GQR set-up in an inline function: retail
 * has the two u8[5] tables in ascending stack order, which is how GC/2.7 lays out an inlined
 * function's local arrays (a function's own arrays come out in descending order); white and black
 * are file-scope constants defined ahead of it (an initializer is pooled where it is parsed); GQR7
 * starts as a copy of GQR6's zero; GQR6 is written frac << 8 | type; and the ambient colour is
 * converted (u8)(s32)(255.0f * x + 0.5f) (without the s32 cast the loads schedule differently).
 *
 * Not written: fn_8044920C, fn_804495D0, fn_80449994, fn_80449D5C, fn_8044A168, fn_8044A540,
 * fn_8044A93C, fn_8044ADA8, fn_8044B210 and fn_8044B654: hand-written paired-single assembly (they
 * save r14-r31, f14-f31 and the condition register themselves), which stays unwritten, so this file
 * cannot become Matching. The data below is theirs: they reach it through the two .sdata pointers.
 *
 * Built as C with cflags_rw_c (configure.py), like RpPTankGameCube.c.
 */
#include <dolphin/types.h>
#include "Game/rw/r2.h"
#include "Game/rw/ptank.h"

typedef struct GXColor {
    u8 r;
    u8 g;
    u8 b;
    u8 a;
} GXColor;

extern s32 lbl_805F1448; /* offset of the PTank pointer in RpAtomic (RpPTank.c) */
extern s32 lbl_805F1520; /* offset of the R2VertexDesc pointer in RpGeometry */
extern s32 lbl_805F1658; /* offset of the GameCube raster extension */

/* The GX calls by their link names. */
void fn_8039494C(void);                                   /* GXClearVtxDesc */
void fn_80394500(u32 attr, u32 type);                     /* GXSetVtxDesc */
void fn_80394984(u32 format, u32 attr, u32 count, u32 type, u8 frac); /* GXSetVtxAttrFmt */
void fn_80396A6C(s32 channel, GXColor color);             /* GXSetChanAmbColor */
void fn_80396B54(s32 channel, GXColor color);             /* GXSetChanMatColor */
void fn_80396C3C(u8 count);                               /* GXSetNumChans */
void fn_80396C78(s32 channel, u8 enable, s32 ambSrc, s32 matSrc, u32 lightMask, s32 diffuseFn,
                 s32 attnFn);                             /* GXSetChanCtrl */
void fn_803951BC(u8 count);                               /* GXSetNumTexGens */
void fn_80394F3C(s32 coord, s32 func, s32 src, u32 mtx, u8 normalize, u32 postMtx);
void fn_803989A0(u8 count);                               /* GXSetNumTevStages */
void fn_80398804(s32 stage, s32 coord, s32 map, s32 color); /* GXSetTevOrder */
void fn_803982A8(s32 stage, s32 mode);                    /* GXSetTevOp */
void fn_80395B28(u32 type, u32 format, u16 numVertices);  /* GXBegin */
void fn_804950AC(R2Matrix *matrix, s32 normals);          /* load the object's matrix */
void fn_80499C38(R2Texture *texture, s32 stage);          /* set a texture on GX */
void fn_80497778(s32 enable);

/* What the vertex writers are handed: the particle count, the tank's platform flags and its
 * arrays. */
typedef void (*PTankWriter)(u16 numParticles, u32 platFlags, void *arrays);

#define PTANK_OF(atomic) R2_PLUGIN(PTank, atomic, lbl_805F1448)
#define VERTEX_DESC(geometry) R2_PLUGIN(R2VertexDesc, geometry, lbl_805F1520)
#define RASTER_EXT(raster) ((R2RasterExt *)((u8 *)(raster) + lbl_805F1658))

static const GXColor PTankWhite = {255, 255, 255, 255};
static const GXColor PTankBlack = {0, 0, 0, 255};

/* Sets GQR6 and GQR7 (quantization type and scale, both halves) for the vertex format's positions
 * and normals; GQR6 and GQR7 are special registers C cannot reach. */
static inline void PTankSetFormatGQRs(const R2VertexDesc *desc) {
    register u32 gqr6 = 0;
    register u32 gqr7 = gqr6;

    if (desc != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 normalFracs[5] = {0, 6, 0, 14, 0};

        gqr6 = (desc->frac[0] << 8) | types[desc->type[0]];
        gqr6 |= gqr6 << 16;
        gqr7 = types[desc->type[1]] | (normalFracs[desc->type[1]] << 8);
        gqr7 |= gqr7 << 16;
    }
    asm {
        mtspr GQR6, gqr6
        mtspr GQR7, gqr7
    }
}

/* The pipeline's render callback: one vertex format, channel and TEV set-up for the tank, then
 * the tank's vertex writer draws every particle as a quad. */
void *fn_80448D04(R2Atomic *atomic, R2GxNodeData *node) {
    PTank *tank = PTANK_OF(atomic);
    u32 platFlags = tank->platFlags;
    R2VertexDesc *desc = VERTEX_DESC(atomic->geometry);
    u8 enable;
    s32 ambSrc;
    s32 matSrc;
    GXColor color;
    R2Mesh *mesh;

    fn_8039494C();
    fn_80394500(9, 1);
    fn_80394984(0, 9, 1, desc->type[0], desc->frac[0]);
    if (node->flags & 0x10) {
        fn_80394500(0xA, 1);
        fn_80394984(0, 0xA, 0, desc->type[1], 0);
    }
    if (node->flags & 0x8) {
        fn_80394500(0xB, 1);
        fn_80394984(0, 0xB, 1, desc->type[0xA], 0);
    }
    if (node->flags & 0x84) {
        fn_80394500(0xD, 1);
        fn_80394984(0, 0xD, 1, desc->type[2], desc->frac[2]);
    }
    fn_804950AC(NULL, (node->flags >> 4) & 1);

    if (node->numLights > 0) {
        enable = 1;
        if (platFlags & 0x70000) {
            ambSrc = 1;
        } else {
            ambSrc = 0;
            if (platFlags & 0x80000) {
                fn_80396A6C(4, *(GXColor *)&tank->constColor);
            } else if ((s32)node->unk1C != 0) {
                const f32 *ambient = (const f32 *)node->lighting;
                color.r = (u8)(s32)(255.0f * ambient[0] + 0.5f);
                color.g = (u8)(s32)(255.0f * ambient[1] + 0.5f);
                color.b = (u8)(s32)(255.0f * ambient[2] + 0.5f);
                color.a = (u8)(s32)(255.0f * ambient[3] + 0.5f);
                fn_80396A6C(4, color);
            } else {
                fn_80396A6C(4, PTankBlack);
            }
        }
        matSrc = 0;
        fn_80396B54(4, PTankWhite);
    } else {
        enable = 0;
        ambSrc = 0;
        if (platFlags & 0x80000) {
            matSrc = 0;
            fn_80396B54(4, *(GXColor *)&tank->constColor);
        } else if (platFlags & 0x70000) {
            matSrc = 1;
        } else {
            matSrc = 0;
            if ((s32)node->unk1C != 0) {
                const f32 *ambient = (const f32 *)node->lighting;
                color.r = (u8)(s32)(255.0f * ambient[0] + 0.5f);
                color.g = (u8)(s32)(255.0f * ambient[1] + 0.5f);
                color.b = (u8)(s32)(255.0f * ambient[2] + 0.5f);
                color.a = (u8)(s32)(255.0f * ambient[3] + 0.5f);
                fn_80396B54(4, color);
            } else {
                fn_80396B54(4, PTankBlack);
            }
        }
    }
    fn_80396C3C(1);
    fn_80396C78(0, enable, ambSrc, matSrc, node->unk20, 2, 1);
    fn_80396C78(2, enable, ambSrc, matSrc, 0, 0, 2);
    fn_80396C78(5, 0, 0, 0, 0, 0, 2);

    fn_803989A0(1);
    if (node->flags & 0x84) {
        fn_803951BC(1);
        fn_80394F3C(0, 1, 4, 0x3C, 0, 0x7D);
        fn_80398804(0, 0, 0, 4);
        fn_803982A8(0, 0);
    } else {
        fn_803951BC(0);
        fn_80398804(0, 0xFF, 0xFF, 4);
        fn_803982A8(0, 4);
    }

    mesh = (R2Mesh *)(node->meshHeader + 1);
    if (node->flags & 0x84) {
        R2Texture *texture = mesh->material->texture;
        fn_80499C38(texture, 0);
        if (texture != NULL && texture->raster != NULL) {
            fn_80497778((RASTER_EXT(texture->raster->parent)->flags & 1) ^ 1);
        } else {
            fn_80497778(1);
        }
    } else {
        fn_80497778(1);
    }

    {
        R2Geometry *geometry = atomic->geometry;
        PTank *data = PTANK_OF(atomic);
        void *arrays = &data->data;
        PTankWriter writer = (PTankWriter)data->writer;
        u16 count = data->numParticles;
        u32 flags = data->platFlags;

        fn_80395B28(0x80, 0, count * 4);
        PTankSetFormatGQRs(VERTEX_DESC(geometry));
        writer(count, flags, arrays);
    }
    return atomic;
}

/* {0, pi, 0, -pi/2} and {1, 1, 4/pi^2, 1}: the coefficients of the writers' parabolic sine. */
const f32 PTankSineCoefficients[8] = {
    0.0f, 3.1415927f, 0.0f, -1.5707964f, 1.0f, 1.0f, 0.4052847f, 1.0f,
};

/* The quad corner offsets, as one paired single. */
const f32 PTankHalfOffsets[2] = {0.5f, -0.5f};

/* The GX FIFO's write-gather address. */
volatile u32 *const PTankGXFifo = (volatile u32 *)0xCC008000;

const f32 *PTankHalfOffsetsPtr = PTankHalfOffsets;
const f32 *PTankSineCoefficientsPtr = PTankSineCoefficients;
