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
 * Built with cflags_cri_adx.  Status: NonMatching.  Written: fn_803D50D4 (the scan and matrix in
 * the IDCT's order and the work area's tables; matches but for the pooled base's name, which only
 * the unwritten functions' second .rodata object (0.0 at 0x80518388) gives its real name),
 * fn_803D53D8, fn_803D58E8..fn_803D59D8, fn_803D642C (a motion vector component), fn_803D65C8,
 * fn_803D65DC, the four constant tables and the .bss (its order kept by a stand-in the linker
 * drops, MpvPicBssOrder).  Near misses: fn_803D53D8 (mr r30,r25
 * scheduled before the work pointer's addi); fn_803D590C and fn_803D594C (retail stores the
 * blocks' strides through a pointer of its own, addi r5,h,0x124 / 0x158, where GC/2.7 folds the
 * offsets into the handle under explicit stores, loops and an inline helper); fn_803D642C (the
 * code length in r30 where retail has r31, and mv->f loaded straight into r11; the bit pattern
 * and the code share a variable, the f-1-r term reuses r_size's).  Not written yet:
 * fn_803D548C, fn_803D5A20, fn_803D5DF0, fn_803D65F4, fn_803D6BC8 (the coefficient and macroblock
 * decoders).  Read of fn_803D5DF0 (wave 47 round 3, for whoever writes it): the P-picture
 * slice loop.  It keeps the handle's bit reader (MpvBits at h+0, the SJ chunk at h+0x1328) in
 * locals cur/next/pos/ptr (r30/r29/r31/r28) and uses three bit-reader macros that the other four
 * functions share: PEEK(n) (cur >> (32-n), or'd with next >> (64-n-pos) when pos > 32-n), SKIP(n)
 * (pos += n; on pos >= 32 refill from *ptr++) and GET(n) (fn_803D642C's r_size read).  Per
 * macroblock: the address increment (VLC lbl_805CA90C/lbl_805CA908; codes 0x22 stuffing, 0x23
 * escape +33, 0x24 end), mb_type (lbl_805CA900, 6 bits, unless intra), quantiser (5 bits, into
 * quantScale), forward and backward motion vectors (fn_803D642C twice each on unk2F0/unk314),
 * cbp (lbl_805CA8F4, 9 bits), then the block callbacks (0x2C8/0x2D0 for intra, else the
 * motion-compensation routine picked by mb_type from 0x2D4 and 0x2CC for coded blocks), the
 * per-macroblock callback countdown at 0x1344 (params[7], 0x1B0/0x1B4), and every 0x800 bytes
 * the SJ chunk is returned and re-fetched (fn_803CAEE4, vtable slots 0x18/0x1C/0x20).  The
 * handle's fields at 0x44..0x78 and 0x120..0x188 are reached through offsets
 * here (MpvHandle in CRI/c4.h does not name them yet). */
#include "CRI/c4.h"

#define PIC_AT(h, type, off) (*(type *)((u8 *)(h) + (off)))

/* Where the IDCT puts a block and the row stride it uses. */
typedef struct MpvBlkOut {
    u8 *dst;                    /* 0x00 */
    s32 stride;                 /* 0x04 */
} MpvBlkOut;

void fn_803D2F94(const u8 *src, s8 *dst);
void fn_80402208(void *dst, const void *src, s32 words);
void *memcpy(void *dst, const void *src, unsigned long n);

/* The layer's constant tables: the bit masks of the bit reader (0xFFFF >> n), the zig-zag scan,
 * MPEG-1's default intra quantiser matrix and a table of 32 bytes the decoder copies into its work
 * area.  Four objects addressed from one pooled base in fn_803D50D4 (which is why the binary's
 * symbols name only the first). */
const u16 lbl_805182C8[16] = {
    0xFFFF, 0x7FFF, 0x3FFF, 0x1FFF, 0x0FFF, 0x07FF, 0x03FF, 0x01FF,
    0x00FF, 0x007F, 0x003F, 0x001F, 0x000F, 0x0007, 0x0003, 0x0001,
};
const s8 lbl_805182E8[64] = {
    0, 1, 8, 16, 9, 2, 3, 10, 17, 24, 32, 25, 18, 11, 4, 5,
    12, 19, 26, 33, 40, 48, 41, 34, 27, 20, 13, 6, 7, 14, 21, 28,
    35, 42, 49, 56, 57, 50, 43, 36, 29, 22, 15, 23, 30, 37, 44, 51,
    58, 59, 52, 45, 38, 31, 39, 46, 53, 60, 61, 54, 47, 55, 62, 63,
};
const u8 lbl_80518328[64] = {
    8, 16, 19, 22, 26, 27, 29, 34, 16, 16, 22, 24, 27, 29, 34, 37,
    19, 22, 26, 27, 29, 34, 34, 38, 22, 22, 26, 27, 29, 34, 37, 40,
    22, 26, 27, 29, 32, 35, 40, 48, 26, 27, 29, 32, 35, 40, 48, 58,
    26, 27, 29, 34, 38, 46, 56, 69, 27, 29, 35, 38, 46, 56, 69, 83,
};
const u8 lbl_80518368[32] = {5, 4, 3, 3, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1};

u8 lbl_805C8CA8[64];            /* the default intra matrix in the IDCT's order */
s8 lbl_805C8CE8[64];            /* the zig-zag scan in the IDCT's order */

/* Stand-in, not in the game: an uncalled function that the linker drops.  GC/2.7 lays the
 * file's .bss out in the order of first use, and retail has the matrix ahead of the scan although
 * fn_803D50D4 writes the scan first; this reference ahead of it keeps retail's order. */
void MpvPicBssOrder(void) {
    lbl_805C8CA8[0] = 0;
    lbl_805C8CE8[0] = 0;
}

/* Builds the scan and matrix in the IDCT's order and sets up the decoder's tables in the work
 * area: the scan, the bit masks, the 32-byte table and the VLC tables with their lengths. */
void fn_803D50D4(u8 *wb) {
    u8 order[64];
    s8 map[64];
    s32 i;
    u8 *p;

    for (i = 0; i < 64; i++) {
        order[i] = i;
    }
    fn_803D2F94(order, map);
    for (i = 0; i < 64; i++) {
        lbl_805C8CE8[i] = map[lbl_805182E8[i]];
        lbl_805C8CA8[map[i]] = lbl_80518328[i];
    }
    p = wb + 0x1120;
    if (p != NULL) {
        fn_80402208(p, lbl_805C8CE8, 16);
    }
    p = wb + 0x1100;
    if (p != NULL) {
        fn_80402208(p, lbl_805182C8, 8);
    }
    memcpy(wb + 0x1260, lbl_80518368, 32);
    PIC_AT(wb, u8 *, 0x1280) = (u8 *)lbl_805CA8CC - 0x10;
    PIC_AT(wb, s32, 0x1284) = 21;
    PIC_AT(wb, u8 *, 0x1288) = (u8 *)lbl_805CA8D0 - 0x20;
    PIC_AT(wb, s32, 0x128C) = 19;
    PIC_AT(wb, u8 *, 0x1290) = (u8 *)lbl_805CA8D4 - 0x20;
    PIC_AT(wb, s32, 0x1294) = 18;
    PIC_AT(wb, u8 *, 0x1298) = (u8 *)lbl_805CA8D8 - 0x20;
    PIC_AT(wb, s32, 0x129C) = 17;
    PIC_AT(wb, u8 *, 0x12A0) = (u8 *)lbl_805CA8DC - 0x20;
    PIC_AT(wb, s32, 0x12A4) = 16;
    PIC_AT(wb, u8 *, 0x12A8) = (u8 *)lbl_805CA8E0 - 0x20;
    PIC_AT(wb, s32, 0x12AC) = 15;
}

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

/* The decoder's bit reader: the current word (bits at the top), the next word, the number of
 * bits of the current word consumed and the words still to read. */
typedef struct MpvBits {
    u32 cur;                    /* 0x00 */
    u32 next;                   /* 0x04 */
    s32 pos;                    /* 0x08 */
    u32 *ptr;                   /* 0x0C */
} MpvBits;

/* Decodes one motion vector component: the motion code (VLC tables lbl_805CA8FC for codes of
 * more than four leading zeros, lbl_805CA8F8 for the others; 0x7F marks no code), the residual of
 * r_size bits, the prediction and the wrap to the range; -1 for a bad code. */
s32 fn_803D642C(MpvBits *br, MpvMotion *mv, s32 *out, s32 *pred) {
    s32 code;
    s32 n;
    s32 t;
    s32 pos = br->pos;
    u32 cur = br->cur;
    u32 next = br->next;
    u32 *ptr = br->ptr;
    s32 ret = 0;
    s32 c = cur >> 21;
    s32 rsize = mv->rsize;
    s32 shift = mv->shift;

    if (pos > 21) {
        c |= next >> (53 - pos);
    }
    if (((u32)c >> 7) == 0) {
        t = ((s16 *)lbl_805CA8FC)[c];
    } else {
        t = ((s16 *)lbl_805CA8F8)[(u32)c >> 6];
    }
    code = (s8)t;
    if (code == 0x7F) {
        ret = -1;
    } else {
        n = (t >> 8) & 0xFF;
        pos += n;
        if (pos >= 32) {
            pos -= 32;
            cur = next << pos;
            next = *ptr++;
        } else {
            cur <<= n;
        }
        if (code == 0) {
            *out = *pred;
        } else {
            if (rsize != 0) {
                t = 32 - rsize;
                if (pos >= t) {
                    pos -= t;
                    if (pos != 0) {
                        cur |= next >> (rsize - pos);
                        t = cur >> t;
                        cur = next << pos;
                    } else {
                        t = cur >> t;
                        cur = next;
                    }
                    next = *ptr++;
                } else {
                    t = cur >> t;
                    pos += rsize;
                    cur <<= rsize;
                }
                code <<= rsize;
                rsize = mv->f - 1 - t;
                if (code > 0) {
                    code -= rsize;
                } else {
                    code += rsize;
                }
            }
            code += *pred;
            *out = (code << shift) >> shift;
            *pred = *out;
        }
        if (mv->fullPel) {
            *out <<= 1;
        }
    }
    br->cur = cur;
    br->next = next;
    br->pos = pos;
    br->ptr = ptr;
    return ret;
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
