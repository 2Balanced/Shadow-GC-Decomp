/* CRI AXRNA Ver.1.06: ADX playback through the AX voices, with A-RAM transfers ("RNA" handles),
 * 0x803CDB70..0x803CF394 (23 functions), .rodata 0x80517B60..0x80517D58, .data
 * 0x80568F78..0x80568FF8, .bss 0x805C1CB8..0x805C3C50. The init (0x803CF300) reads the banner
 * through the pointer at 0x80517B8C, and an unreferenced {"OFF", "ON "} table sits at
 * 0x80517B90..0x80517BA0.
 *
 * File boundaries (wave 47): what was cut as one file 0x803CDAC4..0x803CF7C4 is three translation
 * units. Each addresses its .bss from its own pooled base (0x805C1BB0, 0x805C1CB8, 0x805C3C50: the
 * offsets are fixed at compile time, so no two can share a unit), the last one's .bss and .rodata
 * start 8-byte aligned after 4 bytes of padding (0x805C3C4C, 0x80517D54), and the one-line
 * functions across each boundary (fn_803CDB1C, fn_803CF394, fn_803CF3AC) are called out of line
 * where GC/2.7 expands them within a unit. The error and lock helpers are CRI/axrna_err.c, the
 * RNARES resources CRI/rnares.c.
 *
 * An RNA handle plays up to two channels: each channel's stream joint (SJ) is moved by DMA into a
 * 4096-sample ring in A-RAM (an RNARES resource), which an AX voice loops over; the server copies
 * new data and frees the ring space the voice has played. No string names a function, so they
 * keep their fn_ names.
 *
 * Written from the retail code. C, built with cflags_cri_adx (functions in definition order,
 * automatic inlining of functions defined earlier). The static helpers below are expanded
 * everywhere and dropped by the linker; their locals are what gives fn_803CDEC0 and fn_803CE600
 * retail's registers and frame. .bss: the zero-initialised counters come first, then a stand-in
 * that the linker drops puts the three arrays in retail's order.
 *
 * NonMatching (20/23 functions match; wave 51: fn_803CDEC0's two DMA wait loops read their flag
 * through a volatile lvalue, so the loop branches back to the load as retail's does):
 * - fn_803CEA60 (create): the three expanded pan setters (fn_803CDBA0 with -15/15/0). Retail
 *   folds MIN(pan, 15) but keeps the MAX(pan, -15) test and the pan in a saved register (for the
 *   0 pan even a branch-free select of two constants); GC/2.7 folds the whole setter. About 30
 *   spellings of the clamp and of the calls (helper inlines, nesting, locals, pragmas) fold too.
 * - fn_803CE78C (transfer switch off): retail keeps the wait loop's entry test k < 100000 with
 *   both values in registers (k = 0 hoisted out of the retry loop); GC/2.7 folds it. Inline
 *   helpers, a variable bound, while/do forms and every single and paired pragma leave it folded
 *   (opt_propagation off keeps it but changes the rest of the function).
 * - fn_803CDC54 (volume): register order only; retail colours the loop's strength-reduced pointer
 *   first (r31) and the clamped volume second; GC/2.7 makes the clamped volume a late copy and
 *   colours it first. The expanded per-voice loop below is the closest shape (6 rows).
 *   Wave 54 (C6): the counter as the caller's variable reached through a pointer parameter gets
 *   retail's r29 for it, but then the clamped volume (r31) and the walked pointer (r30) swap
 *   (8 rows; colsim: the volume numbered just above the counter, or the pointer above the
 *   volume); the volume as a caller local, by value or through a pointer, in either declaration
 *   order, and every parameter order leave it (probes/CRI_axrna_W54c6a.py).
 */
#include "CRI/c3.h"

/* A chunk of a stream joint. */
typedef struct AxrnaCk {
    char *data;
    int len;
} AxrnaCk;

