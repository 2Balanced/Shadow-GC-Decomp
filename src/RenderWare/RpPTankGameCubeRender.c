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
 * fn_8044920C, fn_804495D0, fn_80449994, fn_80449D5C, fn_8044A168, fn_8044A540, fn_8044A93C,
 * fn_8044ADA8, fn_8044B210 and fn_8044B654, the vertex writers, were hand-written paired-single
 * assembly (they save r14-r31, f14-f31 and the condition register themselves) and are kept as asm
 * functions at the end of the file (wave 46), with the evidence; the data below is theirs: they
 * reach it through the two .sdata pointers and PTankGXFifo, by name. Matching (wave 46).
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

/* The vertex writers, one per combination of the tank's per-particle arrays (position, colour,
 * size, matrix, 2D rotation, UVs) and constant values: each writes every particle as a quad
 * straight into the GX FIFO. Hand-written paired-single assembly in the original: they build their
 * own frame and save r14-r31, f14-f31 and the condition register themselves (mfcr/stw, stw by
 * stw), test the platform flags into cr1-cr7, read the arrays through GQR6/GQR7 with psq_l and
 * write the FIFO with psq_st, none of which a compiler prologue or GC/2.7's code does. */
asm void fn_8044920C(u16 numParticles, u32 platFlags, void *arrays) {
    nofralloc
    stwu r1, -232(r1)
    mfcr r0
    stw r0, 8(r1)
    stw r14, 16(r1)
    stw r15, 20(r1)
    stw r16, 24(r1)
    stw r17, 28(r1)
    stw r18, 32(r1)
    stw r19, 36(r1)
    stw r20, 40(r1)
    stw r21, 44(r1)
    stw r22, 48(r1)
    stw r23, 52(r1)
    stw r24, 56(r1)
    stw r25, 60(r1)
    stw r26, 64(r1)
    stw r27, 68(r1)
    stw r28, 72(r1)
    stw r29, 76(r1)
    stw r30, 80(r1)
    stw r31, 84(r1)
    stfd f14, 88(r1)
    stfd f15, 96(r1)
    stfd f16, 104(r1)
    stfd f17, 112(r1)
    stfd f18, 120(r1)
    stfd f19, 128(r1)
    stfd f20, 136(r1)
    stfd f21, 144(r1)
    stfd f22, 152(r1)
    stfd f23, 160(r1)
    stfd f24, 168(r1)
    stfd f25, 176(r1)
    stfd f26, 184(r1)
    stfd f27, 192(r1)
    stfd f28, 200(r1)
    stfd f29, 208(r1)
    stfd f30, 216(r1)
    stfd f31, 224(r1)
    rlwinm r8, r4, 0, 9, 9
    rlwinm r9, r4, 0, 8, 8
    rlwinm r10, r4, 0, 13, 13
    rlwinm r11, r4, 0, 13, 15
    rlwinm r12, r4, 0, 15, 15
    rlwinm r14, r4, 0, 14, 14
    rlwinm r15, r4, 0, 8, 11
    rlwinm r16, r4, 0, 11, 11
    rlwinm r17, r4, 0, 10, 10
    rlwinm r18, r4, 0, 7, 7
    cmplwi cr7, r11, 0
    cmplwi cr6, r15, 0
    cmplwi cr5, r18, 0
    cmplwi cr4, r16, 0
    cmplwi cr3, r17, 0
    cmplwi cr2, r12, 0
    cmplwi cr1, r14, 0
    lwz r12, PTankHalfOffsetsPtr(r0)
    lwz r23, 12(r5)
    lwz r19, 16(r5)
    psq_l f0, 0(r12), 1, 0
    beq cr7, L_80449338
    beq cr2, L_80449310
    lwz r24, 36(r5)
    lwz r20, 40(r5)
    b L_80449338
L_80449310:
    beq+ cr1, L_80449320
    lwz r24, 44(r5)
    lwz r20, 48(r5)
    b L_80449338
L_80449320:
    cmplwi r10, 0
    beq+ L_80449338
    lwz r31, 128(r5)
    lwz r30, 132(r5)
    lwz r29, 136(r5)
    lwz r28, 140(r5)
L_80449338:
    beq+ cr6, L_80449398
    beq+ cr4, L_8044934C
    lwz r25, 60(r5)
    lwz r21, 64(r5)
    b L_80449398
L_8044934C:
    beq+ cr3, L_8044935C
    lwz r25, 68(r5)
    lwz r21, 72(r5)
    b L_80449398
L_8044935C:
    cmplwi r8, 0
    beq+ L_80449380
    psq_l f23, 144(r5), 0, 0
    psq_l f21, 152(r5), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_80449398
L_80449380:
    cmplwi r9, 0
    beq L_80449398
    psq_l f23, 144(r5), 0, 0
    psq_l f22, 152(r5), 0, 0
    psq_l f21, 160(r5), 0, 0
    psq_l f20, 168(r5), 0, 0
L_80449398:
    beq+ cr5, L_804493A4
    lwz r26, 20(r5)
    lwz r22, 24(r5)
L_804493A4:
    cmpwi r3, 0
    lwz r27, PTankGXFifo(r0)
    mtctr r3
    ble L_80449530
L_804493B4:
    psq_l f9, 0(r23), 0, 0
    psq_l f8, 8(r23), 1, 0
    psq_l f7, 16(r23), 0, 0
    psq_l f6, 24(r23), 1, 0
    add r18, r23, r19
    ps_muls0 f9, f9, f0
    ps_muls0 f8, f8, f0
    ps_muls0 f7, f7, f0
    ps_muls0 f6, f6, f0
    psq_l f5, 48(r23), 0, 0
    psq_l f4, 56(r23), 1, 0
    ps_sub f17, f9, f7
    ps_sub f16, f8, f6
    ps_add f15, f9, f7
    ps_add f14, f8, f6
    ps_sub f31, f5, f17
    ps_sub f30, f4, f16
    ps_add f29, f5, f15
    ps_add f28, f4, f14
    ps_add f27, f5, f17
    ps_add f26, f4, f16
    ps_sub f25, f5, f15
    ps_sub f24, f4, f14
    dcbt r23, r19
    dcbt r18, r19
    beq cr7, L_80449448
    beq cr2, L_80449434
    lwz r31, 0(r24)
    lwz r30, 0(r24)
    lwz r29, 0(r24)
    lwz r28, 0(r24)
    b L_80449448
L_80449434:
    beq+ cr1, L_80449448
    lwz r31, 0(r24)
    lwz r30, 4(r24)
    lwz r29, 8(r24)
    lwz r28, 12(r24)
L_80449448:
    beq+ cr6, L_80449480
    beq+ cr4, L_8044946C
    psq_l f23, 0(r25), 0, 0
    psq_l f21, 8(r25), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044948C
L_8044946C:
    beq+ cr3, L_80449480
    psq_l f23, 0(r25), 0, 0
    psq_l f22, 8(r25), 0, 0
    psq_l f21, 16(r25), 0, 0
    psq_l f20, 24(r25), 0, 0
L_80449480:
    beq+ cr5, L_8044948C
    psq_l f19, 0(r26), 0, 0
    psq_l f18, 8(r26), 1, 0
L_8044948C:
    psq_st f31, 0(r27), 0, 6
    psq_st f30, 0(r27), 1, 6
    beq+ cr5, L_804494A0
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_804494A0:
    beq cr7, L_804494A8
    stw r31, 0(r27)
L_804494A8:
    beq+ cr6, L_804494B0
    psq_st f20, 0(r27), 0, 0
L_804494B0:
    psq_st f29, 0(r27), 0, 6
    psq_st f28, 0(r27), 1, 6
    beq+ cr5, L_804494C4
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_804494C4:
    beq cr7, L_804494CC
    stw r30, 0(r27)
L_804494CC:
    beq+ cr6, L_804494D4
    psq_st f23, 0(r27), 0, 0
L_804494D4:
    psq_st f27, 0(r27), 0, 6
    psq_st f26, 0(r27), 1, 6
    beq+ cr5, L_804494E8
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_804494E8:
    beq cr7, L_804494F0
    stw r29, 0(r27)
L_804494F0:
    beq+ cr6, L_804494F8
    psq_st f22, 0(r27), 0, 0
L_804494F8:
    psq_st f25, 0(r27), 0, 6
    psq_st f24, 0(r27), 1, 6
    add r23, r23, r19
    beq+ cr5, L_80449514
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
    add r26, r26, r22
L_80449514:
    beq cr7, L_80449520
    stw r28, 0(r27)
    add r24, r24, r20
L_80449520:
    beq+ cr6, L_8044952C
    psq_st f21, 0(r27), 0, 0
    add r25, r25, r21
L_8044952C:
    bdnz L_804493B4
L_80449530:
    lwz r0, 8(r1)
    mtcrf 255, r0
    lwz r14, 16(r1)
    lwz r15, 20(r1)
    lwz r16, 24(r1)
    lwz r17, 28(r1)
    lwz r18, 32(r1)
    lwz r19, 36(r1)
    lwz r20, 40(r1)
    lwz r21, 44(r1)
    lwz r22, 48(r1)
    lwz r23, 52(r1)
    lwz r24, 56(r1)
    lwz r25, 60(r1)
    lwz r26, 64(r1)
    lwz r27, 68(r1)
    lwz r28, 72(r1)
    lwz r29, 76(r1)
    lwz r30, 80(r1)
    lwz r31, 84(r1)
    lfd f14, 88(r1)
    lfd f15, 96(r1)
    lfd f16, 104(r1)
    lfd f17, 112(r1)
    lfd f18, 120(r1)
    lfd f19, 128(r1)
    lfd f20, 136(r1)
    lfd f21, 144(r1)
    lfd f22, 152(r1)
    lfd f23, 160(r1)
    lfd f24, 168(r1)
    lfd f25, 176(r1)
    lfd f26, 184(r1)
    lfd f27, 192(r1)
    lfd f28, 200(r1)
    lfd f29, 208(r1)
    lfd f30, 216(r1)
    lfd f31, 224(r1)
    addi r1, r1, 232
    blr
}

