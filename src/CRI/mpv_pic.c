/* Sofdec MPV's block and slice layer (split off mps.c in wave 46; the name is this project's),
 * 0x803D50D4..0x803D6FC0, .rodata 0x805182C8..0x80518390 (the bit masks, the zig-zag scan, the
 * default intra quantiser matrix, a 32-byte table and the 0.0 of the block clear), .bss
 * 0x805C8CA8..0x805C8D48 (the two quantiser matrices mpv_dec.c reads and the function table
 * fn_803D59D8 fills).
 *
 * Why a file of its own: everything from 0x803D50D4 on is called from MPV (mpv_api.c, mpv_dec.c,
 * mpv_lib.c), works on MPV's decoder object and uses none of MPS's variables, while MPS
 * (mps.c) ends with its init fn_803D4F90 and its finish; the .rodata (0x805182C8) and .bss
 * (0x805C8CA8) of these functions start on 8-byte boundaries right after MPS's own.
 *
 * Contents: the table set-up fn_803D50D4; the macroblock block decoders fn_803D53D8 (coded
 * blocks, non-intra) and fn_803D548C (intra: clears the six blocks first); the IDCT output
 * set-ups fn_803D58E8..fn_803D594C; the motion-compensation table fn_803D59D8; the slice
 * decoders mpv_dec.c's lbl_80518398 lists by picture type, fn_803D6BC8 (I), fn_803D65F4 (P),
 * fn_803D5DF0 (B) and fn_803D5A20 (D); the motion vector component fn_803D642C and the predictor
 * resets fn_803D65C8/fn_803D65DC (which P's decoder, defined after them, expands; B's writes them
 * out).  The slice decoders keep the handle's bit reader (MpvBits at h+0, the SJ chunk at h+0x1328)
 * in locals and share the macros BR_* (open, peek, skip, get, get one bit, park in the handle for
 * a callee and take back), MB_ADDR (the macroblock address increment with its stuffing, escape and
 * end codes), MB_CALLBACK (the per-macroblock callback at 0x1344) and SJ_REFILL (every 0x800 bytes
 * the chunk is handed back to the stream joint and fetched anew).
 *
 * Built with cflags_cri_adx.  Status: Matching (wave 51).
 * Levers found: the four tables are static (the pool's first object is local, as symbols.txt now
 * says); the IDCT output descriptions come from an inline accessor (MpvGetIdctOut: its result is
 * not propagated, so the stores of fn_803D590C/fn_803D594C keep their own base); the block
 * argument's fields are written through blk (fn_803D53D8's schedule); the slice loops of B and P
 * have opt_loop_invariants off (retail recomputes the vector addresses at each call) and
 * fn_803D642C opt_common_subs off (the code length is a back-end temporary, r31), as has
 * fn_803D594C (retail computes h + 0xCC again for its second call).
 * fn_803D548C: the clear is written with pointer increments, which split its stores into basic
 * blocks where retail's do (83 stores folded into the handle, the rest on the pointer at
 * h + 0x740); the block routine returns an int (see MpvBlockFunc), which gives the sixth call
 * retail's argument order (probes/CRI_mpv_pic_w51c2c.py). */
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
 * symbols name only the first); static, as the pool's first object is local. */
static const u16 lbl_805182C8[16] = {
    0xFFFF, 0x7FFF, 0x3FFF, 0x1FFF, 0x0FFF, 0x07FF, 0x03FF, 0x01FF,
    0x00FF, 0x007F, 0x003F, 0x001F, 0x000F, 0x0007, 0x0003, 0x0001,
};
static const s8 lbl_805182E8[64] = {
    0, 1, 8, 16, 9, 2, 3, 10, 17, 24, 32, 25, 18, 11, 4, 5,
    12, 19, 26, 33, 40, 48, 41, 34, 27, 20, 13, 6, 7, 14, 21, 28,
    35, 42, 49, 56, 57, 50, 43, 36, 29, 22, 15, 23, 30, 37, 44, 51,
    58, 59, 52, 45, 38, 31, 39, 46, 53, 60, 61, 54, 47, 55, 62, 63,
};
static const u8 lbl_80518328[64] = {
    8, 16, 19, 22, 26, 27, 29, 34, 16, 16, 22, 24, 27, 29, 34, 37,
    19, 22, 26, 27, 29, 34, 34, 38, 22, 22, 26, 27, 29, 34, 37, 40,
    22, 26, 27, 29, 32, 35, 40, 48, 26, 27, 29, 32, 35, 40, 48, 58,
    26, 27, 29, 34, 38, 46, 56, 69, 27, 29, 35, 38, 46, 56, 69, 83,
};
static const u8 lbl_80518368[32] = {5, 4, 3, 3, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1};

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