typedef struct AxrnaSjIf AxrnaSjIf;
typedef struct AxrnaSjObj {
    AxrnaSjIf *vtbl;
} AxrnaSjObj, *AxrnaSj;

struct AxrnaSjIf {
    void *reserved0[3];
    void (*destroy)(AxrnaSj sj);                                  /* 0x0C */
    void *reserved10;
    void (*reset)(AxrnaSj sj);                                    /* 0x14 */
    void (*getChunk)(AxrnaSj sj, int id, int nbyte, AxrnaCk *ck); /* 0x18 */
    void (*ungetChunk)(AxrnaSj sj, int id, AxrnaCk *ck);          /* 0x1C */
    void (*putChunk)(AxrnaSj sj, int id, AxrnaCk *ck);            /* 0x20 */
    int (*getNumData)(AxrnaSj sj, int id);                        /* 0x24 */
};

/* An A-RAM DMA request (ARQRequest). */
typedef struct AxrnaArq {
    struct AxrnaArq *next;
    unsigned long owner;
    unsigned long type;
    unsigned long prio;
    unsigned long src;
    unsigned long dst;
    unsigned long len;
    void (*cb)(struct AxrnaArq *req);
} AxrnaArq;

typedef struct AxrnaHn {
    signed char used;       /* 0x00 */
    unsigned char stat;     /* 0x01: bit 0 transfer, bit 1 play */
    signed char nch;        /* 0x02: channels created */
    signed char nch_tr;     /* 0x03: channels transferred and played */
    int wpos;               /* 0x04: the ring's read position (-1 before the start) */
    void *vc[2];            /* 0x08: AX voices */
    AxrnaRes *res[2];       /* 0x10 */
    int adr[2];             /* 0x18 */
    int size;               /* 0x20 */
    int sfreq;              /* 0x24 */
    unsigned long owner[2]; /* 0x28: the DMA requests' owner word */
    AxrnaSj sji[2];         /* 0x30: the input stream joints */
    AxrnaSj sjo[2];         /* 0x38: the A-RAM rings */
    AxrnaCk ck_in[2];       /* 0x40 */
    AxrnaCk ck_out[2];      /* 0x50 */
    int dma_data[2];        /* 0x60 */
    int tr_data;            /* 0x68 */
    int total_data;         /* 0x6C */
    int dma_flash[2];       /* 0x70 */
    int tr_flash;           /* 0x78 */
    int total_flash;        /* 0x7C */
    int field_80;           /* 0x80 */
    int vol;                /* 0x84 */
    int pan[2];             /* 0x88 */
    int span;               /* 0x90 */
    int aux_a;              /* 0x94 */
    int aux_b;              /* 0x98 */
    int fader;              /* 0x9C */
    short out_mode;         /* 0xA0 */
    short src_set;          /* 0xA2 */
    int src_type;           /* 0xA4 */
    AxrnaArq arq[2];        /* 0xA8 */
    int lastpos;            /* 0xE8 */
} AxrnaHn;

/* AX's parameter-block address and sample-rate-converter records. */
typedef struct AxrnaAddr {
    unsigned short loop_flag, format;
    unsigned short loop_hi, loop_lo;
    unsigned short end_hi, end_lo;
    unsigned short cur_hi, cur_lo;
} AxrnaAddr;

typedef struct AxrnaSrc {
    unsigned short ratio_hi, ratio_lo;
    unsigned short frac;
    unsigned short last[4];
} AxrnaSrc;

#define AXRNA_MAX_HN 16
#define AXRNA_MAX_RES 32
#define AXRNA_RING 0x1000
#define MIN(a, b) ((a) < (b) ? (a) : (b))
#define MAX(a, b) ((a) > (b) ? (a) : (b))

/* The voice's current play address (its parameter block's currentAddressHi/Lo). */
#define AXRNA_VC_POS(vc) (*(int *)((char *)(vc) + 0x1B2))

