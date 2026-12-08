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
 * Matching (23/23; links in wave 58). Wave 51: fn_803CDEC0's two DMA wait loops read their flag
 * through a volatile lvalue, so the loop branches back to the load as retail's does. The error
 * strings keep CRI's spelling "Illigal".
 * Matched in wave 58 (C4): fn_803CEA60 (create), whose three expanded pan setters (fn_803CDBA0
 *   with -15/15/0) fold MIN(pan, 15) but keep the MAX test on the clamped value in a register,
 *   with literal arms (for the 0 pan the branch-free select of two constants). GC/2.7's optimizer
 *   does not fold a comparison of long values (CRI's Sint32 is signed long; `long a = 0x80;
 *   if (a != 0x80)` keeps its compare, which is what sfd_mpv's fn_803F82D4 shows), but it does
 *   propagate a long constant into a conditional's arms. With the pan parameter left unmodified
 *   the inliner puts the literal in its place and the frontend folds the MIN of two literals;
 *   the MAX then compares the long local. Every int form folds both halves (waves 51-57 tried
 *   about 60: in place, locals, nesting, if forms, s8/s16/unsigned, helper and wrapper inlines,
 *   pragmas, optimization levels, inline modes, GC/1.3.2-3.0a; probes/CRI_axrna_W56c6h..i.py,
 *   W57c4e.py); the long forms are in probes/CRI_axrna_W58c4d.py. fn_803CDB70's mode is an int:
 *   the expanded copy here has no extsh (the out-of-line one matches either way).
 * Matched in wave 57 (C4): fn_803CE78C (transfer switch). The last row (li r8,0; li r9,0 in
 *   the first retry where GC/2.7 gave li r8,0; mr r9,r8) is GC/2.7's pcode CSE, which turns a
 *   repeated `li 0` into a copy only when the earlier register is a compiler temporary (an
 *   inline's local or a later web), never a declared local. The first retry's counter and the
 *   busy waits' counter are therefore the caller's declared locals, reached through pointers
 *   (see axrna_tr_off; probes/CRI_axrna_W57c4a..d.py). Wave 56 (C6) had closed 6 rows: under
 *   opt_propagation off round the function (only the caller's pragma state counts for what it
 *   expands) the wait loop keeps its entry test k < 100000 and the reset loop's three strides
 *   are walked pointers written out.
 * Matched in wave 55 (C6): fn_803CDC54 (volume), whose registers needed the walked pointer
 *   numbered above the volume and the counter below it: the counter is the caller's variable
 *   reached through a pointer and the handle is walked as the helper's own local (see
 *   axrna_vol_all; probes/CRI_axrna_W55c6a..b.py).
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
const char *const volatile axrna_build_ptr = lbl_80517B60;
const char *const axrna_onoff[] = {"OFF", "ON "};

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

void fn_803CDB70(AxrnaHn *hn, int mode) {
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

/* Pan of one channel, -15 (left) to 15 (right). The parameters and the clamped pan are long (CRI's
 * Sint32), and the clamp goes to a local, leaving the parameter unmodified: where fn_803CEA60
 * expands this with a literal pan, the inliner puts the literal in place of the parameter and the
 * frontend folds the MIN, but GC/2.7's optimizer does not fold a comparison of long values, so the
 * MAX keeps its test on the clamped value in a register while its arms become literals (wave 58). */
void fn_803CDBA0(AxrnaHn *hn, long ch, long pan) {
    long p;
    if (hn == 0) {
        return;
    }
    if (ch >= hn->nch) {
        return;
    }
    p = MIN(pan, 15);
    p = MAX(p, -15);
    if (p == hn->pan[ch]) {
        return;
    }
    hn->pan[ch] = p;
    fn_803CDB50();
    if (hn->vc[ch] != 0) {
        fn_8038A380(hn->vc[ch], lbl_80568F7C[p + 15]);
    }
    fn_803CDB30();
}

/* Sets the volume of every voice. The counter is the caller's variable (numbered with its locals,
 * below the volume) and the handle itself is walked as this function's local (numbered above it),
 * reading vc[0] at +8 and stepped ahead of the counter: retail's r31/r30/r29 for walker, volume and
 * counter (wave 55). */
static void axrna_vol_all(AxrnaHn *hn, int vol, int *pi) {
    AxrnaHn *h = hn;
    for (*pi = 0; *pi < hn->nch; h = (AxrnaHn *)((char *)h + 4), (*pi)++) {
        fn_803CDB50();
        if (h->vc[0] != 0) {
            fn_8038A358(h->vc[0], vol);
        }
        fn_803CDB30();
    }
}

/* Volume in 0.1 dB, -999 to 0. */
void fn_803CDC54(AxrnaHn *hn, int vol) {
    int i;
    if (hn == 0) {
        return;
    }
    vol = MIN(vol, 0);
    vol = MAX(vol, -999);
    if (vol == hn->vol) {
        return;
    }
    hn->vol = vol;
    axrna_vol_all(hn, vol, &i);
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
        fn_803CDAC4("E1070309:Illigal parameter(sw).\n");
    }
    fn_803CDB30();
}

/* Transfer switch off: waits for the DMA requests in flight, each retry after a busy wait of
 * 100000 steps. The first retry's counter (*pj) and the busy waits' counter (*pk) are the caller's
 * declared locals, the second retry's counter (m) this function's: GC/2.7's pcode CSE (wave 52)
 * turns the hoisted `li 0` of a wait's counter into a copy of the retry counter's zero only when
 * that counter is a compiler temporary (an inline's local or a later web), which retail does in
 * the second retry (li r8,0; mr r9,r8) and not in the first (li r8,0; li r9,0). Declared in the
 * caller, j is numbered above k and coloured first (r8, k r9); m, an inline local, is numbered
 * above k's later web and coloured before it (wave 57). */
static inline void axrna_tr_off(AxrnaHn *hn, int *pj, int *pk) {
    int m;
    int i;
    int n;
    AxrnaHn *h;
    h = hn;
    n = hn->nch_tr;
    for (i = 0; i < n; i++) {
        for (*pj = 0; *pj < 200; (*pj)++) {
            if (h->dma_data[0] == 0) {
                break;
            }
            for (*pk = 0; *pk < 100000; (*pk)++) {
            }
        }
        if (*pj == 200) {
            fn_803CDAC4("E2071701:DMA transfer(data) to A-RAM did not finish.\n");
            return;
        }
        for (m = 0; m < 200; m++) {
            if (h->dma_flash[0] == 0) {
                break;
            }
            for (*pk = 0; *pk < 100000; (*pk)++) {
            }
        }
        if (m == 200) {
            fn_803CDAC4("E2071701:DMA transfer(flash) to A-RAM did not finish.\n");
            return;
        }
        h = (AxrnaHn *)((char *)h + 4);
    }
    hn->stat &= 2;
}

/* Transfer switch: on resets the rings; off waits for the DMA requests in flight. */
#pragma opt_propagation off
void fn_803CE78C(AxrnaHn *hn, int sw) {
    AxrnaHn *h4;
    AxrnaHn *h8;
    AxrnaHn *h32;
    int i;
    int j;
    int k;
    if (hn == 0) {
        return;
    }
    if (sw == axrna_get_tr(hn)) {
        return;
    }
    if (sw == 1) {
        fn_803CDB50();
        h4 = hn;
        h8 = hn;
        h32 = hn;
        for (i = 0; i < hn->nch_tr; i++) {
            h4->sjo[0]->vtbl->reset(h4->sjo[0]);
            memset(&h8->ck_in[0], 0, sizeof(AxrnaCk));
            memset(&h8->ck_out[0], 0, sizeof(AxrnaCk));
            memset(&h32->arq[0], 0, sizeof(AxrnaArq));
            h4->dma_data[0] = 0;
            h4 = (AxrnaHn *)((char *)h4 + 4);
            h8 = (AxrnaHn *)((char *)h8 + 8);
            h32 = (AxrnaHn *)((char *)h32 + 32);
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
        axrna_tr_off(hn, &j, &k);
    } else {
        fn_803CDAC4("E1070308:Illigal parameter(sw).\n");
    }
}
#pragma opt_propagation reset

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
        fn_803CDAC4("E1070301:Illigal parameter(maxnch<=0).\n");
        return 0;
    }
    if (sj == 0) {
        fn_803CDAC4("E1070302:Illigal parameter(sj=null).\n");
        return 0;
    }
    for (i = 0; i < maxnch; i++) {
        if (sj[i] == 0) {
            fn_803CDAC4("E1070303:Illigal parameter(sj[]=null).\n");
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
    axrna_build_ptr;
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