/* The block routines return an int that the callers store into a byte flag: the conversion leaves
 * a clrlwi that the stb does not use, which the allocator deletes, so the block of each call is
 * scheduled a second time after allocation (fn_803D548C's sixth call takes retail's order and
 * registers only so). */
typedef s32 (*MpvBlockFunc)(MpvHandle *h, void *blk);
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

    PIC_AT(blk, s32, 0x24) = h->quantScale;
    PIC_AT(blk, u8 *, 0x20) = h->qNonIntra;
    PIC_AT(blk, s32, 0x30) = 1;
    cbp = h->unk34C << 2;
    PIC_AT(blk, s32, 0x5C) = cbp;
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

/* Clears sixteen doubles, 8 bytes at a time, moving the pointer on (written with the
 * increments: the stores of the clear split into basic blocks where retail's do, and the stores
 * after the first block's 83 stay on the pointer, h + 0x740 at that point). */
#define CLR16(p)                                                                                   \
    *(p)++ = 0.0; *(p)++ = 0.0; *(p)++ = 0.0; *(p)++ = 0.0;                                        \
    *(p)++ = 0.0; *(p)++ = 0.0; *(p)++ = 0.0; *(p)++ = 0.0;                                        \
    *(p)++ = 0.0; *(p)++ = 0.0; *(p)++ = 0.0; *(p)++ = 0.0;                                        \
    *(p)++ = 0.0; *(p)++ = 0.0; *(p)++ = 0.0; *(p)++ = 0.0

/* Decodes an intra macroblock: clears the six blocks' coefficients, decodes each block with the
 * handle's intra block routine (the DC predictors at 0x350..0x358, the intra matrix) and hands
 * the six blocks to the IDCT. */
s32 fn_803D548C(MpvHandle *h) {
    double *clr;
    u8 *blk;
    u8 *flag;

    clr = (double *)((u8 *)h + 0x6A0);
    CLR16(clr); CLR16(clr); CLR16(clr); CLR16(clr);
    CLR16(clr); CLR16(clr); CLR16(clr); CLR16(clr);
    CLR16(clr); CLR16(clr); CLR16(clr); CLR16(clr);
    blk = (u8 *)h + 0x44;
    flag = (u8 *)&h->sub078;
    PIC_AT(blk, s32, 0x24) = h->quantScale;
    PIC_AT(blk, u8 *, 0x20) = h->qIntra;
    PIC_AT(blk, s32, 0x30) = 0;
    PIC_AT(blk, void *, 0x2C) = h->unk1348;
    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x350;
    PIC_AT(blk, u8 *, 0x1C) = &h->unk384[0x6A0 - 0x384];
    flag[0] = ((MpvBlockFunc)h->idctFunc)(h, blk);
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0x7A0;
    flag[1] = ((MpvBlockFunc)h->idctFunc)(h, blk);
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0x8A0;
    flag[2] = ((MpvBlockFunc)h->idctFunc)(h, blk);
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0x9A0;
    flag[3] = ((MpvBlockFunc)h->idctFunc)(h, blk);
    PIC_AT(blk, void *, 0x2C) = h->unk134C;
    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x354;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xAA0;
    flag[4] = ((MpvBlockFunc)h->idctFunc)(h, blk);
    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, blk);
    ((MpvIdctFunc)h->unk2E4)((MpvSub078 *)flag);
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

