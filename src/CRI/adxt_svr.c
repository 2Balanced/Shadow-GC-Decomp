/* CRI ADX: the ADXT file system server and seamless-loop entries, 0x803BD190-0x803BD688 (rodata
 * 0x80514F88-0x80515090, bss 0x805A8028-0x805A8478). The server runs the stream and file servers
 * in a fixed order (its state word says which one is running); fn_803BD238 passes a block of data
 * through the ADX encoder (adx_enc.c) between two memory stream joints; the adxt_* entries forward
 * to the seamless-loop object of a handle; the counter at the end is this file's init count.
 * The functions that carry their own name in an error message have it in symbols.txt.
 * With small data off GC/2.7 lays out uninitialised globals and creates string literals in the
 * order the code first uses them; retail's order (the "SetSeamlessLp" message last, two words
 * nothing reads) is that of a file whose dropped functions used them first. adxt_svr_order
 * stands for them: nothing calls it, so the linker drops it. */
#include "CRI/c1.h"

extern void *memcpy(void *dst, const void *src, u32 n);
extern void fn_803BC1F0(void);
extern void fn_803BC1F4(void);
extern void fn_803BC1F8(void);
extern void fn_803BC218(void);
extern void fn_803BF934(void);
extern void fn_803BF954(void);
extern void fn_803C55F0(void);
extern void fn_803BE134(void);
extern void fn_803BE0DC(void);
extern SJ fn_803CA96C(void *buf, s32 size, s32 f);
extern SJ fn_803C97D4(void *buf, s32 size);
extern void *fn_803BDAB8(s32 nch, SJ *sji, SJ sjo);
extern void fn_803BD900(void *enc, s32 a, s32 b, s32 c);
extern void fn_803BD928(void *enc);
extern void fn_803BD688(void);
extern void fn_803BD91C(void *enc);
extern void fn_803BDA2C(void *enc);
extern void fn_803C8228(void);
extern void fn_803BD09C(const char *msg);
extern void fn_803BD01C(const char *msg1, const char *msg2);
extern void fn_803C8464(void *sjsl);
extern s32 fn_803C81A4(void *sjsl);
extern void fn_803C80C4(void *sjsl, s32 sw);
extern void fn_803C2048(ADXT adxt);
extern void fn_803C2454(ADXT adxt, s32 v);
extern void fn_803C8140(void *sjsl, s32 n);
extern void fn_803C8350(void *sjsl);
extern void fn_803C0F30(ADXT adxt, s32 v);
extern s32 fn_803C84B8(void *sjsl, const char *fname, s32 a, s32 b, s32 c);

typedef struct AdxtEncReq {
    u8 pad00[0x14];
    SJ sj;        /* 0x14 */
} AdxtEncReq;

s32 lbl_805A8028;
u8 lbl_805A8030[0x40] __attribute__((aligned(8)));
u8 lbl_805A8070[0x400];
s32 lbl_805A8470;

static void adxt_svr_order(void) {
    lbl_805A8028 = 0;
    lbl_805A8030[0] = 0;
    lbl_805A8070[0] = 0;
    lbl_805A8470 = 0;
    fn_803BD09C("E02080849 adxt_ResetEntry: parameter error");
    fn_803BD09C("E02080854 adxt_GetNumFiles: parameter error");
    fn_803BD09C("E02080850 adxt_StartSeamless: parameter error");
    fn_803BD09C("E02080848 adxt_EntryFnameRange: parameter error");
    fn_803BD09C("E4063001:Can't entry file ");
    fn_803BD09C("E02080851 adxt_SetSeamlessLp: parameter error");
}

void fn_803BD190(void) {
    fn_803BC1F4();
    fn_803BC218();
    if (lbl_805A8028 != 0) {
        fn_803BC1F8();
    } else {
        lbl_805A8028 = 1;
        fn_803BC1F8();
        lbl_805A8028 = 3;
        fn_803BF934();
        lbl_805A8028 = 4;
        fn_803BF954();
        lbl_805A8028 = 5;
        fn_803C55F0();
        lbl_805A8028 = 6;
        fn_803BF954();
        lbl_805A8028 = 7;
        fn_803BF934();
        lbl_805A8028 = 0;
    }
    fn_803BC1F0();
}