void fn_803CAEE4(AxrnaCk *src, int len, AxrnaCk *head, AxrnaCk *rest); /* SJ: splits a chunk */
AxrnaSj fn_803CA96C(void *buf, int size, int x);                       /* SJMEM: create */
void DCFlushRange(void *p, unsigned long n);
void fn_803836F4(AxrnaArq *req, unsigned long owner, unsigned long type, unsigned long prio,
                 unsigned long src, unsigned long dst, unsigned long len,
                 void (*cb)(AxrnaArq *req));                           /* ARQPostRequest */
void *fn_80383C48(unsigned long prio, void (*cb)(void *vc), unsigned long user); /* AXAcquireVoice */
void AXFreeVoice(void *vc);
void fn_80386284(void *vc, int type);                                  /* AXSetVoiceSrcType */
void fn_80386348(void *vc, int state);                                 /* AXSetVoiceState */
void fn_803865F8(void *vc, AxrnaAddr *addr);                           /* AXSetVoiceAddr */
void fn_803867AC(void *vc, AxrnaSrc *src);                             /* AXSetVoiceSrc */
void fn_803894BC(void *vc, int mode, int input, int aux_a, int aux_b, int pan, int span,
                 int fader);                                           /* MIXInitChannel */
void fn_8038A338(void *vc);                                            /* MIXReleaseChannel */
void fn_8038A358(void *vc, int vol);                                   /* MIXSetInput */
void fn_8038A380(void *vc, int pan);                                   /* MIXSetPan */

// lbl_80517B60: axrna build
static const char lbl_80517B60[] = "\nAXRNA Ver.1.06 Build:Feb 28 2005 15:48:38\n";
// lbl_80517B8C: axrna build ptr
const char *const volatile lbl_80517B8C = lbl_80517B60;
// lbl_80517B98: axrna onoff
const char *const lbl_80517B98[] = {"OFF", "ON "};

// lbl_805C1CB8: axrna init cnt
static unsigned long lbl_805C1CB8 = 0;
// lbl_805C1CBC: axrna zero
static char *lbl_805C1CBC = 0;
// lbl_805C1CC0: axrna out mode
static int lbl_805C1CC0 = 0;
// lbl_805C1CC4: axrna unused
static int lbl_805C1CC4 = 0; /* used by no linked function */
// lbl_805C1CC8: axrna log idx
static int lbl_805C1CC8 = 0;
// lbl_805C1CCC: axrna log
static int lbl_805C1CCC[32];
// lbl_805C1D4C: axrna zero area
static char lbl_805C1D4C[0x1040];
// lbl_805C2D8C: axrna hn
static AxrnaHn lbl_805C2D8C[AXRNA_MAX_HN];

// lbl_80568F78: axrna src type
static int lbl_80568F78 = 1;
// lbl_80568F7C: axrna pan tbl
static int lbl_80568F7C[31] = {
    0x00, 0x04, 0x08, 0x0C, 0x10, 0x14, 0x18, 0x1C, 0x21, 0x25, 0x29, 0x2D, 0x31, 0x35, 0x39, 0x40,
    0x44, 0x48, 0x4C, 0x51, 0x55, 0x59, 0x5D, 0x62, 0x66, 0x6A, 0x6E, 0x73, 0x77, 0x7B, 0x7F,
};

void fn_803CDEC0(AxrnaHn *hn);
void fn_803CE2DC(AxrnaArq *req);
void fn_803CE210(AxrnaArq *req);
void fn_803CE3B8(AxrnaHn *hn);
void fn_803CF14C(void *vc);

/* Stand-in, not in the game (nothing calls it and the linker drops it). GC/2.7 lays .bss out with
 * the zero-initialised variables first and the others in the order they are first used; retail
 * has the three arrays in the order below, which the functions after it do not use them in. */
void axrna_bss_order(void) {
    lbl_805C1CCC[0] = 0;
    lbl_805C1D4C[0] = 0;
    lbl_805C2D8C[0].used = 0;
}

void fn_803CDB70(AxrnaHn *hn, short mode) {
    if (hn == 0) {
        return;
    }
    hn->out_mode = mode;
}

