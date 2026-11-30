/* CRI MPV types used by agent c5's files (wave 45): CRI/mpv_optstub.c and CRI/mpv_coef.c.
 * Private to this share until the CRI headers are unified; layouts are only what these files
 * touch. */
#ifndef CRI_C5_H
#define CRI_C5_H

#include <dolphin/types.h>

/* The optional module's part of the picture state (four words). */
typedef struct MpvOptSub {
    s32 word0;
    s32 word1;
    s32 word2;
    s32 word3;
} MpvOptSub;

/* The block the MPV core keeps at +0xCC of its handle, as far as the stub module sees it. */
typedef struct MpvOptState {
    u8 core[0x34];
    MpvOptSub sub;
} MpvOptState;

/* The coefficient decoders' bit reader and tables (first argument of the CRI/mpv_coef.c
 * decoders). */
typedef struct MpvCoefCtx {
    u32 cur;       /* 0x00 current word, consumed bits shifted out */
    u32 next;      /* 0x04 the word after it */
    s32 bits;      /* 0x08 bits consumed of the current word */
    u32 *ptr;      /* 0x0C next word to load */
    u32 *vlc9;     /* 0x10 codes 0xxxxxxxx: run | level << 8 | length << 16; run 0x40 = escape */
    s16 *vlc11;    /* 0x14 11-bit codes: run | level << 8 */
    s16 *vlc13;    /* 0x18 */
    s16 *vlc14;    /* 0x1C */
    s16 *vlc15;    /* 0x20 */
    s16 *vlc16;    /* 0x24 */
    s16 *vlc17;    /* 0x28 */
    s8 *scan;      /* 0x2C scan order */
    s16 *dcmask;   /* 0x30 intra DC: mask clearing the size code's bits, by code length */
    float *scale;  /* 0x34 per-position output scale */
    u8 unk38[0x1E8 - 0x38];
    s32 ptype;     /* 0x1E8 picture type (4: DC only) */
} MpvCoefCtx;

/* One block being decoded (second argument). */
typedef struct MpvCoefBlk {
    s32 run;       /* 0x00 */
    s32 level;     /* 0x04 */
    s32 sign;      /* 0x08 */
    s32 len;       /* 0x0C code length */
    s32 first;     /* 0x10 position of the first coefficient */
    s32 pos;       /* 0x14 position of the last coefficient */
    s32 unk18;     /* 0x18 */
    float *out;    /* 0x1C 64 coefficients */
    u8 *qmat;      /* 0x20 quantiser matrix */
    s32 qscale;    /* 0x24 quantiser scale */
    s32 *dcpred;   /* 0x28 intra DC predictor */
    u8 *dcsize;    /* 0x2C intra DC size table: size << 4 | code length */
} MpvCoefBlk;

#endif
