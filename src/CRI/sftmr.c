/* CRI Sofdec, 0x804021BC..0x804026E8: 32/64-bit fixed-point helpers, the word copy and fill, the
 * time-base timer ("TMR_CH") and the paired-single quantiser (GQR2-GQR7) save and restore.
 *
 * File boundaries, from the binary: the SFH file before it (src/CRI/sfh.c) ends with its
 * Finish/Init pair (fn_80402058/fn_80402088, the "CRI SFH/GC Ver.1.19" banner and its 0x18-byte
 * .bss record 0x805DD6D0..0x805DD6E8); nothing here touches SFH's data, and the helpers are called
 * from all over SFD/MPV (fn_80402344 from about fifteen functions), so this is a file of its own.
 * Its .rodata is the one string "TMR_CH" (0x80518BF0, padded to 8), its .bss the timer channel,
 * the initialisation count and the 64-bit time-base frequency (0x805DD6E8..0x805DD6F8). The MWSFD
 * library starts at fn_804026E8 (its .data begins on an 8-byte boundary, 0x80569CF8, after SFH's
 * jump table). No string names the module; the file is named after its one string.
 *
 * The time base is read and the GQRs are moved with short asm statements inside ordinary C
 * functions (special registers C cannot reach), as the CRI rule allows.
 * C, built with cflags_cri_sf (GC/2.7 -O4,p, no automatic inlining, no small data, read-only strings). */
#include "CRI/c8.h"

Sint32 fn_803CC9D0(const char *name, Sint32 *value); /* reads a numeric setting by name */

/* The timer's channel (-1: none), its initialisation count and its time-base frequency. */
Sint32 lbl_805DD6E8;
volatile Sint32 lbl_805DD6EC;
Uint64 lbl_805DD6F0;

typedef struct {
    Sint32 reserved[2];
    Uint32 gqr[6]; /* GQR2..GQR7 */
} SfGqrSave;

/* Stands for a dead-stripped function of the timer: .bss objects come out in order of first use
 * in the file, and retail has the channel first, then the count, then the frequency. */
static void sftmr_Reset(void) {
    lbl_805DD6E8 = -1;
    lbl_805DD6EC = 0;
    lbl_805DD6F0 = 0;
}

/* Whether a/b <= c/d holds, compared as 64-bit cross products (b, d > 0). */
Sint32 fn_804021BC(Sint32 a, Sint32 b, Sint32 c, Sint32 d) {
    Sint32 size = sizeof(Sint64);
    if (size < 8) {
        for (;;) {
        }
    }
    return ((Sint64)a * d <= (Sint64)c * b) ? 1 : 0;
}

/* Copies n words: the remainder of n/16 first, then sixteen at a time. */
void fn_80402208(Uint32 *dst, Uint32 *src, Uint32 n) {
    Sint32 i, j;
    Uint32 a, b, c, d;
    for (i = (n & 0xF) + 1; --i != 0;) {
        *dst++ = *src++;
    }
    for (j = (n >> 4) + 1; --j != 0;) {
        a = src[0];
        b = src[1];
        c = src[2];
        d = src[3];
        dst[0] = a;
        dst[1] = b;
        dst[2] = c;
        dst[3] = d;
        a = src[4];
        b = src[5];
        c = src[6];
        d = src[7];
        dst[4] = a;
        dst[5] = b;
        dst[6] = c;
        dst[7] = d;
        a = src[8];
        b = src[9];
        c = src[10];
        d = src[11];
        dst[8] = a;
        dst[9] = b;
        dst[10] = c;
        dst[11] = d;
        a = src[12];
        b = src[13];
        c = src[14];
        d = src[15];
        src += 16;
        dst[12] = a;
        dst[13] = b;
        dst[14] = c;
        dst[15] = d;
        dst += 16;
    }
}

/* Fills n words with val, from the end. */
void fn_804022CC(Uint32 *dst, Uint32 val, Uint32 n) {
    Sint32 i;
    Uint32 *p = dst + n;
    for (i = (n & 0xF) + 1; --i != 0;) {
        *--p = val;
    }
    for (i = (n >> 4) + 1; --i != 0;) {
        p[-1] = val;
        p[-2] = val;
        p[-3] = val;
        p[-4] = val;
        p[-5] = val;
        p[-6] = val;
        p[-7] = val;
        p[-8] = val;
        p[-9] = val;
        p[-10] = val;
        p[-11] = val;
        p[-12] = val;
        p[-13] = val;
        p[-14] = val;
        p[-15] = val;
        *(p -= 16) = val;
    }
}