int fn_803CDB80(AxrnaHn *hn) {
    return 0;
}

int fn_803CDB88(AxrnaHn *hn) {
    return 0;
}

void fn_803CDB90(AxrnaHn *hn, int x) {
    if (hn == 0) {
        return;
    }
    hn->field_80 = x;
}

/* Pan of one channel, -15 (left) to 15 (right). */
void fn_803CDBA0(AxrnaHn *hn, int ch, int pan) {
    if (hn == 0) {
        return;
    }
    if (ch >= hn->nch) {
        return;
    }
    pan = MIN(pan, 15);
    pan = MAX(pan, -15);
    if (pan == hn->pan[ch]) {
        return;
    }
    hn->pan[ch] = pan;
    fn_803CDB50();
    if (hn->vc[ch] != 0) {
        fn_8038A380(hn->vc[ch], lbl_80568F7C[pan + 15]);
    }
    fn_803CDB30();
}

/* Sets the volume of every voice. */
static void axrna_vol_all(AxrnaHn *hn, int vol) {
    int i;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            fn_8038A358(hn->vc[i], vol);
        }
        fn_803CDB30();
    }
}

/* Volume in 0.1 dB, -999 to 0. */
void fn_803CDC54(AxrnaHn *hn, int vol) {
    if (hn == 0) {
        return;
    }
    vol = MIN(vol, 0);
    vol = MAX(vol, -999);
    if (vol == hn->vol) {
        return;
    }
    hn->vol = vol;
    axrna_vol_all(hn, vol);
}

static void axrna_set_src_type(AxrnaHn *hn, int type) {
    if (hn == 0) {
        return;
    }
    hn->src_type = type;
    hn->src_set = 1;
}

/* Sampling frequency. */
void fn_803CDD00(AxrnaHn *hn, int sfreq) {
    int i;
    unsigned long f;
    AxrnaSrc src;
    if (hn == 0) {
        return;
    }
    hn->sfreq = sfreq;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            if (hn->out_mode == 1) {
                if (sfreq == 32000 && hn->src_set == 0) {
                    axrna_set_src_type(hn, 0);
                }
                f = (sfreq * 1124 + 1124) / 1125;
                src.ratio_hi = f / 32000;
                src.ratio_lo = (f << 8) / 125;
            } else {
                src.ratio_hi = sfreq / 32000;
                src.ratio_lo = ((sfreq << 8) / 125) & 0xFFFF;
            }
            src.frac = 0;
            src.last[0] = 0;
            src.last[1] = 0;
            src.last[2] = 0;
            src.last[3] = 0;
            fn_80386284(hn->vc[i], hn->src_type);
            fn_803867AC(hn->vc[i], &src);
        }
        fn_803CDB30();
    }
}

void fn_803CDE54(AxrnaHn *hn, signed char nch) {
    if (hn == 0) {
        return;
    }
    hn->nch_tr = nch;
}

/* Server: runs every handle in use. */
void fn_803CDE64(void) {
    unsigned long i;
    for (i = 0; i < AXRNA_MAX_HN; i++) {
        if (lbl_805C2D8C[i].used == 1) {
            fn_803CDEC0(&lbl_805C2D8C[i]);
        }
    }
}

static int axrna_get_tr(AxrnaHn *hn) {
    if (hn == 0) {
        return -1;
    }
    return hn->stat & 1;
}

static int axrna_get_play(AxrnaHn *hn) {
    if (hn == 0) {
        return -1;
    }
    return (hn->stat >> 1) & 1;
}