void fn_803BD238(AdxtEncReq *req, s32 a, s32 b, s32 c) {
    SJ sji[2];
    SjChunk ck1;
    SjChunk ck0;
    SJ sjo;
    SJ insj;
    void *enc;

    fn_803BE134();
    sjo = fn_803CA96C(lbl_805A8070, 0x400, 0);
    sji[0] = fn_803C97D4(lbl_805A8030, 0x20);
    sji[1] = fn_803C97D4(lbl_805A8030 + 0x20, 0x20);
    insj = req->sj;
    enc = fn_803BDAB8(2, sji, sjo);
    fn_803BD900(enc, a, b, c);
    fn_803BD928(enc);
    fn_803BD688();
    sjo->vtbl->f18(sjo, 1, 0x400, &ck1);
    if (ck1.len == 0) {
        for (;;) {
        }
    }
    insj->vtbl->f18(insj, 0, ck1.len, &ck0);
    if (ck0.len < ck1.len) {
        for (;;) {
        }
    }
    memcpy(ck0.data, ck1.data, ck1.len);
    sjo->vtbl->f20(sjo, 0, &ck1);
    insj->vtbl->f20(insj, 1, &ck0);
    fn_803BD91C(enc);
    fn_803BDA2C(enc);
    sjo->vtbl->f0c(sjo);
    sji[1]->vtbl->f0c(sji[1]);
    sji[0]->vtbl->f0c(sji[0]);
    fn_803BE0DC();
}

void fn_803BD3E0(void) {
    fn_803BC1F4();
    fn_803C8228();
    fn_803BC1F0();
}

void adxt_ResetEntry(ADXT adxt) {
    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080849 adxt_ResetEntry: parameter error");
    } else if (adxt->stat == 0) {
        fn_803C8464(adxt->sjsl);
    }
    fn_803BC1F0();
}

s32 adxt_GetNumFiles(ADXT adxt) {
    s32 n;

    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080854 adxt_GetNumFiles: parameter error");
        n = -1;
    } else {
        n = fn_803C81A4(adxt->sjsl);
    }
    fn_803BC1F0();
    return n;
}

void adxt_SetSeamlessLp(ADXT adxt, s32 sw) {
    fn_803BC1F4();
    if (adxt == NULL) {
        fn_803BD09C("E02080851 adxt_SetSeamlessLp: parameter error");
    } else {
        fn_803C80C4(adxt->sjsl, sw);
    }
    fn_803BC1F0();
}

void adxt_StartSeamless(ADXT adxt) {
    void *sjsl;

    fn_803BC1F4();
    sjsl = adxt->sjsl;
    if (adxt == NULL) {
        fn_803BD09C("E02080850 adxt_StartSeamless: parameter error");
    } else {
        fn_803C2048(adxt);
        fn_803BC218();
        fn_803C2454(adxt, adxt->f10);
        adxt->sji->vtbl->f14(adxt->sji);
        adxt->f02 = 4;
        fn_803C8140(sjsl, adxt->f3e << 11);
        fn_803C8350(sjsl);
        fn_803C0F30(adxt, 1);
        fn_803BC1F8();
    }
    fn_803BC1F0();
}

void adxt_EntryFnameRange(ADXT adxt, const char *fname) {
    void *sjsl;

    fn_803BC1F4();
    sjsl = adxt->sjsl;
    if (adxt == NULL) {
        fn_803BD09C("E02080848 adxt_EntryFnameRange: parameter error");
    } else if (fn_803C84B8(sjsl, fname, 0, 0, 0xFFFFF) < 0) {
        fn_803BD01C("E4063001:Can't entry file ", fname);
    }
    fn_803BC1F0();
}

void fn_803BD658(void) {
    lbl_805A8470--;
}

void fn_803BD670(void) {
    lbl_805A8470++;
}