asm void fn_804495D0(u16 numParticles, u32 platFlags, void *arrays) {
    nofralloc
    stwu r1, -232(r1)
    mfcr r0
    stw r0, 8(r1)
    stw r14, 16(r1)
    stw r15, 20(r1)
    stw r16, 24(r1)
    stw r17, 28(r1)
    stw r18, 32(r1)
    stw r19, 36(r1)
    stw r20, 40(r1)
    stw r21, 44(r1)
    stw r22, 48(r1)
    stw r23, 52(r1)
    stw r24, 56(r1)
    stw r25, 60(r1)
    stw r26, 64(r1)
    stw r27, 68(r1)
    stw r28, 72(r1)
    stw r29, 76(r1)
    stw r30, 80(r1)
    stw r31, 84(r1)
    stfd f14, 88(r1)
    stfd f15, 96(r1)
    stfd f16, 104(r1)
    stfd f17, 112(r1)
    stfd f18, 120(r1)
    stfd f19, 128(r1)
    stfd f20, 136(r1)
    stfd f21, 144(r1)
    stfd f22, 152(r1)
    stfd f23, 160(r1)
    stfd f24, 168(r1)
    stfd f25, 176(r1)
    stfd f26, 184(r1)
    stfd f27, 192(r1)
    stfd f28, 200(r1)
    stfd f29, 208(r1)
    stfd f30, 216(r1)
    stfd f31, 224(r1)
    rlwinm r8, r4, 0, 9, 9
    rlwinm r9, r4, 0, 8, 8
    rlwinm r10, r4, 0, 13, 13
    rlwinm r11, r4, 0, 13, 15
    rlwinm r12, r4, 0, 15, 15
    rlwinm r14, r4, 0, 14, 14
    rlwinm r15, r4, 0, 8, 11
    rlwinm r16, r4, 0, 11, 11
    rlwinm r17, r4, 0, 10, 10
    rlwinm r18, r4, 0, 7, 7
    cmplwi cr7, r11, 0
    cmplwi cr6, r15, 0
    cmplwi cr5, r18, 0
    cmplwi cr4, r16, 0
    cmplwi cr3, r17, 0
    cmplwi cr2, r12, 0
    cmplwi cr1, r14, 0
    lwz r12, PTankHalfOffsetsPtr(r0)
    psq_l f1, 104(r5), 0, 0
    psq_l f0, 0(r12), 0, 0
    lwz r23, 12(r5)
    lwz r19, 16(r5)
    beq cr7, L_80449700
    beq cr2, L_804496D8
    lwz r24, 36(r5)
    lwz r20, 40(r5)
    b L_80449700
L_804496D8:
    beq+ cr1, L_804496E8
    lwz r24, 44(r5)
    lwz r20, 48(r5)
    b L_80449700
L_804496E8:
    cmplwi r10, 0
    beq+ L_80449700
    lwz r31, 128(r5)
    lwz r30, 132(r5)
    lwz r29, 136(r5)
    lwz r28, 140(r5)
L_80449700:
    beq+ cr6, L_80449760
    beq+ cr4, L_80449714
    lwz r25, 60(r5)
    lwz r21, 64(r5)
    b L_80449760
L_80449714:
    beq+ cr3, L_80449724
    lwz r25, 68(r5)
    lwz r21, 72(r5)
    b L_80449760
L_80449724:
    cmplwi r8, 0
    beq+ L_80449748
    psq_l f23, 144(r5), 0, 0
    psq_l f21, 152(r5), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_80449760
L_80449748:
    cmplwi r9, 0
    beq L_80449760
    psq_l f23, 144(r5), 0, 0
    psq_l f22, 152(r5), 0, 0
    psq_l f21, 160(r5), 0, 0
    psq_l f20, 168(r5), 0, 0
L_80449760:
    beq+ cr5, L_8044976C
    lwz r26, 20(r5)
    lwz r22, 24(r5)
L_8044976C:
    cmpwi r3, 0
    lwz r27, PTankGXFifo(r0)
    mtctr r3
    ble L_804498F4
L_8044977C:
    psq_l f9, 0(r23), 0, 0
    psq_l f8, 8(r23), 1, 0
    psq_l f5, 48(r23), 0, 0
    psq_l f4, 56(r23), 1, 0
    psq_l f7, 16(r23), 0, 0
    psq_l f6, 24(r23), 1, 0
    ps_madds0 f5, f9, f1, f5
    ps_madds0 f4, f8, f1, f4
    ps_muls0 f13, f9, f0
    ps_muls0 f12, f8, f0
    ps_madds1 f5, f7, f1, f5
    ps_madds1 f4, f6, f1, f4
    ps_madds1 f11, f7, f0, f13
    ps_madds1 f10, f6, f0, f12
    ps_madds0 f13, f7, f0, f13
    ps_madds0 f12, f6, f0, f12
    ps_sub f31, f5, f11
    ps_sub f30, f4, f10
    ps_add f29, f5, f13
    ps_add f28, f4, f12
    ps_add f27, f5, f11
    ps_add f26, f4, f10
    ps_sub f25, f5, f13
    ps_sub f24, f4, f12
    beq cr7, L_8044980C
    beq cr2, L_804497F8
    lwz r31, 0(r24)
    lwz r30, 0(r24)
    lwz r29, 0(r24)
    lwz r28, 0(r24)
    b L_8044980C
L_804497F8:
    beq+ cr1, L_8044980C
    lwz r31, 0(r24)
    lwz r30, 4(r24)
    lwz r29, 8(r24)
    lwz r28, 12(r24)
L_8044980C:
    beq+ cr6, L_80449844
    beq+ cr4, L_80449830
    psq_l f23, 0(r25), 0, 0
    psq_l f21, 8(r25), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_80449850
L_80449830:
    beq+ cr3, L_80449844
    psq_l f23, 0(r25), 0, 0
    psq_l f22, 8(r25), 0, 0
    psq_l f21, 16(r25), 0, 0
    psq_l f20, 24(r25), 0, 0
L_80449844:
    beq+ cr5, L_80449850
    psq_l f19, 0(r26), 0, 0
    psq_l f18, 8(r26), 1, 0
L_80449850:
    psq_st f31, 0(r27), 0, 6
    psq_st f30, 0(r27), 1, 6
    beq+ cr5, L_80449864
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_80449864:
    beq cr7, L_8044986C
    stw r31, 0(r27)
L_8044986C:
    beq+ cr6, L_80449874
    psq_st f20, 0(r27), 0, 0
L_80449874:
    psq_st f29, 0(r27), 0, 6
    psq_st f28, 0(r27), 1, 6
    beq+ cr5, L_80449888
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_80449888:
    beq cr7, L_80449890
    stw r30, 0(r27)
L_80449890:
    beq+ cr6, L_80449898
    psq_st f23, 0(r27), 0, 0
L_80449898:
    psq_st f27, 0(r27), 0, 6
    psq_st f26, 0(r27), 1, 6
    beq+ cr5, L_804498AC
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_804498AC:
    beq cr7, L_804498B4
    stw r29, 0(r27)
L_804498B4:
    beq+ cr6, L_804498BC
    psq_st f22, 0(r27), 0, 0
L_804498BC:
    psq_st f25, 0(r27), 0, 6
    psq_st f24, 0(r27), 1, 6
    add r23, r23, r19
    beq+ cr5, L_804498D8
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
    add r26, r26, r22
L_804498D8:
    beq cr7, L_804498E4
    stw r28, 0(r27)
    add r24, r24, r20
L_804498E4:
    beq+ cr6, L_804498F0
    psq_st f21, 0(r27), 0, 0
    add r25, r25, r21
L_804498F0:
    bdnz L_8044977C
L_804498F4:
    lwz r0, 8(r1)
    mtcrf 255, r0
    lwz r14, 16(r1)
    lwz r15, 20(r1)
    lwz r16, 24(r1)
    lwz r17, 28(r1)
    lwz r18, 32(r1)
    lwz r19, 36(r1)
    lwz r20, 40(r1)
    lwz r21, 44(r1)
    lwz r22, 48(r1)
    lwz r23, 52(r1)
    lwz r24, 56(r1)
    lwz r25, 60(r1)
    lwz r26, 64(r1)
    lwz r27, 68(r1)
    lwz r28, 72(r1)
    lwz r29, 76(r1)
    lwz r30, 80(r1)
    lwz r31, 84(r1)
    lfd f14, 88(r1)
    lfd f15, 96(r1)
    lfd f16, 104(r1)
    lfd f17, 112(r1)
    lfd f18, 120(r1)
    lfd f19, 128(r1)
    lfd f20, 136(r1)
    lfd f21, 144(r1)
    lfd f22, 152(r1)
    lfd f23, 160(r1)
    lfd f24, 168(r1)
    lfd f25, 176(r1)
    lfd f26, 184(r1)
    lfd f27, 192(r1)
    lfd f28, 200(r1)
    lfd f29, 208(r1)
    lfd f30, 216(r1)
    lfd f31, 224(r1)
    addi r1, r1, 232
    blr
}

asm void fn_80449994(u16 numParticles, u32 platFlags, void *arrays) {
    nofralloc
    stwu r1, -232(r1)
    mfcr r0
    stw r0, 8(r1)
    stw r14, 16(r1)
    stw r15, 20(r1)
    stw r16, 24(r1)
    stw r17, 28(r1)
    stw r18, 32(r1)
    stw r19, 36(r1)
    stw r20, 40(r1)
    stw r21, 44(r1)
    stw r22, 48(r1)
    stw r23, 52(r1)
    stw r24, 56(r1)
    stw r25, 60(r1)
    stw r26, 64(r1)
    stw r27, 68(r1)
    stw r28, 72(r1)
    stw r29, 76(r1)
    stw r30, 80(r1)
    stw r31, 84(r1)
    stfd f14, 88(r1)
    stfd f15, 96(r1)
    stfd f16, 104(r1)
    stfd f17, 112(r1)
    stfd f18, 120(r1)
    stfd f19, 128(r1)
    stfd f20, 136(r1)
    stfd f21, 144(r1)
    stfd f22, 152(r1)
    stfd f23, 160(r1)
    stfd f24, 168(r1)
    stfd f25, 176(r1)
    stfd f26, 184(r1)
    stfd f27, 192(r1)
    stfd f28, 200(r1)
    stfd f29, 208(r1)
    stfd f30, 216(r1)
    stfd f31, 224(r1)
    rlwinm r8, r4, 0, 9, 9
    rlwinm r9, r4, 0, 8, 8
    rlwinm r10, r4, 0, 13, 13
    rlwinm r11, r4, 0, 13, 15
    rlwinm r12, r4, 0, 15, 15
    rlwinm r14, r4, 0, 14, 14
    rlwinm r15, r4, 0, 8, 11
    rlwinm r16, r4, 0, 11, 11
    rlwinm r17, r4, 0, 10, 10
    rlwinm r18, r4, 0, 7, 7
    cmplwi cr7, r11, 0
    cmplwi cr6, r15, 0
    cmplwi cr5, r18, 0
    cmplwi cr4, r16, 0
    cmplwi cr3, r17, 0
    cmplwi cr2, r12, 0
    cmplwi cr1, r14, 0
    lwz r12, PTankHalfOffsetsPtr(r0)
    lwz r23, 4(r5)
    lwz r19, 8(r5)
    lwz r11, 76(r5)
    psq_l f13, 112(r5), 0, 0
    psq_l f1, 0(r12), 1, 0
    psq_l f5, 0(r11), 0, 0
    psq_l f4, 8(r11), 1, 0
    ps_muls0 f12, f13, f1
    psq_l f3, 12(r11), 0, 0
    psq_l f2, 20(r11), 1, 0
    ps_muls0 f9, f5, f12
    ps_muls0 f8, f4, f12
    ps_muls1 f7, f3, f12
    ps_muls1 f6, f2, f12
    ps_add f15, f9, f7
    ps_add f14, f8, f6
    ps_sub f17, f9, f7
    ps_sub f16, f8, f6
    beq cr7, L_80449AFC
    beq cr2, L_80449AD4
    lwz r24, 36(r5)
    lwz r20, 40(r5)
    b L_80449AFC
L_80449AD4:
    beq+ cr1, L_80449AE4
    lwz r24, 44(r5)
    lwz r20, 48(r5)
    b L_80449AFC
L_80449AE4:
    cmplwi r10, 0
    beq+ L_80449AFC
    lwz r31, 128(r5)
    lwz r30, 132(r5)
    lwz r29, 136(r5)
    lwz r28, 140(r5)
L_80449AFC:
    beq+ cr6, L_80449B5C
    beq+ cr4, L_80449B10
    lwz r25, 60(r5)
    lwz r21, 64(r5)
    b L_80449B5C
L_80449B10:
    beq+ cr3, L_80449B20
    lwz r25, 68(r5)
    lwz r21, 72(r5)
    b L_80449B5C
L_80449B20:
    cmplwi r8, 0
    beq+ L_80449B44
    psq_l f23, 144(r5), 0, 0
    psq_l f21, 152(r5), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_80449B5C
L_80449B44:
    cmplwi r9, 0
    beq L_80449B5C
    psq_l f23, 144(r5), 0, 0
    psq_l f22, 152(r5), 0, 0
    psq_l f21, 160(r5), 0, 0
    psq_l f20, 168(r5), 0, 0
L_80449B5C:
    beq+ cr5, L_80449B68
    lwz r26, 20(r5)
    lwz r22, 24(r5)
L_80449B68:
    cmpwi r3, 0
    lwz r27, PTankGXFifo(r0)
    mtctr r3
    ble L_80449CBC
L_80449B78:
    psq_l f9, 0(r23), 0, 0
    psq_l f8, 8(r23), 1, 0
    nop
    ps_sub f31, f9, f15
    ps_sub f30, f8, f14
    ps_add f29, f9, f17
    ps_add f28, f8, f16
    ps_add f27, f9, f15
    ps_add f26, f8, f14
    ps_sub f25, f9, f17
    ps_sub f24, f8, f16
    beq cr7, L_80449BD4
    beq cr2, L_80449BC0
    lwz r31, 0(r24)
    lwz r30, 0(r24)
    lwz r29, 0(r24)
    lwz r28, 0(r24)
    b L_80449BD4
L_80449BC0:
    beq+ cr1, L_80449BD4
    lwz r31, 0(r24)
    lwz r30, 4(r24)
    lwz r29, 8(r24)
    lwz r28, 12(r24)
L_80449BD4:
    beq+ cr6, L_80449C0C
    beq+ cr4, L_80449BF8
    psq_l f23, 0(r25), 0, 0
    psq_l f21, 8(r25), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_80449C18
L_80449BF8:
    beq+ cr3, L_80449C0C
    psq_l f23, 0(r25), 0, 0
    psq_l f22, 8(r25), 0, 0
    psq_l f21, 16(r25), 0, 0
    psq_l f20, 24(r25), 0, 0
L_80449C0C:
    beq+ cr5, L_80449C18
    psq_l f19, 0(r26), 0, 0
    psq_l f18, 8(r26), 1, 0
L_80449C18:
    psq_st f31, 0(r27), 0, 6
    psq_st f30, 0(r27), 1, 6
    beq+ cr5, L_80449C2C
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_80449C2C:
    beq cr7, L_80449C34
    stw r31, 0(r27)
L_80449C34:
    beq+ cr6, L_80449C3C
    psq_st f20, 0(r27), 0, 0
L_80449C3C:
    psq_st f29, 0(r27), 0, 6
    psq_st f28, 0(r27), 1, 6
    beq+ cr5, L_80449C50
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_80449C50:
    beq cr7, L_80449C58
    stw r30, 0(r27)
L_80449C58:
    beq+ cr6, L_80449C60
    psq_st f23, 0(r27), 0, 0
L_80449C60:
    psq_st f27, 0(r27), 0, 6
    psq_st f26, 0(r27), 1, 6
    beq+ cr5, L_80449C74
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_80449C74:
    beq cr7, L_80449C7C
    stw r29, 0(r27)
L_80449C7C:
    beq+ cr6, L_80449C84
    psq_st f22, 0(r27), 0, 0
L_80449C84:
    psq_st f25, 0(r27), 0, 6
    psq_st f24, 0(r27), 1, 6
    add r23, r23, r19
    beq+ cr5, L_80449CA0
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
    add r26, r26, r22
L_80449CA0:
    beq cr7, L_80449CAC
    stw r28, 0(r27)
    add r24, r24, r20
L_80449CAC:
    beq+ cr6, L_80449CB8
    psq_st f21, 0(r27), 0, 0
    add r25, r25, r21
L_80449CB8:
    bdnz L_80449B78
L_80449CBC:
    lwz r0, 8(r1)
    mtcrf 255, r0
    lwz r14, 16(r1)
    lwz r15, 20(r1)
    lwz r16, 24(r1)
    lwz r17, 28(r1)
    lwz r18, 32(r1)
    lwz r19, 36(r1)
    lwz r20, 40(r1)
    lwz r21, 44(r1)
    lwz r22, 48(r1)
    lwz r23, 52(r1)
    lwz r24, 56(r1)
    lwz r25, 60(r1)
    lwz r26, 64(r1)
    lwz r27, 68(r1)
    lwz r28, 72(r1)
    lwz r29, 76(r1)
    lwz r30, 80(r1)
    lwz r31, 84(r1)
    lfd f14, 88(r1)
    lfd f15, 96(r1)
    lfd f16, 104(r1)
    lfd f17, 112(r1)
    lfd f18, 120(r1)
    lfd f19, 128(r1)
    lfd f20, 136(r1)
    lfd f21, 144(r1)
    lfd f22, 152(r1)
    lfd f23, 160(r1)
    lfd f24, 168(r1)
    lfd f25, 176(r1)
    lfd f26, 184(r1)
    lfd f27, 192(r1)
    lfd f28, 200(r1)
    lfd f29, 208(r1)
    lfd f30, 216(r1)
    lfd f31, 224(r1)
    addi r1, r1, 232
    blr
}