/* Moves new data of every channel into its ring by DMA. */
static void axrna_trans_data(AxrnaHn *hn) {
    int i;
    int n;
    for (i = 0; i < hn->nch_tr; i++) {
        AxrnaCk ck_in, rest_in, ck_out, rest_out;
        if (hn->vc[i] == 0 || hn->dma_data[i] != 0) {
            continue;
        }
        hn->sjo[i]->vtbl->getChunk(hn->sjo[i], 0, 0x2000, &ck_out);
        hn->sji[i]->vtbl->getChunk(hn->sji[i], 1, ck_out.len, &ck_in);
        n = MIN(ck_in.len, ck_out.len) / 32 * 32;
        fn_803CAEE4(&ck_out, n, &ck_out, &rest_out);
        hn->sjo[i]->vtbl->ungetChunk(hn->sjo[i], 0, &rest_out);
        fn_803CAEE4(&ck_in, n, &ck_in, &rest_in);
        hn->sji[i]->vtbl->ungetChunk(hn->sji[i], 1, &rest_in);
        if (n == 0) {
            return;
        }
        if (ck_in.len != ck_out.len) {
            for (;;) {
            }
        }
        hn->ck_in[i] = ck_in;
        hn->ck_out[i] = ck_out;
        hn->tr_data = (unsigned long)n >> 1;
        DCFlushRange(hn->ck_in[i].data, hn->ck_in[i].len);
        hn->dma_data[i] = 1;
        fn_803836F4(&hn->arq[i], hn->owner[i], 0, 1, (unsigned long)ck_in.data,
                    (unsigned long)ck_out.data, n, fn_803CE2DC);
        while (*(volatile int *)&hn->dma_data[i] != 0) {
        }
    }
}

/* Fills the rings with silence (while playing without input). */
static void axrna_trans_flash(AxrnaHn *hn) {
    int i;
    int n;
    for (i = 0; i < hn->nch_tr; i++) {
        AxrnaCk ck, rest;
        if (hn->dma_flash[i] != 0) {
            continue;
        }
        hn->sjo[i]->vtbl->getChunk(hn->sjo[i], 0, 0x2000, &ck);
        n = ck.len / 32 * 32;
        fn_803CAEE4(&ck, n, &ck, &rest);
        hn->sjo[i]->vtbl->ungetChunk(hn->sjo[i], 0, &rest);
        if (n == 0) {
            return;
        }
        hn->ck_out[i] = ck;
        hn->tr_flash = (unsigned long)n >> 1;
        DCFlushRange(lbl_805C1CBC, 0x1000);
        hn->dma_flash[i] = 1;
        fn_803836F4(&hn->arq[i], hn->owner[i], 0, 1, (unsigned long)lbl_805C1CBC,
                    (unsigned long)ck.data, n, fn_803CE210);
        while (*(volatile int *)&hn->dma_flash[i] != 0) {
        }
    }
}

/* One handle's server step: updates the play position, then moves data into the rings (or, while
 * playing without input, fills the rings with silence). */
void fn_803CDEC0(AxrnaHn *hn) {
    if (hn == 0) {
        return;
    }
    if (axrna_get_play(hn) == 1) {
        fn_803CE3B8(hn);
    }
    if (axrna_get_tr(hn) == 1) {
        axrna_trans_data(hn);
    } else if (axrna_get_play(hn) == 1 && hn->total_flash < hn->size) {
        axrna_trans_flash(hn);
    }
}

/* DMA callback of the silence fill. */
void fn_803CE210(AxrnaArq *req) {
    int own = req->owner & 0x7FFFFFFF;
    AxrnaHn *hn = &lbl_805C2D8C[own / 2];
    int ch = own % 2;
    if (hn->dma_flash[ch] == 1) {
        hn->sjo[ch]->vtbl->putChunk(hn->sjo[ch], 1, &hn->ck_out[ch]);
        hn->dma_flash[ch] = 0;
        if (ch == hn->nch_tr - 1) {
            hn->total_flash += hn->tr_flash;
        }
    }
}