/* The IDCT's two output descriptions (0x120, 0x154): the block count and the six blocks. */
typedef struct MpvIdctOut {
    s32 n;                      /* 0x00 */
    MpvBlkOut blk[6];           /* 0x04 */
} MpvIdctOut;

static inline MpvIdctOut *MpvGetIdctOut(MpvHandle *h, s32 i) {
    return (MpvIdctOut *)((u8 *)h + 0x120) + i;
}

void fn_803D590C(MpvHandle *h) {
    MpvIdctOut *o;
    s32 n;
    MpvBlkOut *out;
    s32 s;

    o = MpvGetIdctOut(h, 0);
    out = o->blk;
    n = 4;
    if (h->params[5] == 0) {
        n = -1;
    }
    o->n = n;
    s = h->frame.bwd.strideC;
    out[0].stride = s;
    out[1].stride = s;
    s = h->frame.bwd.strideY;
    out[2].stride = s;
    out[3].stride = s;
    out[4].stride = s;
    out[5].stride = s;
}

void fn_803DB4D8(void *state);
void fn_803E0CB4(void *state);

#pragma opt_common_subs off
void fn_803D594C(MpvHandle *h) {
    MpvIdctOut *o;
    s32 n;
    u8 *buf;
    MpvBlkOut *out;

    fn_803DB4D8((u8 *)h + 0xCC);
    fn_803E0CB4((u8 *)h + 0xCC);
    o = MpvGetIdctOut(h, 1);
    out = o->blk;
    buf = (u8 *)h + 0xD20;
    n = 4;
    if (h->params[5] == 0) {
        n = -1;
    }
    o->n = n;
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
#pragma opt_common_subs reset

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
 * bits of the current word consumed and the words still to read.  The slice decoders keep it in
 * locals and park it at the handle's start (MpvBits) while a callee reads the stream. */
typedef struct MpvBits {
    u32 cur;                    /* 0x00 */
    u32 next;                   /* 0x04 */
    s32 pos;                    /* 0x08 */
    u32 *ptr;                   /* 0x0C */
} MpvBits;

/* The bit reader's macros, on the locals cur, next, pos and ptr. */
/* Starts reading at the chunk's first byte. */
#define BR_OPEN(p)                                                                              \
    ptr = (u32 *)((u32)(p) & ~3);                                                               \
    pos = ((u32)(p) - (u32)ptr) << 3;                                                           \
    cur = ptr[0];                                                                               \
    next = ptr[1];                                                                              \
    cur <<= pos;                                                                                \
    ptr += 2

/* The next n bits, not consumed. */
#define BR_PEEK(v, n)                                                                           \
    v = cur >> (32 - (n));                                                                      \
    if (pos > 32 - (n)) {                                                                       \
        v |= next >> (64 - (n) - pos);                                                          \
    }

/* Consumes n bits. */
#define BR_SKIP(n)                                                                              \
    pos += (n);                                                                                 \
    if (pos >= 32) {                                                                            \
        pos -= 32;                                                                              \
        cur = next << pos;                                                                      \
        next = *ptr++;                                                                          \
    } else {                                                                                    \
        cur <<= (n);                                                                            \
    }

/* Reads n bits. */
#define BR_GET(v, n)                                                                            \
    if (pos >= 32 - (n)) {                                                                      \
        pos -= 32 - (n);                                                                        \
        if (pos != 0) {                                                                         \
            cur |= next >> ((n) - pos);                                                         \
            v = cur >> (32 - (n));                                                              \
            cur = next << pos;                                                                  \
        } else {                                                                                \
            v = cur >> (32 - (n));                                                              \
            cur = next;                                                                         \
        }                                                                                       \
        next = *ptr++;                                                                          \
    } else {                                                                                    \
        v = cur >> (32 - (n));                                                                  \
        cur <<= (n);                                                                            \
        pos += (n);                                                                             \
    }

/* Reads one bit. */
#define BR_GET1(v)                                                                              \
    v = cur >> 31;                                                                              \
    if (pos == 31) {                                                                            \
        cur = next;                                                                             \
        next = *ptr++;                                                                          \
        pos = 0;                                                                                \
    } else {                                                                                    \
        cur <<= 1;                                                                              \
        pos++;                                                                                  \
    }

/* Parks the reader in the handle for a callee, and takes it back. */
#define BR_SAVE(h)                                                                              \
    ((MpvBits *)(h))->cur = cur;                                                                \
    ((MpvBits *)(h))->next = next;                                                              \
    ((MpvBits *)(h))->pos = pos;                                                                \
    ((MpvBits *)(h))->ptr = ptr

#define BR_LOAD(h)                                                                              \
    cur = ((MpvBits *)(h))->cur;                                                                \
    next = ((MpvBits *)(h))->next;                                                              \
    pos = ((MpvBits *)(h))->pos;                                                                \
    ptr = ((MpvBits *)(h))->ptr

/* The bytes of the chunk read so far. */
#define BR_USED(h, pos) ((u8 *)(ptr - 2) + (((pos) + 7) >> 3) - (h)->ck.data)

/* The macroblock address increment: the VLC (tables a for codes with a leading 1 in their first
 * bits, b for the others; each entry is the length, the increment and, for I and D pictures, the
 * macroblock type), the stuffing (0x22) and escape (0x23, 33 more) codes and the end of the
 * slice (0x24).  inc is the increment, -2 for the end or an address past the picture. */
#define MB_ADDR(n, a, b)                                                                        \
    old = h->mbNext;                                                                            \
    for (;;) {                                                                                  \
        BR_PEEK(v, n);                                                                          \
        if ((v >> ((n) - 4)) == 0) {                                                            \
            t = ((s16 *)a)[v];                                                                  \
        } else {                                                                                \
            t = ((s16 *)b)[v >> 6];                                                             \
        }                                                                                       \
        BR_SKIP(t & 0xF);                                                                       \
        code = (s32)((t >> 2) & 0xFF) >> 2;                                                     \
        if (code == 0x22) {                                                                     \
            continue;                                                                           \
        }                                                                                       \
        if (code != 0x23) {                                                                     \
            break;                                                                              \
        }                                                                                       \
        h->mbNext += 33;                                                                        \
    }                                                                                           \
    if (code == 0x24) {                                                                         \
        inc = -2;                                                                               \
    } else {                                                                                    \
        h->mbNext += code;                                                                      \
        h->unk348 = t >> 10;                                                                    \
        if (h->mbNext > h->mbCount) {                                                           \
            inc = -2;                                                                           \
        } else {                                                                                \
            inc = h->mbNext - old;                                                              \
            h->mbCol += inc;                                                                    \
            while (h->mbCol >= h->picInfo.mbWidth) {                                            \
                h->mbCol -= h->picInfo.mbWidth;                                                 \
                h->mbRow++;                                                                     \
            }                                                                                   \
        }                                                                                       \
    }

/* The per-macroblock callback (params[7] macroblocks apart, params[8] called with params[9]). */
#define MB_CALLBACK(h)                                                                          \
    if (--h->unk1344 <= 0) {                                                                    \
        h->unk1344 = h->params[7];                                                              \
        ((void (*)(s32))h->params[8])(h->params[9]);                                            \
    }

/* Every 0x800 bytes: hands the bytes read back to the stream joint and fetches the rest anew. */
#define SJ_REFILL(sj, h)                                                                        \
    fn_803CAEE4(&h->ck, used, &h->ck, &rest);                                                   \
    sj->vtbl->unget(sj, 0, &h->ck);                                                             \
    sj->vtbl->put(sj, 1, &rest);                                                                \
    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);                                                   \
    BR_OPEN(h->ck.data);                                                                        \
    BR_SKIP(rem)