/* a * b / c through a 64-bit product; a zero divisor saturates with the sign of a * b. */
Sint32 fn_80402344(Sint32 a, Sint32 b, Sint32 c) {
    if (c == 0) {
        return ((a ^ b) >= 0) ? 0x7FFFFFFF : (Sint32)0x80000000;
    }
    return (Sint32)(((Sint64)a * b) / c);
}

/* a * b / c in 64 bits, rounded to nearest; a zero divisor saturates with the sign of a * b. */
Sint64 fn_804023A0(Sint64 a, Sint64 b, Sint64 c) {
    Sint32 sign;
    if (c == 0) {
        if ((a ^ b) >= 0) {
            return 0x7FFFFFFFFFFFFFFFLL;
        }
        return 0x8000000000000000LL;
    }
    sign = 1;
    if (a < 0) {
        a = -a;
        sign = -1;
    }
    if (b < 0) {
        b = -b;
        sign = -sign;
    }
    if (c < 0) {
        c = -c;
        sign = -sign;
    }
    a = (a * b + c / 2) / c;
    if (sign < 0) {
        a = -a;
    }
    return a;
}

/* The time-base frequency in ticks per second (1 when no timer channel is set). */
Uint64 fn_804024FC(void) {
    return lbl_805DD6F0;
}

/* Whether the timer is a dummy (frequency 0 or 1). */
Sint32 fn_80402510(void) {
    Uint64 freq = lbl_805DD6F0;
    if (freq == 1 || freq == 0) {
        return 1;
    }
    return 0;
}

/* The time base, read high-low-high until the high word is stable; 0 without a timer. */
Uint64 fn_80402558(void) {
    register Sint32 hi, lo, hi2;
    if (lbl_805DD6EC <= 0 || lbl_805DD6E8 == -1) {
        return 0;
    }
    do {
        asm { /* the time base registers */
            mftbu hi
            mftb lo
            mftbu hi2
        }
    } while (hi2 != hi);
    return ((Uint64)hi << 32) | (Uint32)lo;
}

void fn_8040259C(void) {
    lbl_805DD6EC--;
    lbl_805DD6EC;
    if (lbl_805DD6EC < 0) {
        lbl_805DD6EC = 0;
    }
}

/* Opens the timer on a channel; the "TMR_CH" setting overrides it. */
void fn_804025CC(Sint32 ch) {
    Sint32 value;
    if (fn_803CC9D0("TMR_CH", &value) == 0) {
        ch = value;
    }
    lbl_805DD6EC++;
    if (lbl_805DD6EC > 1 && lbl_805DD6E8 == ch) {
        return;
    }
    lbl_805DD6E8 = ch;
    if (ch == -1) {
        lbl_805DD6F0 = 1;
        return;
    }
    lbl_805DD6F0 = *(Uint32 *)0x800000F8 >> 2; /* the bus clock / 4 */
}

void fn_80402680(SfGqrSave *save) {
    register Uint32 g2 = save->gqr[0];
    register Uint32 g3 = save->gqr[1];
    register Uint32 g4 = save->gqr[2];
    register Uint32 g5 = save->gqr[3];
    register Uint32 g6 = save->gqr[4];
    register Uint32 g7 = save->gqr[5];
    asm { /* the graphics quantisation registers */
        mtspr GQR2, g2
        mtspr GQR3, g3
        mtspr GQR4, g4
        mtspr GQR5, g5
        mtspr GQR6, g6
        mtspr GQR7, g7
    }
}

void fn_804026B4(SfGqrSave *save) {
    register Uint32 g2, g3, g4, g5, g6, g7;
    asm { /* the graphics quantisation registers */
        mfspr g2, GQR2
        mfspr g3, GQR3
        mfspr g4, GQR4
        mfspr g5, GQR5
        mfspr g6, GQR6
        mfspr g7, GQR7
    }
    save->gqr[0] = g2;
    save->gqr[1] = g3;
    save->gqr[2] = g4;
    save->gqr[3] = g5;
    save->gqr[4] = g6;
    save->gqr[5] = g7;
}