/* DMA callback of the data transfer. */
void fn_803CE2DC(AxrnaArq *req) {
    int own = req->owner & 0x7FFFFFFF;
    AxrnaHn *hn = &lbl_805C2D8C[own / 2];
    int ch = own % 2;
    if (hn->dma_data[ch] == 1) {
        hn->sji[ch]->vtbl->putChunk(hn->sji[ch], 0, &hn->ck_in[ch]);
        hn->sjo[ch]->vtbl->putChunk(hn->sjo[ch], 1, &hn->ck_out[ch]);
        hn->dma_data[ch] = 0;
        if (ch == hn->nch_tr - 1) {
            hn->total_data += hn->tr_data;
        }
    }
}

/* Frees the ring space the voice has played. */
void fn_803CE3B8(AxrnaHn *hn) {
    int i;
    int n;
    int wpos = hn->wpos;
    int pos;
    void *vc = hn->vc[hn->nch_tr - 1];
    AxrnaCk ck;
    int nb;
    if (vc == 0) {
        return;
    }
    pos = AXRNA_VC_POS(vc) - hn->adr[hn->nch_tr - 1];
    hn->lastpos = pos;
    lbl_805C1CCC[lbl_805C1CC8++] = pos;
    if (lbl_805C1CC8 == 32) {
        lbl_805C1CC8 = 0;
    }
    if (pos < 0 || pos > hn->size) {
        for (;;) {
        }
    }
    if (wpos == -1) {
        if (pos == 0) {
            n = 0;
        } else {
            hn->wpos = 0;
            wpos = 0;
        }
    }
    if (wpos != -1) {
        if (pos > wpos) {
            n = pos - wpos;
        } else {
            n = AXRNA_RING - (wpos - pos);
        }
    }
    n = n / 2048 * 2048;
    if (n <= 0) {
        return;
    }
    nb = n * 2;
    for (i = 0; i < hn->nch_tr; i++) {
        hn->sjo[i]->vtbl->getChunk(hn->sjo[i], 1, nb, &ck);
        hn->sjo[i]->vtbl->putChunk(hn->sjo[i], 0, &ck);
    }
    hn->wpos += n;
    if (hn->wpos >= AXRNA_RING) {
        hn->wpos -= AXRNA_RING;
    }
}

/* Samples waiting in the ring. */
int fn_803CE534(AxrnaHn *hn) {
    if (hn == 0) {
        return -1;
    }
    return (unsigned long)hn->sjo[hn->nch_tr - 1]->vtbl->getNumData(hn->sjo[hn->nch_tr - 1], 0) >> 1;
}

/* Free samples in the ring. */
int fn_803CE58C(AxrnaHn *hn) {
    int n;
    if (hn == 0) {
        return -1;
    }
    n = AXRNA_RING - ((unsigned long)hn->sjo[hn->nch_tr - 1]->vtbl->getNumData(hn->sjo[hn->nch_tr - 1], 0) >> 1) -
        hn->total_flash;
    if (n < 0) {
        n = 0;
    }
    return n;
}

/* Fills an AX address record: a loop over the ring, starting at ofs. */
static void axrna_set_addr(AxrnaAddr *addr, int top, int len, int ofs) {
    addr->loop_flag = 1;
    addr->format = 10;
    addr->loop_hi = top >> 16;
    addr->loop_lo = top;
    addr->end_hi = (top + len - 1) >> 16;
    addr->end_lo = top + len - 1;
    addr->cur_hi = (top + ofs) >> 16;
    addr->cur_lo = top + ofs;
}

/* Play switch. */
void fn_803CE600(AxrnaHn *hn, int sw) {
    int i;
    AxrnaAddr addr;
    if (hn == 0) {
        return;
    }
    if (sw == axrna_get_play(hn)) {
        return;
    }
    fn_803CDB50();
    if (sw == 1) {
        int ofs;
        if (hn->lastpos == 0 || hn->lastpos > 0x800) {
            ofs = 0;
        } else {
            ofs = 0x800;
        }
        for (i = 0; i < hn->nch_tr; i++) {
            if (hn->vc[i] == 0) {
                continue;
            }
            axrna_set_addr(&addr, hn->adr[i], hn->size, ofs);
            fn_803865F8(hn->vc[i], &addr);
            fn_80386348(hn->vc[i], 1);
        }
        hn->stat |= 2;
    } else if (sw == 0) {
        for (i = 0; i < hn->nch_tr; i++) {
            if (hn->vc[i] != 0) {
                fn_80386348(hn->vc[i], 0);
            }
        }
        hn->stat &= 1;
    } else {
        fn_803CDAC4("E1070309:Illegal parameter(sw).\n");
    }
    fn_803CDB30();
}

