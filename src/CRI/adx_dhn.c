/* CRI ADX: the decoder handles (0x803C3C54..0x803C40C8, wave 45, share c2).
 * A pool of sixteen 0x3C-byte handles that queue one ADPCM block decode (two kinds: the plain
 * one and the one that carries an extra history pair, the decoders of CRI/adx_adpcm.c), run it on
 * request and keep the result. The ADX stream decoder (0x803BA334 and the functions around it)
 * drives them. No strings, no data of its own: its .bss is the "a block ended" flag set when the
 * second decoder reports an odd result, and the pool.
 *
 * Boundary: the ADXT file before it (0x803C0A90.., strings from 0x805150D8, .bss up to
 * 0x805AB588) belongs to the previous share; ADXGC (CRI/adx_gc.c, .bss 0x805AB950) follows.
 * C, built with cflags_cri_adx (-O4,p, stmw/lmw, automatic inlining, no small data). */
#include "CRI/c2.h"

typedef struct {
    s32 used;       /* 0x00 */
    s32 id;         /* 0x04: index in the pool */
    s32 x08;        /* 0x08 */
    s32 state;      /* 0x0C: 0 idle, 1 started, 2 decoding, 3 done */
    s32 result;     /* 0x10 */
    s32 mode;       /* 0x14: 1 plain, 2 with the second history */
    s32 p18;        /* 0x18 */
    s32 p1c;        /* 0x1C */
    s32 p20;        /* 0x20 */
    s32 p24;        /* 0x24 */
    s16 hist0[2];   /* 0x28 */
    s16 hist1[2];   /* 0x2C */
    s16 k0;         /* 0x30: prediction coefficients */
    s16 k1;         /* 0x32 */
    s16 x34;        /* 0x34 */
    s16 x36;        /* 0x36 */
    s16 x38;        /* 0x38 */
} AdxDecHn;

s32 fn_803C502C(s32 a, s32 b, s32 c, s16 *hist, s32 k0, s32 k1, s16 *x34, s32 x36, s32 x38);
s32 fn_803C4A78(s32 a, s32 b, s32 c, s16 *hist0, s32 d, s16 *hist1, s32 k0, s32 k1, s16 *x34,
                s32 x36, s32 x38);
void fn_803BC8E4(s32 cutoff, s32 sfreq, s16 *k0, s16 *k1); /* the prediction coefficients */

s32 lbl_805AB588;
AdxDecHn lbl_805AB58C[16];

void fn_803C3C54(AdxDecHn *hn) {
    if (hn->state == 1) {
        hn->state = 2;
    }
    if (hn->state == 2) {
        if (hn->mode == 1) {
            hn->result = fn_803C502C(hn->p18, hn->p1c, hn->p20, hn->hist0, hn->k0, hn->k1, &hn->x34,
                                     hn->x36, hn->x38);
        } else {
            hn->result = fn_803C4A78(hn->p18, hn->p1c, hn->p20, hn->hist0, hn->p24, hn->hist1, hn->k0,
                                     hn->k1, &hn->x34, hn->x36, hn->x38);
            if (hn->result % 2 == 1) {
                lbl_805AB588 = 1;
            }
        }
        hn->state = 3;
    }
}

s32 fn_803C3D4C(AdxDecHn *hn) {
    return hn->result;
}

void fn_803C3D54(AdxDecHn *hn) {
    if (hn->state == 3) {
        hn->state = 0;
    }
}

void fn_803C3D6C(AdxDecHn *hn) {
    hn->state = 0;
    memset(hn->hist0, 0, 8);
}

void fn_803C3DA0(AdxDecHn *hn) {
    if (hn->state == 0) {
        hn->result = 0;
        hn->state = 1;
    }
}

s32 fn_803C3DC0(AdxDecHn *hn, s32 a, s32 b, s32 c, s32 d) {
    if (hn->state == 0) {
        hn->mode = 1;
        hn->p18 = a;
        hn->p1c = b;
        hn->p20 = c;
        hn->p24 = d;
        return 1;
    }
    return 0;
}

s32 fn_803C3DF4(AdxDecHn *hn, s32 a, s32 b, s32 c, s32 d) {
    if (hn->state == 0) {
        hn->mode = 2;
        hn->p18 = a;
        hn->p1c = b;
        hn->p20 = c;
        hn->p24 = d;
        return 1;
    }
    return 0;
}

s32 fn_803C3E28(AdxDecHn *hn, s32 a, s32 b, s32 c, s32 d) {
    if (hn->state == 0) {
        hn->mode = 1;
        hn->p18 = a;
        hn->p1c = b;
        hn->p20 = c;
        hn->p24 = d;
        return 1;
    }
    return 0;
}

s32 fn_803C3E5C(AdxDecHn *hn) {
    return hn->state;
}

void fn_803C3E64(AdxDecHn *hn) {
    if (hn != NULL) {
        hn->used = 0;
        memset(hn, 0, sizeof(AdxDecHn));
    }
}

void fn_803C3E9C(AdxDecHn *hn, s16 *a, s16 *b, s16 *c) {
    *a = hn->x34;
    *b = hn->x36;
    *c = hn->x38;
}

void fn_803C3EB8(AdxDecHn *hn, s32 a, s32 b, s32 c) {
    hn->x34 = a;
    hn->x36 = b;
    hn->x38 = c;
}

void fn_803C3EC8(AdxDecHn *hn, s16 *a, s16 *b) {
    a[0] = hn->hist0[0];
    b[0] = hn->hist0[1];
    a[1] = hn->hist1[0];
    b[1] = hn->hist1[1];
}

void fn_803C3EEC(AdxDecHn *hn, s16 *a, s16 *b) {
    hn->hist0[0] = a[0];
    hn->hist0[1] = b[0];
    hn->hist1[0] = a[1];
    hn->hist1[1] = b[1];
}

void fn_803C3F10(AdxDecHn *hn, s32 sfreq, s32 cutoff) {
    fn_803BC8E4(cutoff, sfreq, &hn->k0, &hn->k1);
}

/* Takes a free handle; the default coefficients are those of a 500 Hz cut-off at 44100 Hz. */
AdxDecHn *fn_803C3F40(void) {
    s32 i;
    AdxDecHn *hn;

    for (i = 0; i < 16; i++) {
        if (lbl_805AB58C[i].used == 0) {
            break;
        }
    }
    if (i == 16) {
        return NULL;
    }
    hn = &lbl_805AB58C[i];
    memset(hn, 0, sizeof(AdxDecHn));
    hn->used = 1;
    hn->id = i;
    hn->x08 = 0;
    hn->state = 0;
    fn_803C3F10(hn, 44100, 500);
    memset(hn->hist0, 0, 8);
    return hn;
}

void fn_803C4098(void) {
    memset(lbl_805AB58C, 0, sizeof(lbl_805AB58C));
}