asm void fn_80449D5C(u16 numParticles, u32 platFlags, void *arrays) {
    nofralloc
    stwu r1, -232(r1)
    mfcr r0
    stw r0, 8(r1)
    stw r14, 16(r1)
    stw r15, 20(r1)
    stw r16, 24(r1)
    stw r17, 28(r1)
    stw r18, 32(r1)
    stw r19, 36(r1)
    stw r20, 40(r1)
    stw r21, 44(r1)
    stw r22, 48(r1)
    stw r23, 52(r1)
    stw r24, 56(r1)
    stw r25, 60(r1)
    stw r26, 64(r1)
    stw r27, 68(r1)
    stw r28, 72(r1)
    stw r29, 76(r1)
    stw r30, 80(r1)
    stw r31, 84(r1)
    stfd f14, 88(r1)
    stfd f15, 96(r1)
    stfd f16, 104(r1)
    stfd f17, 112(r1)
    stfd f18, 120(r1)
    stfd f19, 128(r1)
    stfd f20, 136(r1)
    stfd f21, 144(r1)
    stfd f22, 152(r1)
    stfd f23, 160(r1)
    stfd f24, 168(r1)
    stfd f25, 176(r1)
    stfd f26, 184(r1)
    stfd f27, 192(r1)
    stfd f28, 200(r1)
    stfd f29, 208(r1)
    stfd f30, 216(r1)
    stfd f31, 224(r1)
    rlwinm r8, r4, 0, 9, 9
    rlwinm r9, r4, 0, 8, 8
    rlwinm r10, r4, 0, 13, 13
    rlwinm r11, r4, 0, 13, 15
    rlwinm r12, r4, 0, 15, 15
    rlwinm r14, r4, 0, 14, 14
    rlwinm r15, r4, 0, 8, 11
    rlwinm r16, r4, 0, 11, 11
    rlwinm r17, r4, 0, 10, 10
    rlwinm r18, r4, 0, 7, 7
    cmplwi cr7, r11, 0
    cmplwi cr6, r15, 0
    cmplwi cr5, r18, 0
    cmplwi cr4, r16, 0
    cmplwi cr3, r17, 0
    cmplwi cr2, r12, 0
    cmplwi cr1, r14, 0
    lwz r11, 76(r5)
    lwz r12, PTankHalfOffsetsPtr(r0)
    psq_l f11, 104(r5), 0, 0
    psq_l f5, 0(r11), 0, 0
    psq_l f4, 8(r11), 1, 0
    ps_neg f11, f11
    psq_l f3, 12(r11), 0, 0
    psq_l f2, 20(r11), 1, 0
    ps_muls0 f17, f5, f11
    ps_muls0 f16, f4, f11
    ps_muls1 f15, f3, f11
    ps_muls1 f14, f2, f11
    psq_l f13, 112(r5), 0, 0
    psq_l f1, 0(r12), 1, 0
    ps_add f31, f17, f15
    ps_add f30, f16, f14
    ps_muls0 f12, f13, f1
    lwz r23, 4(r5)
    lwz r19, 8(r5)
    ps_muls0 f9, f5, f12
    ps_muls0 f8, f4, f12
    ps_muls1 f7, f3, f12
    ps_muls1 f6, f2, f12
    nop
    ps_add f27, f9, f7
    ps_add f26, f8, f6
    ps_sub f29, f9, f7
    ps_sub f28, f8, f6
    ps_sub f17, f31, f27
    ps_sub f16, f30, f26
    ps_add f15, f31, f29
    ps_add f14, f30, f28
    ps_add f13, f31, f27
    ps_add f12, f30, f26
    ps_sub f11, f31, f29
    ps_sub f10, f30, f28
    beq cr7, L_80449F08
    beq cr2, L_80449EE0
    lwz r24, 36(r5)
    lwz r20, 40(r5)
    b L_80449F08
L_80449EE0:
    beq+ cr1, L_80449EF0
    lwz r24, 44(r5)
    lwz r20, 48(r5)
    b L_80449F08
L_80449EF0:
    cmplwi r10, 0
    beq+ L_80449F08
    lwz r31, 128(r5)
    lwz r30, 132(r5)
    lwz r29, 136(r5)
    lwz r28, 140(r5)
L_80449F08:
    beq+ cr6, L_80449F68
    beq+ cr4, L_80449F1C
    lwz r25, 60(r5)
    lwz r21, 64(r5)
    b L_80449F68
L_80449F1C:
    beq+ cr3, L_80449F2C
    lwz r25, 68(r5)
    lwz r21, 72(r5)
    b L_80449F68
L_80449F2C:
    cmplwi r8, 0
    beq+ L_80449F50
    psq_l f23, 144(r5), 0, 0
    psq_l f21, 152(r5), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_80449F68
L_80449F50:
    cmplwi r9, 0
    beq L_80449F68
    psq_l f23, 144(r5), 0, 0
    psq_l f22, 152(r5), 0, 0
    psq_l f21, 160(r5), 0, 0
    psq_l f20, 168(r5), 0, 0
L_80449F68:
    beq+ cr5, L_80449F74
    lwz r26, 20(r5)
    lwz r22, 24(r5)
L_80449F74:
    cmpwi r3, 0
    lwz r27, PTankGXFifo(r0)
    mtctr r3
    ble L_8044A0C8
L_80449F84:
    psq_l f9, 0(r23), 0, 0
    psq_l f8, 8(r23), 1, 0
    nop
    ps_add f31, f9, f17
    ps_add f30, f8, f16
    ps_add f29, f9, f15
    ps_add f28, f8, f14
    ps_add f27, f9, f13
    ps_add f26, f8, f12
    ps_add f25, f9, f11
    ps_add f24, f8, f10
    beq cr7, L_80449FE0
    beq cr2, L_80449FCC
    lwz r31, 0(r24)
    lwz r30, 0(r24)
    lwz r29, 0(r24)
    lwz r28, 0(r24)
    b L_80449FE0
L_80449FCC:
    beq+ cr1, L_80449FE0
    lwz r31, 0(r24)
    lwz r30, 4(r24)
    lwz r29, 8(r24)
    lwz r28, 12(r24)
L_80449FE0:
    beq+ cr6, L_8044A018
    beq+ cr4, L_8044A004
    psq_l f23, 0(r25), 0, 0
    psq_l f21, 8(r25), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044A024
L_8044A004:
    beq+ cr3, L_8044A018
    psq_l f23, 0(r25), 0, 0
    psq_l f22, 8(r25), 0, 0
    psq_l f21, 16(r25), 0, 0
    psq_l f20, 24(r25), 0, 0
L_8044A018:
    beq+ cr5, L_8044A024
    psq_l f19, 0(r26), 0, 0
    psq_l f18, 8(r26), 1, 0
L_8044A024:
    psq_st f31, 0(r27), 0, 6
    psq_st f30, 0(r27), 1, 6
    beq+ cr5, L_8044A038
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044A038:
    beq cr7, L_8044A040
    stw r31, 0(r27)
L_8044A040:
    beq+ cr6, L_8044A048
    psq_st f20, 0(r27), 0, 0
L_8044A048:
    psq_st f29, 0(r27), 0, 6
    psq_st f28, 0(r27), 1, 6
    beq+ cr5, L_8044A05C
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044A05C:
    beq cr7, L_8044A064
    stw r30, 0(r27)
L_8044A064:
    beq+ cr6, L_8044A06C
    psq_st f23, 0(r27), 0, 0
L_8044A06C:
    psq_st f27, 0(r27), 0, 6
    psq_st f26, 0(r27), 1, 6
    beq+ cr5, L_8044A080
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044A080:
    beq cr7, L_8044A088
    stw r29, 0(r27)
L_8044A088:
    beq+ cr6, L_8044A090
    psq_st f22, 0(r27), 0, 0
L_8044A090:
    psq_st f25, 0(r27), 0, 6
    psq_st f24, 0(r27), 1, 6
    add r23, r23, r19
    beq+ cr5, L_8044A0AC
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
    add r26, r26, r22
L_8044A0AC:
    beq cr7, L_8044A0B8
    stw r28, 0(r27)
    add r24, r24, r20
L_8044A0B8:
    beq+ cr6, L_8044A0C4
    psq_st f21, 0(r27), 0, 0
    add r25, r25, r21
L_8044A0C4:
    bdnz L_80449F84
L_8044A0C8:
    lwz r0, 8(r1)
    mtcrf 255, r0
    lwz r14, 16(r1)
    lwz r15, 20(r1)
    lwz r16, 24(r1)
    lwz r17, 28(r1)
    lwz r18, 32(r1)
    lwz r19, 36(r1)
    lwz r20, 40(r1)
    lwz r21, 44(r1)
    lwz r22, 48(r1)
    lwz r23, 52(r1)
    lwz r24, 56(r1)
    lwz r25, 60(r1)
    lwz r26, 64(r1)
    lwz r27, 68(r1)
    lwz r28, 72(r1)
    lwz r29, 76(r1)
    lwz r30, 80(r1)
    lwz r31, 84(r1)
    lfd f14, 88(r1)
    lfd f15, 96(r1)
    lfd f16, 104(r1)
    lfd f17, 112(r1)
    lfd f18, 120(r1)
    lfd f19, 128(r1)
    lfd f20, 136(r1)
    lfd f21, 144(r1)
    lfd f22, 152(r1)
    lfd f23, 160(r1)
    lfd f24, 168(r1)
    lfd f25, 176(r1)
    lfd f26, 184(r1)
    lfd f27, 192(r1)
    lfd f28, 200(r1)
    lfd f29, 208(r1)
    lfd f30, 216(r1)
    lfd f31, 224(r1)
    addi r1, r1, 232
    blr
}