/* Busy wait. */
static void axrna_wait(int n) {
    int i;
    for (i = 0; i < n; i++) {
    }
}

/* Transfer switch: on resets the rings; off waits for the DMA requests in flight. */
void fn_803CE78C(AxrnaHn *hn, int sw) {
    int i;
    int j;
    if (hn == 0) {
        return;
    }
    if (sw == axrna_get_tr(hn)) {
        return;
    }
    if (sw == 1) {
        fn_803CDB50();
        for (i = 0; i < hn->nch_tr; i++) {
            hn->sjo[i]->vtbl->reset(hn->sjo[i]);
            memset(&hn->ck_in[i], 0, sizeof(AxrnaCk));
            memset(&hn->ck_out[i], 0, sizeof(AxrnaCk));
            memset(&hn->arq[i], 0, sizeof(AxrnaArq));
            hn->dma_data[i] = 0;
        }
        hn->tr_data = 0;
        hn->total_data = 0;
        hn->tr_flash = 0;
        hn->total_flash = 0;
        hn->wpos = -1;
        hn->lastpos = 0;
        hn->stat |= 1;
        fn_803CDB30();
    } else if (sw == 0) {
        for (i = 0; i < hn->nch_tr; i++) {
            for (j = 0; j < 200; j++) {
                if (hn->dma_data[i] == 0) {
                    break;
                }
                axrna_wait(100000);
            }
            if (j == 200) {
                fn_803CDAC4("E2071701:DMA transfer(data) to A-RAM did not finish.\n");
                return;
            }
            for (j = 0; j < 200; j++) {
                if (hn->dma_flash[i] == 0) {
                    break;
                }
                axrna_wait(100000);
            }
            if (j == 200) {
                fn_803CDAC4("E2071701:DMA transfer(flash) to A-RAM did not finish.\n");
                return;
            }
        }
        hn->stat &= 2;
    } else {
        fn_803CDAC4("E1070308:Illegal parameter(sw).\n");
    }
}

/* Destroy. */
void fn_803CE990(AxrnaHn *hn) {
    int i;
    if (hn == 0) {
        return;
    }
    fn_803CE600(hn, 0);
    fn_803CE78C(hn, 0);
    for (i = 0; i < hn->nch; i++) {
        if (hn->sjo[i] != 0) {
            hn->sjo[i]->vtbl->destroy(hn->sjo[i]);
        }
        if (hn->res[i] != 0) {
            fn_803CF3C4(hn->res[i]);
        }
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            fn_8038A338(hn->vc[i]);
            AXFreeVoice(hn->vc[i]);
        }
        fn_803CDB30();
    }
    memset(hn, 0, sizeof(AxrnaHn));
}