void fn_803CAEE4(SjChunk *ck, s32 len, SjChunk *a, SjChunk *b);
s32 fn_803D841C(SjObj *sj);
s32 fn_803D642C(MpvBits *br, MpvMotion *mv, s32 *out, s32 *pred);
typedef void (*MpvMbFunc)(MpvHandle *h);

/* The slice decoder of D pictures: DC-only intra macroblocks, each followed by its end bit. */
void fn_803D5A20(MpvHandle *h, SjObj *sj) {
    u32 cur;
    s32 pos;
    u32 next;
    u32 *ptr;
    u32 v;
    u32 t;
    s32 code;
    u32 inc;
    s32 old;
    s32 rem;
    s32 used;
    SjChunk rest;
    SjChunk last;

    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
    BR_OPEN(h->ck.data);
    BR_SKIP(h->bitPos);
    for (;;) {
        BR_PEEK(v, 23);
        if (v == 0) {
            break;
        }
        MB_ADDR(12, lbl_805CA91C, lbl_805CA918);
        if (inc == -2) {
            break;
        }
        BR_SAVE(h);
        ((MpvMbFunc)h->unk2C8)(h);
        ((MpvMbFunc)h->unk2D0)(h);
        MB_CALLBACK(h);
        BR_LOAD(h);
        BR_GET1(v);
        if (v != 1) {
            break;
        }
        rem = pos & 7;
        used = BR_USED(h, pos - rem);
        if (h->ck.len - used <= 0x800) {
            SJ_REFILL(sj, h);
        }
    }
    used = BR_USED(h, pos);
    fn_803CAEE4(&h->ck, used, &h->ck, &last);
    sj->vtbl->unget(sj, 0, &h->ck);
    sj->vtbl->put(sj, 1, &last);
    fn_803D841C(sj);
}