asm void fn_8044A168(u16 numParticles, u32 platFlags, void *arrays) {
    nofralloc
    stwu r1, -232(r1)
    mfcr r0
    stw r0, 8(r1)
    stw r14, 16(r1)
    stw r15, 20(r1)
    stw r16, 24(r1)
    stw r17, 28(r1)
    stw r18, 32(r1)
    stw r19, 36(r1)
    stw r20, 40(r1)
    stw r21, 44(r1)
    stw r22, 48(r1)
    stw r23, 52(r1)
    stw r24, 56(r1)
    stw r25, 60(r1)
    stw r26, 64(r1)
    stw r27, 68(r1)
    stw r28, 72(r1)
    stw r29, 76(r1)
    stw r30, 80(r1)
    stw r31, 84(r1)
    stfd f14, 88(r1)
    stfd f15, 96(r1)
    stfd f16, 104(r1)
    stfd f17, 112(r1)
    stfd f18, 120(r1)
    stfd f19, 128(r1)
    stfd f20, 136(r1)
    stfd f21, 144(r1)
    stfd f22, 152(r1)
    stfd f23, 160(r1)
    stfd f24, 168(r1)
    stfd f25, 176(r1)
    stfd f26, 184(r1)
    stfd f27, 192(r1)
    stfd f28, 200(r1)
    stfd f29, 208(r1)
    stfd f30, 216(r1)
    stfd f31, 224(r1)
    rlwinm r8, r4, 0, 9, 9
    rlwinm r9, r4, 0, 8, 8
    rlwinm r10, r4, 0, 13, 13
    rlwinm r11, r4, 0, 13, 15
    rlwinm r12, r4, 0, 15, 15
    rlwinm r14, r4, 0, 14, 14
    rlwinm r15, r4, 0, 8, 11
    rlwinm r16, r4, 0, 11, 11
    rlwinm r17, r4, 0, 10, 10
    rlwinm r18, r4, 0, 7, 7
    cmplwi cr7, r11, 0
    cmplwi cr6, r15, 0
    cmplwi cr5, r18, 0
    cmplwi cr4, r16, 0
    cmplwi cr3, r17, 0
    cmplwi cr2, r12, 0
    cmplwi cr1, r14, 0
    lwz r23, 4(r5)
    lwz r19, 8(r5)
    lwz r18, 28(r5)
    lwz r17, 32(r5)
    lwz r12, PTankHalfOffsetsPtr(r0)
    lwz r11, 76(r5)
    psq_l f1, 0(r12), 1, 0
    psq_l f5, 0(r11), 0, 0
    psq_l f4, 8(r11), 1, 0
    psq_l f3, 12(r11), 0, 0
    psq_l f2, 20(r11), 1, 0
    beq cr7, L_8044A2B0
    beq cr2, L_8044A288
    lwz r24, 36(r5)
    lwz r20, 40(r5)
    b L_8044A2B0
L_8044A288:
    beq+ cr1, L_8044A298
    lwz r24, 44(r5)
    lwz r20, 48(r5)
    b L_8044A2B0
L_8044A298:
    cmplwi r10, 0
    beq+ L_8044A2B0
    lwz r31, 128(r5)
    lwz r30, 132(r5)
    lwz r29, 136(r5)
    lwz r28, 140(r5)
L_8044A2B0:
    beq+ cr6, L_8044A310
    beq+ cr4, L_8044A2C4
    lwz r25, 60(r5)
    lwz r21, 64(r5)
    b L_8044A310
L_8044A2C4:
    beq+ cr3, L_8044A2D4
    lwz r25, 68(r5)
    lwz r21, 72(r5)
    b L_8044A310
L_8044A2D4:
    cmplwi r8, 0
    beq+ L_8044A2F8
    psq_l f23, 144(r5), 0, 0
    psq_l f21, 152(r5), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044A310
L_8044A2F8:
    cmplwi r9, 0
    beq L_8044A310
    psq_l f23, 144(r5), 0, 0
    psq_l f22, 152(r5), 0, 0
    psq_l f21, 160(r5), 0, 0
    psq_l f20, 168(r5), 0, 0
L_8044A310:
    beq+ cr5, L_8044A31C
    lwz r26, 20(r5)
    lwz r22, 24(r5)
L_8044A31C:
    cmpwi r3, 0
    lwz r27, PTankGXFifo(r0)
    mtctr r3
    ble L_8044A4A0
L_8044A32C:
    psq_l f13, 0(r18), 0, 0
    psq_l f11, 0(r23), 0, 0
    psq_l f10, 8(r23), 1, 0
    ps_muls0 f12, f13, f1
    nop
    nop
    ps_muls0 f9, f5, f12
    ps_muls0 f8, f4, f12
    ps_muls1 f7, f3, f12
    ps_muls1 f6, f2, f12
    ps_add f15, f9, f7
    ps_add f14, f8, f6
    ps_sub f17, f9, f7
    ps_sub f16, f8, f6
    ps_add f27, f11, f15
    ps_add f26, f10, f14
    ps_add f29, f11, f17
    ps_add f28, f10, f16
    ps_sub f31, f11, f15
    ps_sub f30, f10, f14
    ps_sub f25, f11, f17
    ps_sub f24, f10, f16
    beq cr7, L_8044A3B4
    beq cr2, L_8044A3A0
    lwz r31, 0(r24)
    lwz r30, 0(r24)
    lwz r29, 0(r24)
    lwz r28, 0(r24)
    b L_8044A3B4
L_8044A3A0:
    beq+ cr1, L_8044A3B4
    lwz r31, 0(r24)
    lwz r30, 4(r24)
    lwz r29, 8(r24)
    lwz r28, 12(r24)
L_8044A3B4:
    beq+ cr6, L_8044A3EC
    beq+ cr4, L_8044A3D8
    psq_l f23, 0(r25), 0, 0
    psq_l f21, 8(r25), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044A3F8
L_8044A3D8:
    beq+ cr3, L_8044A3EC
    psq_l f23, 0(r25), 0, 0
    psq_l f22, 8(r25), 0, 0
    psq_l f21, 16(r25), 0, 0
    psq_l f20, 24(r25), 0, 0
L_8044A3EC:
    beq+ cr5, L_8044A3F8
    psq_l f19, 0(r26), 0, 0
    psq_l f18, 8(r26), 1, 0
L_8044A3F8:
    psq_st f31, 0(r27), 0, 6
    psq_st f30, 0(r27), 1, 6
    beq+ cr5, L_8044A40C
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044A40C:
    beq cr7, L_8044A414
    stw r31, 0(r27)
L_8044A414:
    beq+ cr6, L_8044A41C
    psq_st f20, 0(r27), 0, 0
L_8044A41C:
    psq_st f29, 0(r27), 0, 6
    psq_st f28, 0(r27), 1, 6
    beq+ cr5, L_8044A430
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044A430:
    beq cr7, L_8044A438
    stw r30, 0(r27)
L_8044A438:
    beq+ cr6, L_8044A440
    psq_st f23, 0(r27), 0, 0
L_8044A440:
    psq_st f27, 0(r27), 0, 6
    psq_st f26, 0(r27), 1, 6
    beq+ cr5, L_8044A454
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044A454:
    beq cr7, L_8044A45C
    stw r29, 0(r27)
L_8044A45C:
    beq+ cr6, L_8044A464
    psq_st f22, 0(r27), 0, 0
L_8044A464:
    psq_st f25, 0(r27), 0, 6
    add r18, r18, r17
    psq_st f24, 0(r27), 1, 6
    add r23, r23, r19
    beq+ cr5, L_8044A484
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
    add r26, r26, r22
L_8044A484:
    beq cr7, L_8044A490
    stw r28, 0(r27)
    add r24, r24, r20
L_8044A490:
    beq+ cr6, L_8044A49C
    psq_st f21, 0(r27), 0, 0
    add r25, r25, r21
L_8044A49C:
    bdnz L_8044A32C
L_8044A4A0:
    lwz r0, 8(r1)
    mtcrf 255, r0
    lwz r14, 16(r1)
    lwz r15, 20(r1)
    lwz r16, 24(r1)
    lwz r17, 28(r1)
    lwz r18, 32(r1)
    lwz r19, 36(r1)
    lwz r20, 40(r1)
    lwz r21, 44(r1)
    lwz r22, 48(r1)
    lwz r23, 52(r1)
    lwz r24, 56(r1)
    lwz r25, 60(r1)
    lwz r26, 64(r1)
    lwz r27, 68(r1)
    lwz r28, 72(r1)
    lwz r29, 76(r1)
    lwz r30, 80(r1)
    lwz r31, 84(r1)
    lfd f14, 88(r1)
    lfd f15, 96(r1)
    lfd f16, 104(r1)
    lfd f17, 112(r1)
    lfd f18, 120(r1)
    lfd f19, 128(r1)
    lfd f20, 136(r1)
    lfd f21, 144(r1)
    lfd f22, 152(r1)
    lfd f23, 160(r1)
    lfd f24, 168(r1)
    lfd f25, 176(r1)
    lfd f26, 184(r1)
    lfd f27, 192(r1)
    lfd f28, 200(r1)
    lfd f29, 208(r1)
    lfd f30, 216(r1)
    lfd f31, 224(r1)
    addi r1, r1, 232
    blr
}