/* Create: one RNARES, A-RAM ring and AX voice per channel. */
AxrnaHn *fn_803CEA60(AxrnaSj *sj, int maxnch) {
    unsigned long i;
    unsigned long j;
    AxrnaHn *hn;
    if (maxnch <= 0) {
        fn_803CDAC4("E1070301:Illegal parameter(maxnch<=0).\n");
        return 0;
    }
    if (sj == 0) {
        fn_803CDAC4("E1070302:Illegal parameter(sj=null).\n");
        return 0;
    }
    for (i = 0; i < maxnch; i++) {
        if (sj[i] == 0) {
            fn_803CDAC4("E1070303:Illegal parameter(sj[]=null).\n");
            return 0;
        }
    }
    for (i = 0; i < AXRNA_MAX_HN; i++) {
        if (lbl_805C2D8C[i].used == 0) {
            break;
        }
    }
    if (i == AXRNA_MAX_HN) {
        fn_803CDAC4("E1070304:Not enough RNA handle.\n");
        return 0;
    }
    hn = &lbl_805C2D8C[i];
    hn->nch_tr = maxnch;
    hn->nch = maxnch;
    for (j = 0; j < hn->nch; j++) {
        hn->sji[j] = sj[j];
    }
    hn->vol = 0;
    hn->span = 0x7F;
    hn->aux_a = -999;
    hn->aux_b = -999;
    hn->fader = 0;
    for (j = 0; j < hn->nch; j++) {
        hn->owner[j] = (i * 2 + j) | 0x80000000;
        if ((hn->res[j] = fn_803CF3D8()) == 0) {
            fn_803CDAC4("E1070305:Can't create RNARES.\n");
            fn_803CE990(hn);
            return 0;
        }
        hn->adr[j] = fn_803CF3AC(hn->res[j]);
        hn->size = fn_803CF394(hn->res[j]);
        hn->sjo[j] = fn_803CA96C((void *)(hn->adr[j] * 2), hn->size * 2, 0);
        if (hn->sjo[j] == 0) {
            fn_803CDAC4("E1070306:Can't create SJ.\n");
            fn_803CE990(hn);
            return 0;
        }
        if ((hn->vc[j] = fn_80383C48(31, fn_803CF14C, 0)) == 0) {
            fn_803CDAC4("E1070307:Can't acquire voice(AX).\n");
            fn_803CE990(hn);
            return 0;
        }
        fn_803CDB50();
        if (hn->vc[j] != 0) {
            fn_803894BC(hn->vc[j], 3, hn->vol, hn->aux_a, hn->aux_b, 0x40, hn->span, hn->fader);
        }
        fn_803CDB30();
    }
    fn_803CDB70(hn, lbl_805C1CC0);
    axrna_set_src_type(hn, lbl_80568F78);
    hn->src_set = 0;
    fn_803CDD00(hn, 48000);
    fn_803CDB90(hn, 16);
    if (hn->nch == 2) {
        fn_803CDBA0(hn, 0, -15);
        fn_803CDBA0(hn, 1, 15);
    } else {
        fn_803CDBA0(hn, 0, 0);
    }
    hn->stat = 0;
    hn->used = 1;
    return hn;
}

/* AX voice drop callback: forgets the voice. */
void fn_803CF14C(void *vc) {
    int i;
    int j;
    for (i = 0; i < AXRNA_MAX_HN; i++) {
        for (j = 0; j < 2; j++) {
            if (vc == lbl_805C2D8C[i].vc[j]) {
                fn_8038A338(lbl_805C2D8C[i].vc[j]);
                lbl_805C2D8C[i].vc[j] = 0;
                return;
            }
        }
    }
}

/* Finish. */
void fn_803CF1E0(void) {
    int i;
    if (--lbl_805C1CB8 != 0) {
        return;
    }
    for (i = 0; i < AXRNA_MAX_HN; i++) {
        if (lbl_805C2D8C[i].used == 1) {
            fn_803CE990(&lbl_805C2D8C[i]);
        }
    }
    memset(lbl_805C2D8C, 0, sizeof(lbl_805C2D8C));
    fn_803CF4E0();
}

/* Init. */
void fn_803CF300(void) {
    lbl_80517B8C;
    if (lbl_805C1CB8 == 0) {
        fn_803CF64C();
        memset(lbl_805C2D8C, 0, sizeof(lbl_805C2D8C));
        lbl_805C1CBC = (char *)(((unsigned long)lbl_805C1D4C + 0x1F) & ~0x1F);
    }
    lbl_805C1CB8++;
}

void fn_803CF374(AxrnaErrFunc func, void *obj) {
    fn_803CDB1C(func, obj);
}