/* The slice decoder of B pictures: skipped macroblocks (the previous macroblock's prediction, the
 * DC predictors reset), the macroblock type, the quantiser, the forward and backward vectors, the
 * coded block pattern, then an intra macroblock (the vector predictors cleared) or the
 * motion-compensation routine of the macroblock's directions (0x2D4 + 4 * (type >> 2 & 3); with
 * neither direction the previous one, which 0x2D4 keeps). */
#pragma opt_loop_invariants off
void fn_803D5DF0(MpvHandle *h, SjObj *sj) {
    s32 pos;
    u32 cur;
    u32 next;
    u32 *ptr;
    u32 v;
    u32 t;
    s32 code;
    u32 inc;
    s32 old;
    s32 rem;
    s32 used;
    s32 first;
    s32 err;
    s32 err2;
    u32 flags;
    MpvMbFunc mc;
    SjChunk rest;
    SjChunk last;

    first = 1;
    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
    BR_OPEN(h->ck.data);
    BR_SKIP(h->bitPos);
    for (;;) {
        BR_PEEK(v, 23);
        if (v == 0) {
            break;
        }
        MB_ADDR(11, lbl_805CA90C, lbl_805CA908);
        if (inc == -2) {
            break;
        }
        if (!first && inc > 1) {
            ((MpvMbFunc)h->unk2C4)(h);
            PIC_AT(h, s32, 0x350) = 0x400;
            PIC_AT(h, s32, 0x358) = 0x400;
            PIC_AT(h, s32, 0x354) = 0x400;
        }
        if (!(h->unk348 & 0x20)) {
            BR_PEEK(v, 6);
            t = ((s16 *)lbl_805CA900)[v];
            h->unk348 = t >> 8;
            BR_SKIP((u8)t);
        }
        if (h->unk348 & 0x10) {
            BR_GET(v, 5);
            h->quantScale = v;
        }
        if (h->unk348 & 0x8) {
            BR_SAVE(h);
            err = fn_803D642C((MpvBits *)h, (MpvMotion *)h->unk2F0, &((MpvMotion *)h->unk2F0)->x,
                              &((MpvMotion *)h->unk2F0)->unk10);
            err2 = fn_803D642C((MpvBits *)h, (MpvMotion *)h->unk2F0, &((MpvMotion *)h->unk2F0)->y,
                               &((MpvMotion *)h->unk2F0)->unk14);
            BR_LOAD(h);
            if (err | err2) {
                break;
            }
        }
        if (h->unk348 & 0x4) {
            BR_SAVE(h);
            err = fn_803D642C((MpvBits *)h, (MpvMotion *)h->unk314, &((MpvMotion *)h->unk314)->x,
                              &((MpvMotion *)h->unk314)->unk10);
            err2 = fn_803D642C((MpvBits *)h, (MpvMotion *)h->unk314, &((MpvMotion *)h->unk314)->y,
                               &((MpvMotion *)h->unk314)->unk14);
            BR_LOAD(h);
            if (err | err2) {
                break;
            }
        }
        if (h->unk348 & 0x2) {
            BR_PEEK(v, 9);
            t = ((s16 *)lbl_805CA8F4)[v];
            h->unk34C = (t >> 4) << 20;
            BR_SKIP((u8)t);
        } else {
            h->unk34C = 0;
        }
        BR_SAVE(h);
        flags = h->unk348;
        if (flags & 0x1) {
            ((MpvMbFunc)h->unk2C8)(h);
            ((MpvMbFunc)h->unk2D0)(h);
            ((MpvMotion *)h->unk2F0)->unk10 = 0;
            ((MpvMotion *)h->unk2F0)->unk14 = 0;
            ((MpvMotion *)h->unk2F0)->x = 0;
            ((MpvMotion *)h->unk2F0)->y = 0;
            ((MpvMotion *)h->unk314)->unk10 = 0;
            ((MpvMotion *)h->unk314)->unk14 = 0;
            ((MpvMotion *)h->unk314)->x = 0;
            ((MpvMotion *)h->unk314)->y = 0;
        } else {
            mc = ((MpvMbFunc *)h)[0xB5 + ((flags >> 2) & 3)];
            h->skipFunc = (void (*)(struct MpvHandle *))mc;
            if (h->unk34C != 0) {
                ((MpvMbFunc)h->unk2CC)(h);
            }
            mc(h);
            PIC_AT(h, s32, 0x350) = 0x400;
            PIC_AT(h, s32, 0x358) = 0x400;
            PIC_AT(h, s32, 0x354) = 0x400;
        }
        MB_CALLBACK(h);
        BR_LOAD(h);
        rem = pos & 7;
        used = BR_USED(h, pos - rem);
        if (h->ck.len - used <= 0x800) {
            SJ_REFILL(sj, h);
        }
        first = 0;
    }
    used = BR_USED(h, pos);
    fn_803CAEE4(&h->ck, used, &h->ck, &last);
    sj->vtbl->unget(sj, 0, &h->ck);
    sj->vtbl->put(sj, 1, &last);
    fn_803D841C(sj);
}
#pragma opt_loop_invariants reset