asm void fn_8044A540(u16 numParticles, u32 platFlags, void *arrays) {
    nofralloc
    stwu r1, -232(r1)
    mfcr r0
    stw r0, 8(r1)
    stw r14, 16(r1)
    stw r15, 20(r1)
    stw r16, 24(r1)
    stw r17, 28(r1)
    stw r18, 32(r1)
    stw r19, 36(r1)
    stw r20, 40(r1)
    stw r21, 44(r1)
    stw r22, 48(r1)
    stw r23, 52(r1)
    stw r24, 56(r1)
    stw r25, 60(r1)
    stw r26, 64(r1)
    stw r27, 68(r1)
    stw r28, 72(r1)
    stw r29, 76(r1)
    stw r30, 80(r1)
    stw r31, 84(r1)
    stfd f14, 88(r1)
    stfd f15, 96(r1)
    stfd f16, 104(r1)
    stfd f17, 112(r1)
    stfd f18, 120(r1)
    stfd f19, 128(r1)
    stfd f20, 136(r1)
    stfd f21, 144(r1)
    stfd f22, 152(r1)
    stfd f23, 160(r1)
    stfd f24, 168(r1)
    stfd f25, 176(r1)
    stfd f26, 184(r1)
    stfd f27, 192(r1)
    stfd f28, 200(r1)
    stfd f29, 208(r1)
    stfd f30, 216(r1)
    stfd f31, 224(r1)
    rlwinm r8, r4, 0, 9, 9
    rlwinm r9, r4, 0, 8, 8
    rlwinm r10, r4, 0, 13, 13
    rlwinm r11, r4, 0, 13, 15
    rlwinm r12, r4, 0, 15, 15
    rlwinm r14, r4, 0, 14, 14
    rlwinm r15, r4, 0, 8, 11
    rlwinm r16, r4, 0, 11, 11
    rlwinm r17, r4, 0, 10, 10
    rlwinm r18, r4, 0, 7, 7
    cmplwi cr7, r11, 0
    cmplwi cr6, r15, 0
    cmplwi cr5, r18, 0
    cmplwi cr4, r16, 0
    cmplwi cr3, r17, 0
    cmplwi cr2, r12, 0
    cmplwi cr1, r14, 0
    lwz r12, PTankHalfOffsetsPtr(r0)
    lwz r11, 76(r5)
    psq_l f1, 0(r12), 1, 0
    psq_l f5, 0(r11), 0, 0
    psq_l f4, 8(r11), 1, 0
    psq_l f12, 104(r5), 0, 0
    psq_l f3, 12(r11), 0, 0
    psq_l f2, 20(r11), 1, 0
    ps_neg f12, f12
    lwz r23, 4(r5)
    lwz r19, 8(r5)
    ps_muls0 f17, f5, f12
    ps_muls0 f16, f4, f12
    ps_muls1 f15, f3, f12
    ps_muls1 f14, f2, f12
    lwz r18, 28(r5)
    lwz r17, 32(r5)
    ps_add f11, f17, f15
    ps_add f10, f16, f14
    beq cr7, L_8044A6A8
    beq cr2, L_8044A680
    lwz r24, 36(r5)
    lwz r20, 40(r5)
    b L_8044A6A8
L_8044A680:
    beq+ cr1, L_8044A690
    lwz r24, 44(r5)
    lwz r20, 48(r5)
    b L_8044A6A8
L_8044A690:
    cmplwi r10, 0
    beq+ L_8044A6A8
    lwz r31, 128(r5)
    lwz r30, 132(r5)
    lwz r29, 136(r5)
    lwz r28, 140(r5)
L_8044A6A8:
    beq+ cr6, L_8044A708
    beq+ cr4, L_8044A6BC
    lwz r25, 60(r5)
    lwz r21, 64(r5)
    b L_8044A708
L_8044A6BC:
    beq+ cr3, L_8044A6CC
    lwz r25, 68(r5)
    lwz r21, 72(r5)
    b L_8044A708
L_8044A6CC:
    cmplwi r8, 0
    beq+ L_8044A6F0
    psq_l f23, 144(r5), 0, 0
    psq_l f21, 152(r5), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044A708
L_8044A6F0:
    cmplwi r9, 0
    beq L_8044A708
    psq_l f23, 144(r5), 0, 0
    psq_l f22, 152(r5), 0, 0
    psq_l f21, 160(r5), 0, 0
    psq_l f20, 168(r5), 0, 0
L_8044A708:
    beq+ cr5, L_8044A714
    lwz r26, 20(r5)
    lwz r22, 24(r5)
L_8044A714:
    cmpwi r3, 0
    lwz r27, PTankGXFifo(r0)
    mtctr r3
    ble L_8044A89C
L_8044A724:
    psq_l f13, 0(r18), 0, 0
    psq_l f19, 0(r23), 0, 0
    psq_l f18, 8(r23), 1, 0
    ps_muls0 f12, f13, f1
    ps_add f19, f19, f11
    ps_add f18, f18, f10
    ps_muls0 f9, f5, f12
    ps_muls0 f8, f4, f12
    ps_muls1 f7, f3, f12
    ps_muls1 f6, f2, f12
    nop
    ps_add f15, f9, f7
    ps_add f14, f8, f6
    ps_sub f17, f9, f7
    ps_sub f16, f8, f6
    ps_add f27, f19, f15
    ps_add f26, f18, f14
    ps_add f29, f19, f17
    ps_add f28, f18, f16
    ps_sub f31, f19, f15
    ps_sub f30, f18, f14
    ps_sub f25, f19, f17
    ps_sub f24, f18, f16
    beq cr7, L_8044A7B0
    beq cr2, L_8044A79C
    lwz r31, 0(r24)
    lwz r30, 0(r24)
    lwz r29, 0(r24)
    lwz r28, 0(r24)
    b L_8044A7B0
L_8044A79C:
    beq+ cr1, L_8044A7B0
    lwz r31, 0(r24)
    lwz r30, 4(r24)
    lwz r29, 8(r24)
    lwz r28, 12(r24)
L_8044A7B0:
    beq+ cr6, L_8044A7E8
    beq+ cr4, L_8044A7D4
    psq_l f23, 0(r25), 0, 0
    psq_l f21, 8(r25), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044A7F4
L_8044A7D4:
    beq+ cr3, L_8044A7E8
    psq_l f23, 0(r25), 0, 0
    psq_l f22, 8(r25), 0, 0
    psq_l f21, 16(r25), 0, 0
    psq_l f20, 24(r25), 0, 0
L_8044A7E8:
    beq+ cr5, L_8044A7F4
    psq_l f19, 0(r26), 0, 0
    psq_l f18, 8(r26), 1, 0
L_8044A7F4:
    psq_st f31, 0(r27), 0, 6
    psq_st f30, 0(r27), 1, 6
    beq+ cr5, L_8044A808
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044A808:
    beq cr7, L_8044A810
    stw r31, 0(r27)
L_8044A810:
    beq+ cr6, L_8044A818
    psq_st f20, 0(r27), 0, 0
L_8044A818:
    psq_st f29, 0(r27), 0, 6
    psq_st f28, 0(r27), 1, 6
    beq+ cr5, L_8044A82C
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044A82C:
    beq cr7, L_8044A834
    stw r30, 0(r27)
L_8044A834:
    beq+ cr6, L_8044A83C
    psq_st f23, 0(r27), 0, 0
L_8044A83C:
    psq_st f27, 0(r27), 0, 6
    psq_st f26, 0(r27), 1, 6
    beq+ cr5, L_8044A850
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044A850:
    beq cr7, L_8044A858
    stw r29, 0(r27)
L_8044A858:
    beq+ cr6, L_8044A860
    psq_st f22, 0(r27), 0, 0
L_8044A860:
    psq_st f25, 0(r27), 0, 6
    add r18, r18, r17
    psq_st f24, 0(r27), 1, 6
    add r23, r23, r19
    beq+ cr5, L_8044A880
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
    add r26, r26, r22
L_8044A880:
    beq cr7, L_8044A88C
    stw r28, 0(r27)
    add r24, r24, r20
L_8044A88C:
    beq+ cr6, L_8044A898
    psq_st f21, 0(r27), 0, 0
    add r25, r25, r21
L_8044A898:
    bdnz L_8044A724
L_8044A89C:
    lwz r0, 8(r1)
    mtcrf 255, r0
    lwz r14, 16(r1)
    lwz r15, 20(r1)
    lwz r16, 24(r1)
    lwz r17, 28(r1)
    lwz r18, 32(r1)
    lwz r19, 36(r1)
    lwz r20, 40(r1)
    lwz r21, 44(r1)
    lwz r22, 48(r1)
    lwz r23, 52(r1)
    lwz r24, 56(r1)
    lwz r25, 60(r1)
    lwz r26, 64(r1)
    lwz r27, 68(r1)
    lwz r28, 72(r1)
    lwz r29, 76(r1)
    lwz r30, 80(r1)
    lwz r31, 84(r1)
    lfd f14, 88(r1)
    lfd f15, 96(r1)
    lfd f16, 104(r1)
    lfd f17, 112(r1)
    lfd f18, 120(r1)
    lfd f19, 128(r1)
    lfd f20, 136(r1)
    lfd f21, 144(r1)
    lfd f22, 152(r1)
    lfd f23, 160(r1)
    lfd f24, 168(r1)
    lfd f25, 176(r1)
    lfd f26, 184(r1)
    lfd f27, 192(r1)
    lfd f28, 200(r1)
    lfd f29, 208(r1)
    lfd f30, 216(r1)
    lfd f31, 224(r1)
    addi r1, r1, 232
    blr
}

asm void fn_8044A93C(u16 numParticles, u32 platFlags, void *arrays) {
    nofralloc
    stwu r1, -232(r1)
    mfcr r0
    stw r0, 8(r1)
    stw r14, 16(r1)
    stw r15, 20(r1)
    stw r16, 24(r1)
    stw r17, 28(r1)
    stw r18, 32(r1)
    stw r19, 36(r1)
    stw r20, 40(r1)
    stw r21, 44(r1)
    stw r22, 48(r1)
    stw r23, 52(r1)
    stw r24, 56(r1)
    stw r25, 60(r1)
    stw r26, 64(r1)
    stw r27, 68(r1)
    stw r28, 72(r1)
    stw r29, 76(r1)
    stw r30, 80(r1)
    stw r31, 84(r1)
    stfd f14, 88(r1)
    stfd f15, 96(r1)
    stfd f16, 104(r1)
    stfd f17, 112(r1)
    stfd f18, 120(r1)
    stfd f19, 128(r1)
    stfd f20, 136(r1)
    stfd f21, 144(r1)
    stfd f22, 152(r1)
    stfd f23, 160(r1)
    stfd f24, 168(r1)
    stfd f25, 176(r1)
    stfd f26, 184(r1)
    stfd f27, 192(r1)
    stfd f28, 200(r1)
    stfd f29, 208(r1)
    stfd f30, 216(r1)
    stfd f31, 224(r1)
    rlwinm r8, r4, 0, 9, 9
    rlwinm r9, r4, 0, 8, 8
    rlwinm r10, r4, 0, 13, 13
    rlwinm r11, r4, 0, 13, 15
    rlwinm r12, r4, 0, 15, 15
    rlwinm r14, r4, 0, 14, 14
    rlwinm r15, r4, 0, 8, 11
    rlwinm r16, r4, 0, 11, 11
    rlwinm r17, r4, 0, 10, 10
    rlwinm r18, r4, 0, 7, 7
    cmplwi cr7, r11, 0
    cmplwi cr6, r15, 0
    cmplwi cr5, r18, 0
    cmplwi cr4, r16, 0
    cmplwi cr3, r17, 0
    cmplwi cr2, r12, 0
    cmplwi cr1, r14, 0
    lwz r12, PTankHalfOffsetsPtr(r0)
    lwz r11, 76(r5)
    lwz r23, 4(r5)
    lwz r19, 8(r5)
    lwz r16, 52(r5)
    lwz r15, 56(r5)
    psq_l f13, 112(r5), 0, 0
    psq_l f1, 0(r12), 1, 0
    psq_l f17, 0(r11), 0, 0
    psq_l f16, 8(r11), 1, 0
    ps_muls0 f12, f13, f1
    psq_l f15, 12(r11), 0, 0
    psq_l f14, 20(r11), 1, 0
    ps_muls0 f9, f17, f12
    ps_muls0 f8, f16, f12
    ps_muls0 f7, f15, f12
    ps_muls0 f6, f14, f12
    ps_muls1 f5, f17, f12
    ps_muls1 f4, f16, f12
    ps_muls1 f3, f15, f12
    ps_muls1 f2, f14, f12
    lwz r14, PTankSineCoefficientsPtr(r0)
    ps_neg f7, f7
    ps_neg f6, f6
    psq_l f10, 0(r14), 0, 0
    psq_l f11, 8(r14), 0, 0
    psq_l f12, 16(r14), 0, 0
    psq_l f13, 24(r14), 0, 0
    beq cr7, L_8044AAC8
    beq cr2, L_8044AAA0
    lwz r24, 36(r5)
    lwz r20, 40(r5)
    b L_8044AAC8
L_8044AAA0:
    beq+ cr1, L_8044AAB0
    lwz r24, 44(r5)
    lwz r20, 48(r5)
    b L_8044AAC8
L_8044AAB0:
    cmplwi r10, 0
    beq+ L_8044AAC8
    lwz r31, 128(r5)
    lwz r30, 132(r5)
    lwz r29, 136(r5)
    lwz r28, 140(r5)
L_8044AAC8:
    beq+ cr6, L_8044AB28
    beq+ cr4, L_8044AADC
    lwz r25, 60(r5)
    lwz r21, 64(r5)
    b L_8044AB28
L_8044AADC:
    beq+ cr3, L_8044AAEC
    lwz r25, 68(r5)
    lwz r21, 72(r5)
    b L_8044AB28
L_8044AAEC:
    cmplwi r8, 0
    beq+ L_8044AB10
    psq_l f23, 144(r5), 0, 0
    psq_l f21, 152(r5), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044AB28
L_8044AB10:
    cmplwi r9, 0
    beq L_8044AB28
    psq_l f23, 144(r5), 0, 0
    psq_l f22, 152(r5), 0, 0
    psq_l f21, 160(r5), 0, 0
    psq_l f20, 168(r5), 0, 0
L_8044AB28:
    beq+ cr5, L_8044AB34
    lwz r26, 20(r5)
    lwz r22, 24(r5)
L_8044AB34:
    cmpwi r3, 0
    lwz r27, PTankGXFifo(r0)
    mtctr r3
    ble L_8044AD08
L_8044AB44:
    psq_l f17, 0(r16), 1, 0
    ps_neg f14, f10
    nop
    ps_madds0 f17, f12, f17, f11
    nop
    nop
    ps_sel f16, f17, f14, f10
    nop
    nop
    ps_add f17, f17, f16
    nop
    nop
    ps_nabs f16, f17
    ps_muls0 f17, f17, f13
    nop
    ps_madds1 f16, f12, f10, f16
    psq_l f19, 0(r23), 0, 0
    psq_l f18, 8(r23), 1, 0
    ps_mul f17, f16, f17
    nop
    nop
    ps_muls0 f31, f7, f17
    ps_muls0 f30, f6, f17
    ps_muls0 f29, f5, f17
    ps_muls0 f28, f4, f17
    ps_madds1 f31, f9, f17, f31
    ps_madds1 f30, f8, f17, f30
    ps_madds1 f29, f3, f17, f29
    ps_madds1 f28, f2, f17, f28
    nop
    ps_add f15, f31, f29
    ps_add f14, f30, f28
    ps_sub f17, f31, f29
    ps_sub f16, f30, f28
    ps_sub f31, f19, f15
    ps_sub f30, f18, f14
    ps_add f29, f19, f17
    ps_add f28, f18, f16
    ps_add f27, f19, f15
    ps_add f26, f18, f14
    ps_sub f25, f19, f17
    ps_sub f24, f18, f16
    beq cr7, L_8044AC1C
    beq cr2, L_8044AC08
    lwz r31, 0(r24)
    lwz r30, 0(r24)
    lwz r29, 0(r24)
    lwz r28, 0(r24)
    b L_8044AC1C
L_8044AC08:
    beq+ cr1, L_8044AC1C
    lwz r31, 0(r24)
    lwz r30, 4(r24)
    lwz r29, 8(r24)
    lwz r28, 12(r24)
L_8044AC1C:
    beq+ cr6, L_8044AC54
    beq+ cr4, L_8044AC40
    psq_l f23, 0(r25), 0, 0
    psq_l f21, 8(r25), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044AC60
L_8044AC40:
    beq+ cr3, L_8044AC54
    psq_l f23, 0(r25), 0, 0
    psq_l f22, 8(r25), 0, 0
    psq_l f21, 16(r25), 0, 0
    psq_l f20, 24(r25), 0, 0
L_8044AC54:
    beq+ cr5, L_8044AC60
    psq_l f19, 0(r26), 0, 0
    psq_l f18, 8(r26), 1, 0
L_8044AC60:
    psq_st f31, 0(r27), 0, 6
    psq_st f30, 0(r27), 1, 6
    beq+ cr5, L_8044AC74
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044AC74:
    beq cr7, L_8044AC7C
    stw r31, 0(r27)
L_8044AC7C:
    beq+ cr6, L_8044AC84
    psq_st f20, 0(r27), 0, 0
L_8044AC84:
    psq_st f29, 0(r27), 0, 6
    psq_st f28, 0(r27), 1, 6
    beq+ cr5, L_8044AC98
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044AC98:
    beq cr7, L_8044ACA0
    stw r30, 0(r27)
L_8044ACA0:
    beq+ cr6, L_8044ACA8
    psq_st f23, 0(r27), 0, 0
L_8044ACA8:
    psq_st f27, 0(r27), 0, 6
    psq_st f26, 0(r27), 1, 6
    beq+ cr5, L_8044ACBC
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044ACBC:
    beq cr7, L_8044ACC4
    stw r29, 0(r27)
L_8044ACC4:
    beq+ cr6, L_8044ACCC
    psq_st f22, 0(r27), 0, 0
L_8044ACCC:
    psq_st f25, 0(r27), 0, 6
    add r16, r16, r15
    psq_st f24, 0(r27), 1, 6
    add r23, r23, r19
    beq+ cr5, L_8044ACEC
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
    add r26, r26, r22
L_8044ACEC:
    beq cr7, L_8044ACF8
    stw r28, 0(r27)
    add r24, r24, r20
L_8044ACF8:
    beq+ cr6, L_8044AD04
    psq_st f21, 0(r27), 0, 0
    add r25, r25, r21
L_8044AD04:
    bdnz L_8044AB44
L_8044AD08:
    lwz r0, 8(r1)
    mtcrf 255, r0
    lwz r14, 16(r1)
    lwz r15, 20(r1)
    lwz r16, 24(r1)
    lwz r17, 28(r1)
    lwz r18, 32(r1)
    lwz r19, 36(r1)
    lwz r20, 40(r1)
    lwz r21, 44(r1)
    lwz r22, 48(r1)
    lwz r23, 52(r1)
    lwz r24, 56(r1)
    lwz r25, 60(r1)
    lwz r26, 64(r1)
    lwz r27, 68(r1)
    lwz r28, 72(r1)
    lwz r29, 76(r1)
    lwz r30, 80(r1)
    lwz r31, 84(r1)
    lfd f14, 88(r1)
    lfd f15, 96(r1)
    lfd f16, 104(r1)
    lfd f17, 112(r1)
    lfd f18, 120(r1)
    lfd f19, 128(r1)
    lfd f20, 136(r1)
    lfd f21, 144(r1)
    lfd f22, 152(r1)
    lfd f23, 160(r1)
    lfd f24, 168(r1)
    lfd f25, 176(r1)
    lfd f26, 184(r1)
    lfd f27, 192(r1)
    lfd f28, 200(r1)
    lfd f29, 208(r1)
    lfd f30, 216(r1)
    lfd f31, 224(r1)
    addi r1, r1, 232
    blr
}

