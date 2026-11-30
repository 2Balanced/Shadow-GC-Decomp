/* CRI MPV: macroblock reconstruction, 0x803DE58C..0x803DF9A8 (range c4, wave 45).
 * The macroblock decoders of the table in mpv_dec.c: skipped macroblocks (fn_803DE58C,
 * fn_803DEC08), intra (fn_803DF8FC), forward, backward and bidirectional prediction
 * (fn_803DF6CC, fn_803DF618, fn_803DF540), the motion-compensation dispatcher fn_803DF3A0, and
 * the routines they hand the blocks to.  .rodata: 1.0f for the paired-single routines.
 * Not written (hand-written assembly in the original, paired singles or dcbz copies and no
 * compiler prologue): fn_803DE67C (copies a skipped macroblock), fn_803DED2C and fn_803DF124
 * (inverse DCT and add of predicted blocks), fn_803DF780 (inverse DCT of intra blocks).
 * .bss: the two tables of motion-compensation routines (filled by fn_803DFA6C, mpv_mc2.c).  They
 * belong here and not to mpv_mc2.c: GC/2.7 lays out a file's .bss in the order of first use, and
 * fn_803DF3A0 reads lbl_805CA920 first, where fn_803DFA6C writes lbl_805CA940 first.
 * Built with cflags_cri_mpv.  Status: NonMatching (the assembly routines; fn_803DF3A0 is not
 * written; fn_803DF540, fn_803DF618 and fn_803DF6CC are two rows off, the last call's first two
 * argument registers set in the other order; fn_803DEC08 and fn_803DF8FC have register and load
 * order residues). */
#include "CRI/c4.h"

void *lbl_805CA920[8];
void *lbl_805CA940[8];

typedef struct MpvMbPos {
    s32 offC;                   /* 0x00: offset of the macroblock in a chroma plane */
    s32 offY;                   /* 0x04: in the luma plane */
} MpvMbPos;

void fn_803DE67C(MpvMbPos *pos, MpvPlanes *dst, MpvPlanes *src);
void fn_803DED2C(MpvBlkInfo *blk, MpvBlockDst *blocks, s32 n);
void fn_803DF124(MpvBlkInfo *blk, MpvBlockDst *blocks, s32 n);
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, void *mv);
void fn_803DF780(void *work, MpvBlockDst *blocks, u8 *clip);

/* Skipped macroblocks of an intra picture: each is decoded by the skip callback. */
void fn_803DE58C(MpvHandle *h, s32 n) {
    s32 end;
    void (*func)(MpvHandle *h);

    h->unk34C = 0;
    n--;
    end = h->mbNext;
    func = h->skipFunc;
    h->mbNext = end - n;
    h->mbCol -= n;
    while (h->mbCol < 0) {
        h->mbCol += h->picInfo.mbWidth;
        h->mbRow--;
    }
    while (h->mbNext < end) {
        func(h);
        h->mbCol++;
        if (h->mbCol >= h->picInfo.mbWidth) {
            h->mbCol = 0;
            h->mbRow++;
        }
        h->mbNext++;
    }
}

/* Skipped macroblocks of a predicted picture: copied from the forward reference. */
void fn_803DEC08(MpvHandle *h, s32 n) {
    s32 end;
    MpvPlanes *dst;
    MpvPlanes *src;
    MpvMbPos pos;

    dst = &h->frame.fwd;
    n--;
    end = h->mbNext;
    src = &h->frame.bwd;
    h->mbNext = end - n;
    h->mbCol -= n;
    while (h->mbCol < 0) {
        h->mbCol += h->picInfo.mbWidth;
        h->mbRow--;
    }
    while (h->mbNext < end) {
        pos.offC = h->mbCol * 8 + h->mbRow * 8 * dst->strideC;
        pos.offY = h->mbCol * 16 + h->mbRow * 16 * dst->strideY;
        fn_803DE67C(&pos, dst, src);
        h->mbCol++;
        if (h->mbCol >= h->picInfo.mbWidth) {
            h->mbCol = 0;
            h->mbRow++;
        }
        h->mbNext++;
    }
}

/* Points the six blocks at the macroblock in the frame being decoded. */
#define MPV_SET_BLOCKS(h, pos) \
    do { \
        (h)->blocks[0].dst = (h)->bufU + (pos).offC; \
        (h)->blocks[1].dst = (h)->bufV + (pos).offC; \
        (h)->blocks[2].dst = (h)->bufY + (pos).offY; \
        (h)->blocks[3].dst = (h)->blocks[2].dst + 8; \
        (h)->blocks[4].dst = (h)->blocks[2].dst + (h)->strideY * 8; \
        (h)->blocks[5].dst = (h)->blocks[4].dst + 8; \
    } while (0)

/* A bidirectionally predicted macroblock. */
void fn_803DF540(MpvHandle *h) {
    MpvMbPos pos;
    MpvPlanes *ref = &h->frame.fwd;
    MpvBlkInfo *blk = &h->blk;

    fn_803DF3A0(h, h->blk.coef0, &pos, ref, h->unk2F0);
    fn_803DF3A0(h, blk->coef1, &pos, &ref[1], h->unk314);
    MPV_SET_BLOCKS(h, pos);
    fn_803DED2C(blk, h->blocks, h->unk34C);
}

/* A macroblock predicted from the backward reference. */
void fn_803DF618(MpvHandle *h) {
    MpvMbPos pos;
    MpvBlkInfo *blk = &h->blk;

    fn_803DF3A0(h, blk->coef0, &pos, &h->frame.bwd, h->unk314);
    MPV_SET_BLOCKS(h, pos);
    fn_803DF124(blk, h->blocks, h->unk34C);
}

/* A macroblock predicted from the forward reference. */
void fn_803DF6CC(MpvHandle *h) {
    MpvMbPos pos;
    MpvBlkInfo *blk = &h->blk;

    fn_803DF3A0(h, blk->coef0, &pos, &h->frame.fwd, h->unk2F0);
    MPV_SET_BLOCKS(h, pos);
    fn_803DF124(blk, h->blocks, h->unk34C);
}

/* An intra macroblock. */
void fn_803DF8FC(MpvHandle *h) {
    MpvMbPos pos;
    s32 strideY = h->strideY;

    pos.offC = h->mbCol * 8 + h->mbRow * 8 * h->strideC;
    pos.offY = h->mbCol * 16 + h->mbRow * 16 * strideY;
    h->blocks[0].dst = h->bufU + pos.offC;
    h->blocks[1].dst = h->bufV + pos.offC;
    h->blocks[2].dst = h->bufY + pos.offY;
    h->blocks[3].dst = h->blocks[2].dst + 8;
    h->blocks[4].dst = h->blocks[2].dst + strideY * 8;
    h->blocks[5].dst = h->blocks[4].dst + 8;
    fn_803DF780((u8 *)h + 0x3A0, h->blocks, h->clip);
}