/* Decodes one motion vector component: the motion code (VLC tables lbl_805CA8FC for codes of
 * more than four leading zeros, lbl_805CA8F8 for the others; 0x7F marks no code), the residual of
 * r_size bits, the prediction and the wrap to the range; -1 for a bad code. */
#pragma opt_common_subs off
s32 fn_803D642C(MpvBits *br, MpvMotion *mv, s32 *out, s32 *pred) {
    s32 code;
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
        BR_SKIP((t >> 8) & 0xFF);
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
                t = mv->f - 1 - t;
                code <<= rsize;
                if (code > 0) {
                    code -= t;
                } else {
                    code += t;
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
#pragma opt_common_subs reset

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

/* The slice decoder of P pictures: skipped macroblocks (no vector, the DC predictors reset), the
 * macroblock type, the quantiser, the forward vector, the coded block pattern and the
 * macroblock's intra or motion-compensated decoding. */
#pragma opt_loop_invariants off
void fn_803D65F4(MpvHandle *h, SjObj *sj) {
    s32 pos;
    u32 cur;
    u32 next;
    u32 *ptr;
    u32 v;
    u32 t;
    s32 code;
    u32 inc;
    s32 old;
    s32 rem;
    s32 used;
    s32 first;
    s32 err;
    s32 err2;
    SjChunk rest;
    SjChunk last;

    first = 1;
    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
    BR_OPEN(h->ck.data);
    BR_SKIP(h->bitPos);
    for (;;) {
        BR_PEEK(v, 23);
        if (v == 0) {
            break;
        }
        MB_ADDR(11, lbl_805CA914, lbl_805CA910);
        if (inc == -2) {
            break;
        }
        if (!first && inc > 1) {
            ((MpvMbFunc)h->unk2C4)(h);
            fn_803D65DC((MpvMotion *)h->unk2F0);
            fn_803D65C8(h);
        }
        if (!(h->unk348 & 0x20)) {
            BR_PEEK(v, 5);
            t = ((s16 *)lbl_805CA904)[v];
            h->unk348 = t >> 8;
            BR_SKIP((u8)t);
        }
        if (h->unk348 & 0x10) {
            BR_GET(v, 5);
            h->quantScale = v;
        }
        if (h->unk348 & 0x8) {
            BR_SAVE(h);
            err = fn_803D642C((MpvBits *)h, (MpvMotion *)h->unk2F0, &((MpvMotion *)h->unk2F0)->x,
                              &((MpvMotion *)h->unk2F0)->unk10);
            err2 = fn_803D642C((MpvBits *)h, (MpvMotion *)h->unk2F0, &((MpvMotion *)h->unk2F0)->y,
                               &((MpvMotion *)h->unk2F0)->unk14);
            BR_LOAD(h);
            if (err | err2) {
                break;
            }
        } else {
            fn_803D65DC((MpvMotion *)h->unk2F0);
        }
        if (h->unk348 & 0x2) {
            BR_PEEK(v, 9);
            t = ((s16 *)lbl_805CA8F4)[v];
            h->unk34C = (t >> 4) << 20;
            BR_SKIP((u8)t);
        } else {
            h->unk34C = 0;
        }
        BR_SAVE(h);
        if (h->unk348 & 0x1) {
            ((MpvMbFunc)h->unk2C8)(h);
            ((MpvMbFunc)h->unk2D0)(h);
        } else {
            if (h->unk34C != 0) {
                ((MpvMbFunc)h->unk2CC)(h);
            }
            ((MpvMbFunc)h->unk2DC)(h);
            fn_803D65C8(h);
        }
        MB_CALLBACK(h);
        BR_LOAD(h);
        rem = pos & 7;
        used = BR_USED(h, pos - rem);
        if (h->ck.len - used <= 0x800) {
            SJ_REFILL(sj, h);
        }
        first = 0;
    }
    used = BR_USED(h, pos);
    fn_803CAEE4(&h->ck, used, &h->ck, &last);
    sj->vtbl->unget(sj, 0, &h->ck);
    sj->vtbl->put(sj, 1, &last);
    fn_803D841C(sj);
}
#pragma opt_loop_invariants reset

/* The slice decoder of I pictures: intra macroblocks, with the quantiser when the macroblock type
 * carries one. */
void fn_803D6BC8(MpvHandle *h, SjObj *sj) {
    u32 cur;
    s32 pos;
    u32 next;
    u32 *ptr;
    u32 v;
    u32 t;
    s32 code;
    u32 inc;
    s32 old;
    s32 rem;
    s32 used;
    SjChunk rest;
    SjChunk last;

    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
    BR_OPEN(h->ck.data);
    BR_SKIP(h->bitPos);
    for (;;) {
        BR_PEEK(v, 23);
        if (v == 0) {
            break;
        }
        MB_ADDR(12, lbl_805CA91C, lbl_805CA918);
        if (inc == -2) {
            break;
        }
        if (h->unk348 & 0x10) {
            BR_GET(v, 5);
            h->quantScale = v;
        }
        BR_SAVE(h);
        ((MpvMbFunc)h->unk2C8)(h);
        ((MpvMbFunc)h->unk2D0)(h);
        MB_CALLBACK(h);
        BR_LOAD(h);
        rem = pos & 7;
        used = BR_USED(h, pos - rem);
        if (h->ck.len - used <= 0x800) {
            SJ_REFILL(sj, h);
        }
    }
    used = BR_USED(h, pos);
    fn_803CAEE4(&h->ck, used, &h->ck, &last);
    sj->vtbl->unget(sj, 0, &h->ck);
    sj->vtbl->put(sj, 1, &last);
    fn_803D841C(sj);
}
