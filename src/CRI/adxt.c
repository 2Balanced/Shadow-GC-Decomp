/* CRI ADX: the ADXT API, 0x803C0A90-0x803C3C54 (rodata 0x805150D8-0x80515950, data
 * 0x80568C58-0x80568C60, bss 0x805AB520-0x805AB588): handle create/destroy, start (file, AFS,
 * stream joint, seamless), stop, the per-handle server and the stream state machine, the
 * output volume/pan/balance, error codes, the decode-info and trap callbacks. Every entry takes
 * the ADX lock pair and reports a NULL handle as "E0208xxxx adxt_<Name>: parameter error". The file
 * starts in share c1 and ends in share c2's range. Functions keep their fn_ symbols.
 * NonMatching: most functions are not written yet; fn_803C1380 is 7 rows off (retail gives the
 * handle loop's counter r31 and the table pointer r30; the index form swaps them, the pointer
 * form copies the address through r0). Nothing here is expanded inline into its
 * callers (fn_803C3278 calls the empty fn_803C116C defined before it), unlike the rest of the
 * library. */
#include "CRI/c1.h"

extern void fn_803BC1F0(void);
extern void fn_803BC1F4(void);
extern void fn_803BC1F8(void);
extern void fn_803BC218(void);
extern void fn_803BD09C(const char *msg);
extern void fn_803B6764(void);
extern void fn_803C4914(void);
extern s32 fn_803B6524(void *sjd);
extern s32 fn_803B64B4(void *sjd, s32 ch);
extern s32 fn_803B66B4(void *sjd);
extern void fn_803C48B4(void *rna, s32 vol);
extern void fn_803C4894(void *rna, s32 ch, s32 pan);

extern AdxtObj lbl_805A5868[16];
extern s32 lbl_805A585C;

s32 lbl_805AB520;
s32 lbl_805AB524;
s32 lbl_805AB528;
s32 lbl_805AB52C;

void fn_803C3240(ADXT adxt);

void fn_803C12D0(ADXT adxt) {
    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080844 adxt_ClearErrCode: parameter error");
    } else {
        adxt->errcode = 0;
        adxt->f64 = 0;
        adxt->f68 = 0;
        adxt->f6a = 0;
    }
    fn_803BC1F0();
}

s32 fn_803C132C(ADXT adxt) {
    s32 code;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080843 adxt_GetErrCode: parameter error");
        code = -1;
    } else {
        code = adxt->errcode;
    }
    fn_803BC1F0();
    return code;
}

void fn_803C1380(void) {
    s32 i;

    fn_803BC1F4();
    fn_803BC218();
    if (lbl_805AB524 != 0) {
        fn_803BC1F8();
    } else {
        lbl_805AB524 = 1;
        fn_803BC1F8();
        fn_803B6764();
        lbl_805AB524 = 2;
        for (i = 0; i < 16; i++) {
            if (lbl_805A5868[i].used == 1) {
                fn_803C3240(&lbl_805A5868[i]);
            }
        }
        lbl_805AB524 = 3;
        fn_803C4914();
        lbl_805AB524 = 0;
    }
    fn_803BC1F0();
}

void fn_803C1438(ADXT adxt, u8 v) {
    fn_803BC1F4();
    adxt->f6d = v;
    fn_803BC1F0();
}

void fn_803C1478(ADXT adxt, s32 freq) {
    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080840 adxt_SetSvrFreq: parameter error");
    } else {
        adxt->svrfreq = freq;
        lbl_805AB52C = freq;
    }
    fn_803BC1F0();
}

void fn_803C14D8(s32 freq) {
    fn_803BC1F4();
    lbl_805AB528 = freq;
    lbl_805AB52C = freq;
    fn_803BC1F0();
}

s32 fn_803C1518(ADXT adxt) {
    s32 vol;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080824 adxt_GetOutVol: parameter error");
        vol = 0;
    } else {
        vol = adxt->outvol;
    }
    fn_803BC1F0();
    return vol;
}

void fn_803C156C(ADXT adxt, s32 vol) {
    s32 dvol;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080823 adxt_SetOutVol: parameter error");
    } else {
        adxt->outvol = vol;
        if (adxt->fa9 == 1) {
            dvol = (s16)fn_803B6524(adxt->sjd);
        } else {
            dvol = 0;
        }
        fn_803C48B4(adxt->rna, adxt->outvol + dvol);
    }
    fn_803BC1F0();
}

s32 fn_803C15F4(ADXT adxt, s32 ch) {
    s32 pan;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080826 adxt_GetOutPan: parameter error");
        pan = 0;
    } else {
        pan = adxt->outpan[ch];
    }
    fn_803BC1F0();
    return pan;
}

void fn_803C165C(ADXT adxt, s32 ch, s32 pan) {
    s32 dpan;
    s32 p;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080825 adxt_SetOutPan: parameter error");
    } else {
        if (adxt->fa9 == 1) {
            dpan = fn_803B64B4(adxt->sjd, ch);
            dpan = (s16)dpan;
            if (dpan == -0x80) {
                dpan = 0;
            }
        } else {
            dpan = 0;
        }
        if (lbl_805A585C == 0) {
            if (pan == -0x80) {
                if (fn_803B66B4(adxt->sjd) == 2) {
                    p = 15;
                    if (ch == 0) {
                        p = -15;
                    }
                } else {
                    p = 0;
                }
                p += dpan;
            } else {
                p = pan + dpan;
            }
        } else {
            p = 0;
        }
        adxt->outpan[ch] = pan;
        if (ch < adxt->nch) {
            fn_803C4894(adxt->rna, ch, p);
        } else {
            fn_803BD09C("E8101208 adxt_SetOutPan: parameter error");
        }
    }
    fn_803BC1F0();
}
