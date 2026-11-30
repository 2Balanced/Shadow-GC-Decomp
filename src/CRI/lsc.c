/* CRI LSC: the loading stream controller's server (0x803C8958..0x803C8D94, wave 45, share c2).
 * Its .rodata starts with the banner "LSC/GC Ver.2.22" (0x80517090, 8-aligned after the API
 * file's messages) and holds the server's two messages, the second naming LSC_ExecServer. The
 * instance pool (32 controllers, 0x805B65B4) and its open count are this file's .bss. LSC_Finish
 * and LSC_Init are not named by the binary and keep their fn_ names; whether LSC_Finish (no
 * strings) ends the API file instead cannot be told from the layout.
 * The server moves the current stream through queued -> reading -> done: it opens the next file on
 * the ADX stream (checking the name against the checksum taken when it was queued), polls the
 * stream's state, and when a file is done hands its parameters to the stop callback.
 * C, built with cflags_cri_adx. */
#include "CRI/c2.h"

void fn_803C7F90(const char *fmt, ...); /* LSC: reports an error */
void fn_803C8050(LscErrFunc func, void *obj);
void fn_803C8084(void *state);          /* LSC: unlock */
void fn_803C80A4(void *state);          /* LSC: lock */
void fn_803C8100(void);                 /* LSC: calls the stop callback */
void fn_803C84B8(Lsc *lsc, char *fname, s32 ofs, s32 x10, s32 x14);
void fn_803C86F4(Lsc *lsc);             /* LSC: destroys a controller */
void fn_803C0018(void *stm);            /* ADX stream: stop */
void fn_803C00DC(void *stm);
void fn_803C01D4(void *stm);
s32 fn_803C0258(void *stm);
void fn_803C0274(void *stm, s32 x);
s32 fn_803C0294(void *stm);             /* ADX stream: state */
void fn_803C03E4(void *stm);
void fn_803C04E8(void *stm, char *fname, s32 ofs, s32 x10, s32 x14);
void fn_803BFFF0(void *stm, s32 x);
void fn_803BF924(void *stm, s32 a, s32 b);

static const char lbl_80517090[] = "\nLSC/GC Ver.2.22 Build:Feb 28 2005 15:48:30\n";
/* The banner pointer is followed by a word of zero that nothing reads; retail links it, so it is
 * kept here as the second element of the pointer's object. */
const char *const volatile lbl_805170C0[2] = {lbl_80517090};

s32 lbl_805B65B0 = 0;
Lsc lbl_805B65B4[32];

void fn_803C8958(void) {
    u8 state[8];
    s32 i;

    fn_803C80A4(state);
    if (--lbl_805B65B0 == 0) {
        for (i = 0; i < 32; i++) {
            if (lbl_805B65B4[i].used == 1) {
                fn_803C86F4(&lbl_805B65B4[i]);
            }
        }
        memset(lbl_805B65B4, 0, sizeof(lbl_805B65B4));
        fn_803C8050(NULL, NULL);
    }
    fn_803C8084(state);
}

void fn_803C89FC(void) {
    u8 state[8];

    lbl_805170C0[0];
    fn_803C80A4(state);
    if (lbl_805B65B0 == 0) {
        memset(lbl_805B65B4, 0, sizeof(lbl_805B65B4));
        fn_803C8050(NULL, NULL);
    }
    lbl_805B65B0++;
    fn_803C8084(state);
}

/* The current stream is being read: follow the ADX stream's state. */
static inline void lsc_ExecRead(Lsc *lsc) {
    LscStm *stm;

    if (lsc->stms[lsc->ridx].stat == 1) {
        if (lsc->stm == NULL) {
            fn_803C7F90("E0007: lsc->fp=NULL\n");
            return;
        }
        stm = &lsc->stms[lsc->ridx];
        switch (fn_803C0294(lsc->stm)) {
        case 4:
            lsc->stat = 3;
            break;
        case 2:
            stm->nread = fn_803C0258(lsc->stm);
            break;
        case 3:
            stm->nread = lsc->x2C;
            stm->stat = 2;
            break;
        }
    }
}

/* The current stream is done: drop it and report it. */
static inline void lsc_ExecDone(Lsc *lsc) {
    LscStm *stm;
    char *fname;
    s32 ofs;
    s32 x10;
    s32 x14;

    if (lsc->stms[lsc->ridx].stat == 2) {
        fname = NULL;
        ofs = 0;
        x10 = 0;
        x14 = 0;
        if (lsc->stm == NULL) {
            return;
        }
        if (lsc->cbflag == 1) {
            stm = &lsc->stms[lsc->ridx];
            fname = stm->fname;
            ofs = stm->ofs;
            x10 = stm->x10;
            x14 = stm->x14;
        }
        lsc->nstm--;
        lsc->ridx = (lsc->ridx + 1) % 16;
        if (lsc->nstm <= 0) {
            fn_803C8100();
            lsc->stat = 1;
        }
        if (lsc->cbflag == 1) {
            fn_803C84B8(lsc, fname, ofs, x10, x14);
        }
    }
}

/* The current stream is queued: open its file. */
static inline void lsc_ExecStart(Lsc *lsc) {
    LscStm *stm;
    char *fname;
    u32 sum;
    u32 len;
    u32 i;

    if (lsc->stms[lsc->ridx].stat != 0) {
        return;
    }
    stm = &lsc->stms[lsc->ridx];
    if (lsc->nstm > 0) {
        fn_803C00DC(lsc->stm);
        fn_803C03E4(lsc->stm);
        fname = stm->fname;
        len = strlen(fname);
        sum = 0;
        for (i = 0; i < len; i++) {
            sum += (u8)fname[i];
        }
        if (sum != stm->sum) {
            fn_803C7F90("E0013: '%s' is different from entry file name.(LSC_ExecServer)\n", stm->fname);
            return;
        }
        fn_803C04E8(lsc->stm, stm->fname, stm->ofs, stm->x10, stm->x14);
        fn_803BFFF0(lsc->stm, stm->x14);
        lsc->x2C = stm->x14;
        stm->nread = 0;
        lsc->reading = 0;
        if (!lsc->reading) {
            fn_803BF924(lsc->stm, lsc->minval, lsc->bufsize);
            fn_803C0274(lsc->stm, 0);
            fn_803C01D4(lsc->stm);
            lsc->reading = 1;
        }
        stm->stat = 1;
    }
}

void LSC_ExecServer(Lsc *lsc) {
    if (lsc->pause == 1) {
        return;
    }
    if (lsc->stat != 2) {
        return;
    }
    if (lsc->nstm <= 0) {
        return;
    }
    lsc_ExecRead(lsc);
    lsc_ExecDone(lsc);
    lsc_ExecStart(lsc);
}