asm void fn_8044ADA8(u16 numParticles, u32 platFlags, void *arrays) {
    nofralloc
    stwu r1, -232(r1)
    mfcr r0
    stw r0, 8(r1)
    stw r14, 16(r1)
    stw r15, 20(r1)
    stw r16, 24(r1)
    stw r17, 28(r1)
    stw r18, 32(r1)
    stw r19, 36(r1)
    stw r20, 40(r1)
    stw r21, 44(r1)
    stw r22, 48(r1)
    stw r23, 52(r1)
    stw r24, 56(r1)
    stw r25, 60(r1)
    stw r26, 64(r1)
    stw r27, 68(r1)
    stw r28, 72(r1)
    stw r29, 76(r1)
    stw r30, 80(r1)
    stw r31, 84(r1)
    stfd f14, 88(r1)
    stfd f15, 96(r1)
    stfd f16, 104(r1)
    stfd f17, 112(r1)
    stfd f18, 120(r1)
    stfd f19, 128(r1)
    stfd f20, 136(r1)
    stfd f21, 144(r1)
    stfd f22, 152(r1)
    stfd f23, 160(r1)
    stfd f24, 168(r1)
    stfd f25, 176(r1)
    stfd f26, 184(r1)
    stfd f27, 192(r1)
    stfd f28, 200(r1)
    stfd f29, 208(r1)
    stfd f30, 216(r1)
    stfd f31, 224(r1)
    rlwinm r8, r4, 0, 9, 9
    rlwinm r9, r4, 0, 8, 8
    rlwinm r10, r4, 0, 13, 13
    rlwinm r11, r4, 0, 13, 15
    rlwinm r12, r4, 0, 15, 15
    rlwinm r14, r4, 0, 14, 14
    rlwinm r15, r4, 0, 8, 11
    rlwinm r16, r4, 0, 11, 11
    rlwinm r17, r4, 0, 10, 10
    rlwinm r18, r4, 0, 7, 7
    cmplwi cr7, r11, 0
    cmplwi cr6, r15, 0
    cmplwi cr5, r18, 0
    cmplwi cr4, r16, 0
    cmplwi cr3, r17, 0
    cmplwi cr2, r12, 0
    cmplwi cr1, r14, 0
    lwz r12, PTankHalfOffsetsPtr(r0)
    lwz r11, 76(r5)
    lwz r14, PTankSineCoefficientsPtr(r0)
    psq_l f0, 0(r12), 1, 0
    psq_l f1, 112(r5), 0, 0
    lwz r23, 4(r5)
    lwz r19, 8(r5)
    lwz r18, 28(r5)
    lwz r17, 32(r5)
    lwz r16, 52(r5)
    lwz r15, 56(r5)
    ps_muls0 f1, f1, f0
    psq_l f0, 104(r5), 0, 0
    psq_l f10, 0(r14), 0, 0
    psq_l f11, 8(r14), 0, 0
    psq_l f12, 16(r14), 0, 0
    psq_l f13, 24(r14), 0, 0
    ps_neg f0, f0
    beq cr7, L_8044AF0C
    beq cr2, L_8044AEE4
    lwz r24, 36(r5)
    lwz r20, 40(r5)
    b L_8044AF0C
L_8044AEE4:
    beq+ cr1, L_8044AEF4
    lwz r24, 44(r5)
    lwz r20, 48(r5)
    b L_8044AF0C
L_8044AEF4:
    cmplwi r10, 0
    beq+ L_8044AF0C
    lwz r31, 128(r5)
    lwz r30, 132(r5)
    lwz r29, 136(r5)
    lwz r28, 140(r5)
L_8044AF0C:
    beq+ cr6, L_8044AF6C
    beq+ cr4, L_8044AF20
    lwz r25, 60(r5)
    lwz r21, 64(r5)
    b L_8044AF6C
L_8044AF20:
    beq+ cr3, L_8044AF30
    lwz r25, 68(r5)
    lwz r21, 72(r5)
    b L_8044AF6C
L_8044AF30:
    cmplwi r8, 0
    beq+ L_8044AF54
    psq_l f23, 144(r5), 0, 0
    psq_l f21, 152(r5), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044AF6C
L_8044AF54:
    cmplwi r9, 0
    beq L_8044AF6C
    psq_l f23, 144(r5), 0, 0
    psq_l f22, 152(r5), 0, 0
    psq_l f21, 160(r5), 0, 0
    psq_l f20, 168(r5), 0, 0
L_8044AF6C:
    beq+ cr5, L_8044AF78
    lwz r26, 20(r5)
    lwz r22, 24(r5)
L_8044AF78:
    cmpwi r3, 0
    lwz r27, PTankGXFifo(r0)
    mtctr r3
    ble L_8044B170
L_8044AF88:
    psq_l f17, 0(r16), 1, 0
    ps_neg f14, f10
    nop
    ps_madds0 f17, f12, f17, f11
    psq_l f9, 0(r11), 0, 0
    psq_l f8, 8(r11), 1, 0
    ps_sel f16, f17, f14, f10
    psq_l f7, 12(r11), 0, 0
    psq_l f6, 20(r11), 1, 0
    ps_add f17, f17, f16
    nop
    nop
    ps_nabs f16, f17
    ps_muls0 f17, f17, f13
    nop
    ps_madds1 f16, f12, f10, f16
    psq_l f19, 0(r23), 0, 0
    psq_l f18, 8(r23), 1, 0
    ps_mul f17, f16, f17
    ps_neg f5, f7
    ps_neg f4, f6
    ps_muls1 f31, f9, f17
    ps_muls1 f30, f8, f17
    ps_muls0 f29, f9, f17
    ps_muls0 f28, f8, f17
    ps_madds0 f31, f5, f17, f31
    ps_madds0 f30, f4, f17, f30
    ps_madds1 f29, f7, f17, f29
    ps_madds1 f28, f6, f17, f28
    ps_muls0 f3, f31, f0
    ps_muls0 f2, f30, f0
    ps_madds1 f3, f29, f0, f3
    ps_madds1 f2, f28, f0, f2
    ps_muls0 f31, f31, f1
    ps_muls0 f30, f30, f1
    ps_muls1 f29, f29, f1
    ps_muls1 f28, f28, f1
    ps_add f19, f19, f3
    ps_add f18, f18, f2
    ps_add f15, f31, f29
    ps_add f14, f30, f28
    ps_sub f17, f31, f29
    ps_sub f16, f30, f28
    ps_sub f31, f19, f15
    ps_sub f30, f18, f14
    ps_add f29, f19, f17
    ps_add f28, f18, f16
    ps_add f27, f19, f15
    ps_add f26, f18, f14
    ps_sub f25, f19, f17
    ps_sub f24, f18, f16
    beq cr7, L_8044B084
    beq cr2, L_8044B070
    lwz r31, 0(r24)
    lwz r30, 0(r24)
    lwz r29, 0(r24)
    lwz r28, 0(r24)
    b L_8044B084
L_8044B070:
    beq+ cr1, L_8044B084
    lwz r31, 0(r24)
    lwz r30, 4(r24)
    lwz r29, 8(r24)
    lwz r28, 12(r24)
L_8044B084:
    beq+ cr6, L_8044B0BC
    beq+ cr4, L_8044B0A8
    psq_l f23, 0(r25), 0, 0
    psq_l f21, 8(r25), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044B0C8
L_8044B0A8:
    beq+ cr3, L_8044B0BC
    psq_l f23, 0(r25), 0, 0
    psq_l f22, 8(r25), 0, 0
    psq_l f21, 16(r25), 0, 0
    psq_l f20, 24(r25), 0, 0
L_8044B0BC:
    beq+ cr5, L_8044B0C8
    psq_l f19, 0(r26), 0, 0
    psq_l f18, 8(r26), 1, 0
L_8044B0C8:
    psq_st f31, 0(r27), 0, 6
    psq_st f30, 0(r27), 1, 6
    beq+ cr5, L_8044B0DC
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044B0DC:
    beq cr7, L_8044B0E4
    stw r31, 0(r27)
L_8044B0E4:
    beq+ cr6, L_8044B0EC
    psq_st f20, 0(r27), 0, 0
L_8044B0EC:
    psq_st f29, 0(r27), 0, 6
    psq_st f28, 0(r27), 1, 6
    beq+ cr5, L_8044B100
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044B100:
    beq cr7, L_8044B108
    stw r30, 0(r27)
L_8044B108:
    beq+ cr6, L_8044B110
    psq_st f23, 0(r27), 0, 0
L_8044B110:
    psq_st f27, 0(r27), 0, 6
    psq_st f26, 0(r27), 1, 6
    beq+ cr5, L_8044B124
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044B124:
    beq cr7, L_8044B12C
    stw r29, 0(r27)
L_8044B12C:
    beq+ cr6, L_8044B134
    psq_st f22, 0(r27), 0, 0
L_8044B134:
    psq_st f25, 0(r27), 0, 6
    add r16, r16, r15
    psq_st f24, 0(r27), 1, 6
    add r23, r23, r19
    beq+ cr5, L_8044B154
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
    add r26, r26, r22
L_8044B154:
    beq cr7, L_8044B160
    stw r28, 0(r27)
    add r24, r24, r20
L_8044B160:
    beq+ cr6, L_8044B16C
    psq_st f21, 0(r27), 0, 0
    add r25, r25, r21
L_8044B16C:
    bdnz L_8044AF88
L_8044B170:
    lwz r0, 8(r1)
    mtcrf 255, r0
    lwz r14, 16(r1)
    lwz r15, 20(r1)
    lwz r16, 24(r1)
    lwz r17, 28(r1)
    lwz r18, 32(r1)
    lwz r19, 36(r1)
    lwz r20, 40(r1)
    lwz r21, 44(r1)
    lwz r22, 48(r1)
    lwz r23, 52(r1)
    lwz r24, 56(r1)
    lwz r25, 60(r1)
    lwz r26, 64(r1)
    lwz r27, 68(r1)
    lwz r28, 72(r1)
    lwz r29, 76(r1)
    lwz r30, 80(r1)
    lwz r31, 84(r1)
    lfd f14, 88(r1)
    lfd f15, 96(r1)
    lfd f16, 104(r1)
    lfd f17, 112(r1)
    lfd f18, 120(r1)
    lfd f19, 128(r1)
    lfd f20, 136(r1)
    lfd f21, 144(r1)
    lfd f22, 152(r1)
    lfd f23, 160(r1)
    lfd f24, 168(r1)
    lfd f25, 176(r1)
    lfd f26, 184(r1)
    lfd f27, 192(r1)
    lfd f28, 200(r1)
    lfd f29, 208(r1)
    lfd f30, 216(r1)
    lfd f31, 224(r1)
    addi r1, r1, 232
    blr
}

