/* Sofdec MPV's block and quantiser-matrix layer (split off mps.c in wave 46; the name is this
 * project's), 0x803D50D4..0x803D6FC0, .rodata 0x805182C8..0x80518390 (the zig-zag scan, the
 * default intra quantiser matrix and a conversion constant), .bss 0x805C8CA8..0x805C8D48 (the two
 * quantiser matrices mpv_dec.c reads and the function table fn_803D59D8 fills).
 *
 * Why a file of its own: everything from 0x803D50D4 on is called from MPV (mpv_api.c, mpv_dec.c,
 * mpv_lib.c), works on MPV's decoder object and uses none of MPS's variables, while MPS
 * (mps.c) ends with its init fn_803D4F90 and its finish; the .rodata (0x805182C8) and .bss
 * (0x805C8CA8) of these functions start on 8-byte boundaries right after MPS's own.
 *
 * Built with cflags_cri_adx.  Status: NonMatching: wave 47 wrote the small functions on the
 * handle (fn_803D53D8, fn_803D58E8..fn_803D59D8, fn_803D65C8, fn_803D65DC; five match):
 * fn_803D53D8 has one instruction (mr r30,r25) scheduled before the work pointer's addi;
 * fn_803D590C and fn_803D594C store the blocks' strides through a pointer of their own in retail
 * (addi r5,h,0x124 / 0x158), where GC/2.7 folds the offsets into the handle under every shape
 * tried (explicit stores, loops, an inline helper); fn_803D50D4,
 * fn_803D548C, fn_803D5A20, fn_803D5DF0, fn_803D642C, fn_803D65F4 and fn_803D6BC8 and the data are
 * not written yet.  The handle's fields at 0x44..0x78 and 0x120..0x188 are reached through
 * offsets here (MpvHandle in CRI/c4.h does not name them yet). */
#include "CRI/c4.h"

#define PIC_AT(h, type, off) (*(type *)((u8 *)(h) + (off)))

/* Where the IDCT puts a block and the row stride it uses. */
typedef struct MpvBlkOut {
    u8 *dst;                    /* 0x00 */
    s32 stride;                 /* 0x04 */
} MpvBlkOut;

typedef u8 (*MpvBlockFunc)(MpvHandle *h, void *blk);
typedef void (*MpvIdctFunc)(MpvSub078 *sub);

/* Decodes the coefficients of a macroblock's coded blocks (cbp from its top bit) with the
 * handle's block routine, which returns whether the block has more than its DC coefficient, and
 * hands the six blocks to the IDCT. */
s32 fn_803D53D8(MpvHandle *h) {
    u8 *flag;
    u8 *coef;
    s32 cbp;
    s32 i;
    u8 *blk;
    MpvSub078 *sub;

    sub = &h->sub078;
    flag = (u8 *)sub;
    blk = (u8 *)h + 0x44;
    coef = (u8 *)h;

    PIC_AT(h, s32, 0x68) = h->quantScale;
    PIC_AT(h, u8 *, 0x64) = h->qNonIntra;
    PIC_AT(h, s32, 0x74) = 1;
    cbp = h->unk34C << 2;
    PIC_AT(h, s32, 0xA0) = cbp;
    for (i = 0; i < 6; i++) {
        if (cbp < 0) {
            PIC_AT(blk, u8 *, 0x1C) = coef + 0x6A0;
            *flag = ((MpvBlockFunc)h->unk133C)(h, blk);
        }
        cbp <<= 1;
        coef += 0x100;
        flag++;
    }
    ((MpvIdctFunc)h->unk2E8)(sub);
    return 0;
}

void fn_803D58E8(MpvHandle *h) {
}

void fn_803D58EC(MpvHandle *h) {
    s32 n = 4;

    if (h->params[5] == 0) {
        n = -1;
    }
    PIC_AT(h, s32, 0x154) = n;
    h->blocks[0].unk00 = n;
}

/* The strides the IDCT writes the six blocks with: the luma blocks' and the chroma blocks'. */
static void MpvSetStrides(MpvBlkOut *out, s32 strideY, s32 strideC) {
    out[0].stride = strideY;
    out[1].stride = strideY;
    out[2].stride = strideC;
    out[3].stride = strideC;
    out[4].stride = strideC;
    out[5].stride = strideC;
}

void fn_803D590C(MpvHandle *h) {
    s32 n = 4;

    if (h->params[5] == 0) {
        n = -1;
    }
    h->blocks[0].unk00 = n;
    MpvSetStrides((MpvBlkOut *)((u8 *)h + 0x124), h->frame.bwd.strideC, h->frame.bwd.strideY);
}

void fn_803DB4D8(void *state);
void fn_803E0CB4(void *state);

/* Points all six blocks at one buffer, 8 bytes a row. */
static void MpvSetBlocks(MpvBlkOut *out, u8 *buf) {
    out[0].dst = buf;
    out[1].dst = buf;
    out[2].dst = buf;
    out[3].dst = buf;
    out[4].dst = buf;
    out[5].dst = buf;
    out[0].stride = 8;
    out[1].stride = 8;
    out[2].stride = 8;
    out[3].stride = 8;
    out[4].stride = 8;
    out[5].stride = 8;
}

void fn_803D594C(MpvHandle *h) {
    s32 n;

    fn_803DB4D8((u8 *)h + 0xCC);
    fn_803E0CB4((u8 *)h + 0xCC);
    n = 4;
    if (h->params[5] == 0) {
        n = -1;
    }
    PIC_AT(h, s32, 0x154) = n;
    MpvSetBlocks((MpvBlkOut *)((u8 *)h + 0x158), (u8 *)h + 0xD20);
}

void fn_803DB088(void);
void fn_803DA96C(void);
void fn_803DAD58(void);
void fn_803DA83C(void);

void *lbl_805C8D28[8];

/* The motion-compensation routines of mpv_mc.c, by prediction kind. */
void fn_803D59D8(void) {
    lbl_805C8D28[0] = fn_803DB088;
    lbl_805C8D28[1] = fn_803DA96C;
    lbl_805C8D28[2] = fn_803DAD58;
    lbl_805C8D28[3] = fn_803DA83C;
    lbl_805C8D28[4] = fn_803DB088;
    lbl_805C8D28[5] = fn_803DA96C;
    lbl_805C8D28[6] = fn_803DAD58;
    lbl_805C8D28[7] = fn_803DAD58;
}

void fn_803D65C8(MpvHandle *h) {
    PIC_AT(h, s32, 0x350) = 0x400;
    PIC_AT(h, s32, 0x358) = 0x400;
    PIC_AT(h, s32, 0x354) = 0x400;
}

/* Clears a motion vector's state (MpvMotion from unk10). */
void fn_803D65DC(MpvMotion *m) {
    m->unk10 = 0;
    m->unk14 = 0;
    m->x = 0;
    m->y = 0;
}