asm void fn_8044B210(u16 numParticles, u32 platFlags, void *arrays) {
    nofralloc
    stwu r1, -232(r1)
    mfcr r0
    stw r0, 8(r1)
    stw r14, 16(r1)
    stw r15, 20(r1)
    stw r16, 24(r1)
    stw r17, 28(r1)
    stw r18, 32(r1)
    stw r19, 36(r1)
    stw r20, 40(r1)
    stw r21, 44(r1)
    stw r22, 48(r1)
    stw r23, 52(r1)
    stw r24, 56(r1)
    stw r25, 60(r1)
    stw r26, 64(r1)
    stw r27, 68(r1)
    stw r28, 72(r1)
    stw r29, 76(r1)
    stw r30, 80(r1)
    stw r31, 84(r1)
    stfd f14, 88(r1)
    stfd f15, 96(r1)
    stfd f16, 104(r1)
    stfd f17, 112(r1)
    stfd f18, 120(r1)
    stfd f19, 128(r1)
    stfd f20, 136(r1)
    stfd f21, 144(r1)
    stfd f22, 152(r1)
    stfd f23, 160(r1)
    stfd f24, 168(r1)
    stfd f25, 176(r1)
    stfd f26, 184(r1)
    stfd f27, 192(r1)
    stfd f28, 200(r1)
    stfd f29, 208(r1)
    stfd f30, 216(r1)
    stfd f31, 224(r1)
    rlwinm r8, r4, 0, 9, 9
    rlwinm r9, r4, 0, 8, 8
    rlwinm r10, r4, 0, 13, 13
    rlwinm r11, r4, 0, 13, 15
    rlwinm r12, r4, 0, 15, 15
    rlwinm r14, r4, 0, 14, 14
    rlwinm r15, r4, 0, 8, 11
    rlwinm r16, r4, 0, 11, 11
    rlwinm r17, r4, 0, 10, 10
    rlwinm r18, r4, 0, 7, 7
    cmplwi cr7, r11, 0
    cmplwi cr6, r15, 0
    cmplwi cr5, r18, 0
    cmplwi cr4, r16, 0
    cmplwi cr3, r17, 0
    cmplwi cr2, r12, 0
    cmplwi cr1, r14, 0
    lwz r12, PTankHalfOffsetsPtr(r0)
    lwz r11, 76(r5)
    lwz r14, PTankSineCoefficientsPtr(r0)
    lwz r23, 4(r5)
    lwz r19, 8(r5)
    lwz r18, 28(r5)
    lwz r17, 32(r5)
    lwz r16, 52(r5)
    lwz r15, 56(r5)
    psq_l f10, 0(r14), 0, 0
    psq_l f11, 8(r14), 0, 0
    psq_l f12, 16(r14), 0, 0
    psq_l f13, 24(r14), 0, 0
    beq cr7, L_8044B360
    beq cr2, L_8044B338
    lwz r24, 36(r5)
    lwz r20, 40(r5)
    b L_8044B360
L_8044B338:
    beq+ cr1, L_8044B348
    lwz r24, 44(r5)
    lwz r20, 48(r5)
    b L_8044B360
L_8044B348:
    cmplwi r10, 0
    beq+ L_8044B360
    lwz r31, 128(r5)
    lwz r30, 132(r5)
    lwz r29, 136(r5)
    lwz r28, 140(r5)
L_8044B360:
    beq+ cr6, L_8044B3C0
    beq+ cr4, L_8044B374
    lwz r25, 60(r5)
    lwz r21, 64(r5)
    b L_8044B3C0
L_8044B374:
    beq+ cr3, L_8044B384
    lwz r25, 68(r5)
    lwz r21, 72(r5)
    b L_8044B3C0
L_8044B384:
    cmplwi r8, 0
    beq+ L_8044B3A8
    psq_l f23, 144(r5), 0, 0
    psq_l f21, 152(r5), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044B3C0
L_8044B3A8:
    cmplwi r9, 0
    beq L_8044B3C0
    psq_l f23, 144(r5), 0, 0
    psq_l f22, 152(r5), 0, 0
    psq_l f21, 160(r5), 0, 0
    psq_l f20, 168(r5), 0, 0
L_8044B3C0:
    beq+ cr5, L_8044B3CC
    lwz r26, 20(r5)
    lwz r22, 24(r5)
L_8044B3CC:
    cmpwi r3, 0
    lwz r27, PTankGXFifo(r0)
    mtctr r3
    ble L_8044B5B4
L_8044B3DC:
    psq_l f17, 0(r16), 1, 0
    ps_neg f14, f10
    psq_l f1, 0(r12), 1, 0
    ps_madds0 f17, f12, f17, f11
    psq_l f9, 0(r11), 0, 0
    psq_l f8, 8(r11), 1, 0
    ps_sel f16, f17, f14, f10
    psq_l f14, 0(r18), 0, 0
    psq_l f7, 12(r11), 0, 0
    ps_add f17, f17, f16
    ps_muls0 f14, f14, f1
    psq_l f6, 20(r11), 1, 0
    ps_nabs f16, f17
    ps_muls0 f17, f17, f13
    nop
    ps_madds1 f16, f12, f10, f16
    psq_l f19, 0(r23), 0, 0
    psq_l f18, 8(r23), 1, 0
    ps_mul f17, f16, f17
    ps_neg f5, f7
    ps_neg f4, f6
    ps_muls1 f31, f9, f17
    ps_muls1 f30, f8, f17
    ps_muls0 f29, f9, f17
    ps_muls0 f28, f8, f17
    ps_madds0 f31, f5, f17, f31
    ps_madds0 f30, f4, f17, f30
    ps_madds1 f29, f7, f17, f29
    ps_madds1 f28, f6, f17, f28
    ps_muls0 f31, f31, f14
    ps_muls0 f30, f30, f14
    ps_muls1 f29, f29, f14
    ps_muls1 f28, f28, f14
    nop
    ps_add f15, f31, f29
    ps_add f14, f30, f28
    ps_sub f17, f31, f29
    ps_sub f16, f30, f28
    ps_sub f31, f19, f15
    ps_sub f30, f18, f14
    ps_add f29, f19, f17
    ps_add f28, f18, f16
    ps_add f27, f19, f15
    ps_add f26, f18, f14
    ps_sub f25, f19, f17
    ps_sub f24, f18, f16
    beq cr7, L_8044B4C4
    beq cr2, L_8044B4B0
    lwz r31, 0(r24)
    lwz r30, 0(r24)
    lwz r29, 0(r24)
    lwz r28, 0(r24)
    b L_8044B4C4
L_8044B4B0:
    beq+ cr1, L_8044B4C4
    lwz r31, 0(r24)
    lwz r30, 4(r24)
    lwz r29, 8(r24)
    lwz r28, 12(r24)
L_8044B4C4:
    beq+ cr6, L_8044B4FC
    beq+ cr4, L_8044B4E8
    psq_l f23, 0(r25), 0, 0
    psq_l f21, 8(r25), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044B508
L_8044B4E8:
    beq+ cr3, L_8044B4FC
    psq_l f23, 0(r25), 0, 0
    psq_l f22, 8(r25), 0, 0
    psq_l f21, 16(r25), 0, 0
    psq_l f20, 24(r25), 0, 0
L_8044B4FC:
    beq+ cr5, L_8044B508
    psq_l f19, 0(r26), 0, 0
    psq_l f18, 8(r26), 1, 0
L_8044B508:
    psq_st f31, 0(r27), 0, 6
    psq_st f30, 0(r27), 1, 6
    beq+ cr5, L_8044B51C
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044B51C:
    beq cr7, L_8044B524
    stw r31, 0(r27)
L_8044B524:
    beq+ cr6, L_8044B52C
    psq_st f20, 0(r27), 0, 0
L_8044B52C:
    psq_st f29, 0(r27), 0, 6
    psq_st f28, 0(r27), 1, 6
    beq+ cr5, L_8044B540
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044B540:
    beq cr7, L_8044B548
    stw r30, 0(r27)
L_8044B548:
    beq+ cr6, L_8044B550
    psq_st f23, 0(r27), 0, 0
L_8044B550:
    psq_st f27, 0(r27), 0, 6
    psq_st f26, 0(r27), 1, 6
    beq+ cr5, L_8044B564
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044B564:
    beq cr7, L_8044B56C
    stw r29, 0(r27)
L_8044B56C:
    beq+ cr6, L_8044B574
    psq_st f22, 0(r27), 0, 0
L_8044B574:
    add r18, r18, r17
    psq_st f25, 0(r27), 0, 6
    add r16, r16, r15
    psq_st f24, 0(r27), 1, 6
    add r23, r23, r19
    beq+ cr5, L_8044B598
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
    add r26, r26, r22
L_8044B598:
    beq cr7, L_8044B5A4
    stw r28, 0(r27)
    add r24, r24, r20
L_8044B5A4:
    beq+ cr6, L_8044B5B0
    psq_st f21, 0(r27), 0, 0
    add r25, r25, r21
L_8044B5B0:
    bdnz L_8044B3DC
L_8044B5B4:
    lwz r0, 8(r1)
    mtcrf 255, r0
    lwz r14, 16(r1)
    lwz r15, 20(r1)
    lwz r16, 24(r1)
    lwz r17, 28(r1)
    lwz r18, 32(r1)
    lwz r19, 36(r1)
    lwz r20, 40(r1)
    lwz r21, 44(r1)
    lwz r22, 48(r1)
    lwz r23, 52(r1)
    lwz r24, 56(r1)
    lwz r25, 60(r1)
    lwz r26, 64(r1)
    lwz r27, 68(r1)
    lwz r28, 72(r1)
    lwz r29, 76(r1)
    lwz r30, 80(r1)
    lwz r31, 84(r1)
    lfd f14, 88(r1)
    lfd f15, 96(r1)
    lfd f16, 104(r1)
    lfd f17, 112(r1)
    lfd f18, 120(r1)
    lfd f19, 128(r1)
    lfd f20, 136(r1)
    lfd f21, 144(r1)
    lfd f22, 152(r1)
    lfd f23, 160(r1)
    lfd f24, 168(r1)
    lfd f25, 176(r1)
    lfd f26, 184(r1)
    lfd f27, 192(r1)
    lfd f28, 200(r1)
    lfd f29, 208(r1)
    lfd f30, 216(r1)
    lfd f31, 224(r1)
    addi r1, r1, 232
    blr
}

asm void fn_8044B654(u16 numParticles, u32 platFlags, void *arrays) {
    nofralloc
    stwu r1, -232(r1)
    mfcr r0
    stw r0, 8(r1)
    stw r14, 16(r1)
    stw r15, 20(r1)
    stw r16, 24(r1)
    stw r17, 28(r1)
    stw r18, 32(r1)
    stw r19, 36(r1)
    stw r20, 40(r1)
    stw r21, 44(r1)
    stw r22, 48(r1)
    stw r23, 52(r1)
    stw r24, 56(r1)
    stw r25, 60(r1)
    stw r26, 64(r1)
    stw r27, 68(r1)
    stw r28, 72(r1)
    stw r29, 76(r1)
    stw r30, 80(r1)
    stw r31, 84(r1)
    stfd f14, 88(r1)
    stfd f15, 96(r1)
    stfd f16, 104(r1)
    stfd f17, 112(r1)
    stfd f18, 120(r1)
    stfd f19, 128(r1)
    stfd f20, 136(r1)
    stfd f21, 144(r1)
    stfd f22, 152(r1)
    stfd f23, 160(r1)
    stfd f24, 168(r1)
    stfd f25, 176(r1)
    stfd f26, 184(r1)
    stfd f27, 192(r1)
    stfd f28, 200(r1)
    stfd f29, 208(r1)
    stfd f30, 216(r1)
    stfd f31, 224(r1)
    rlwinm r8, r4, 0, 9, 9
    rlwinm r9, r4, 0, 8, 8
    rlwinm r10, r4, 0, 13, 13
    rlwinm r11, r4, 0, 13, 15
    rlwinm r12, r4, 0, 15, 15
    rlwinm r14, r4, 0, 14, 14
    rlwinm r15, r4, 0, 8, 11
    rlwinm r16, r4, 0, 11, 11
    rlwinm r17, r4, 0, 10, 10
    rlwinm r18, r4, 0, 7, 7
    cmplwi cr7, r11, 0
    cmplwi cr6, r15, 0
    cmplwi cr5, r18, 0
    cmplwi cr4, r16, 0
    cmplwi cr3, r17, 0
    cmplwi cr2, r12, 0
    cmplwi cr1, r14, 0
    lwz r12, PTankHalfOffsetsPtr(r0)
    lwz r11, 76(r5)
    lwz r14, PTankSineCoefficientsPtr(r0)
    lwz r23, 4(r5)
    lwz r19, 8(r5)
    lwz r18, 28(r5)
    lwz r17, 32(r5)
    lwz r16, 52(r5)
    lwz r15, 56(r5)
    psq_l f0, 104(r5), 0, 0
    psq_l f10, 0(r14), 0, 0
    psq_l f11, 8(r14), 0, 0
    psq_l f12, 16(r14), 0, 0
    psq_l f13, 24(r14), 0, 0
    ps_neg f0, f0
    beq cr7, L_8044B7AC
    beq cr2, L_8044B784
    lwz r24, 36(r5)
    lwz r20, 40(r5)
    b L_8044B7AC
L_8044B784:
    beq+ cr1, L_8044B794
    lwz r24, 44(r5)
    lwz r20, 48(r5)
    b L_8044B7AC
L_8044B794:
    cmplwi r10, 0
    beq+ L_8044B7AC
    lwz r31, 128(r5)
    lwz r30, 132(r5)
    lwz r29, 136(r5)
    lwz r28, 140(r5)
L_8044B7AC:
    beq+ cr6, L_8044B80C
    beq+ cr4, L_8044B7C0
    lwz r25, 60(r5)
    lwz r21, 64(r5)
    b L_8044B80C
L_8044B7C0:
    beq+ cr3, L_8044B7D0
    lwz r25, 68(r5)
    lwz r21, 72(r5)
    b L_8044B80C
L_8044B7D0:
    cmplwi r8, 0
    beq+ L_8044B7F4
    psq_l f23, 144(r5), 0, 0
    psq_l f21, 152(r5), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044B80C
L_8044B7F4:
    cmplwi r9, 0
    beq L_8044B80C
    psq_l f23, 144(r5), 0, 0
    psq_l f22, 152(r5), 0, 0
    psq_l f21, 160(r5), 0, 0
    psq_l f20, 168(r5), 0, 0
L_8044B80C:
    beq+ cr5, L_8044B818
    lwz r26, 20(r5)
    lwz r22, 24(r5)
L_8044B818:
    cmpwi r3, 0
    lwz r27, PTankGXFifo(r0)
    mtctr r3
    ble L_8044BA14
L_8044B828:
    psq_l f17, 0(r16), 1, 0
    ps_neg f14, f10
    psq_l f1, 0(r12), 1, 0
    ps_madds0 f17, f12, f17, f11
    psq_l f9, 0(r11), 0, 0
    psq_l f8, 8(r11), 1, 0
    ps_sel f16, f17, f14, f10
    psq_l f14, 0(r18), 0, 0
    psq_l f7, 12(r11), 0, 0
    ps_add f17, f17, f16
    ps_muls0 f14, f14, f1
    psq_l f6, 20(r11), 1, 0
    ps_nabs f16, f17
    ps_muls0 f17, f17, f13
    nop
    ps_madds1 f16, f12, f10, f16
    psq_l f19, 0(r23), 0, 0
    psq_l f18, 8(r23), 1, 0
    ps_mul f17, f16, f17
    ps_neg f5, f7
    ps_neg f4, f6
    ps_muls1 f31, f9, f17
    ps_muls1 f30, f8, f17
    ps_muls0 f29, f9, f17
    ps_muls0 f28, f8, f17
    ps_madds0 f31, f5, f17, f31
    ps_madds0 f30, f4, f17, f30
    ps_madds1 f29, f7, f17, f29
    ps_madds1 f28, f6, f17, f28
    ps_muls0 f3, f31, f0
    ps_muls0 f2, f30, f0
    ps_madds1 f3, f29, f0, f3
    ps_madds1 f2, f28, f0, f2
    ps_muls0 f31, f31, f14
    ps_muls0 f30, f30, f14
    ps_muls1 f29, f29, f14
    ps_muls1 f28, f28, f14
    ps_add f19, f19, f3
    ps_add f18, f18, f2
    ps_add f15, f31, f29
    ps_add f14, f30, f28
    ps_sub f17, f31, f29
    ps_sub f16, f30, f28
    ps_sub f31, f19, f15
    ps_sub f30, f18, f14
    ps_add f29, f19, f17
    ps_add f28, f18, f16
    ps_add f27, f19, f15
    ps_add f26, f18, f14
    ps_sub f25, f19, f17
    ps_sub f24, f18, f16
    beq cr7, L_8044B924
    beq cr2, L_8044B910
    lwz r31, 0(r24)
    lwz r30, 0(r24)
    lwz r29, 0(r24)
    lwz r28, 0(r24)
    b L_8044B924
L_8044B910:
    beq+ cr1, L_8044B924
    lwz r31, 0(r24)
    lwz r30, 4(r24)
    lwz r29, 8(r24)
    lwz r28, 12(r24)
L_8044B924:
    beq+ cr6, L_8044B95C
    beq+ cr4, L_8044B948
    psq_l f23, 0(r25), 0, 0
    psq_l f21, 8(r25), 0, 0
    nop
    nop
    ps_merge01 f22, f23, f21
    ps_merge01 f20, f21, f23
    b L_8044B968
L_8044B948:
    beq+ cr3, L_8044B95C
    psq_l f23, 0(r25), 0, 0
    psq_l f22, 8(r25), 0, 0
    psq_l f21, 16(r25), 0, 0
    psq_l f20, 24(r25), 0, 0
L_8044B95C:
    beq+ cr5, L_8044B968
    psq_l f19, 0(r26), 0, 0
    psq_l f18, 8(r26), 1, 0
L_8044B968:
    psq_st f31, 0(r27), 0, 6
    psq_st f30, 0(r27), 1, 6
    beq+ cr5, L_8044B97C
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044B97C:
    beq cr7, L_8044B984
    stw r31, 0(r27)
L_8044B984:
    beq+ cr6, L_8044B98C
    psq_st f20, 0(r27), 0, 0
L_8044B98C:
    psq_st f29, 0(r27), 0, 6
    psq_st f28, 0(r27), 1, 6
    beq+ cr5, L_8044B9A0
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044B9A0:
    beq cr7, L_8044B9A8
    stw r30, 0(r27)
L_8044B9A8:
    beq+ cr6, L_8044B9B0
    psq_st f23, 0(r27), 0, 0
L_8044B9B0:
    psq_st f27, 0(r27), 0, 6
    psq_st f26, 0(r27), 1, 6
    beq+ cr5, L_8044B9C4
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
L_8044B9C4:
    beq cr7, L_8044B9CC
    stw r29, 0(r27)
L_8044B9CC:
    beq+ cr6, L_8044B9D4
    psq_st f22, 0(r27), 0, 0
L_8044B9D4:
    add r18, r18, r17
    psq_st f25, 0(r27), 0, 6
    add r16, r16, r15
    psq_st f24, 0(r27), 1, 6
    add r23, r23, r19
    beq+ cr5, L_8044B9F8
    psq_st f19, 0(r27), 0, 7
    psq_st f18, 0(r27), 1, 7
    add r26, r26, r22
L_8044B9F8:
    beq cr7, L_8044BA04
    stw r28, 0(r27)
    add r24, r24, r20
L_8044BA04:
    beq+ cr6, L_8044BA10
    psq_st f21, 0(r27), 0, 0
    add r25, r25, r21
L_8044BA10:
    bdnz L_8044B828
L_8044BA14:
    lwz r0, 8(r1)
    mtcrf 255, r0
    lwz r14, 16(r1)
    lwz r15, 20(r1)
    lwz r16, 24(r1)
    lwz r17, 28(r1)
    lwz r18, 32(r1)
    lwz r19, 36(r1)
    lwz r20, 40(r1)
    lwz r21, 44(r1)
    lwz r22, 48(r1)
    lwz r23, 52(r1)
    lwz r24, 56(r1)
    lwz r25, 60(r1)
    lwz r26, 64(r1)
    lwz r27, 68(r1)
    lwz r28, 72(r1)
    lwz r29, 76(r1)
    lwz r30, 80(r1)
    lwz r31, 84(r1)
    lfd f14, 88(r1)
    lfd f15, 96(r1)
    lfd f16, 104(r1)
    lfd f17, 112(r1)
    lfd f18, 120(r1)
    lfd f19, 128(r1)
    lfd f20, 136(r1)
    lfd f21, 144(r1)
    lfd f22, 152(r1)
    lfd f23, 160(r1)
    lfd f24, 168(r1)
    lfd f25, 176(r1)
    lfd f26, 184(r1)
    lfd f27, 192(r1)
    lfd f28, 200(r1)
    lfd f29, 208(r1)
    lfd f30, 216(r1)
    lfd f31, 224(r1)
    addi r1, r1, 232
    blr
}
