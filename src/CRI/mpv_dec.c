/* CRI MPV: picture decoding, 0x803D8570..0x803D9E30 (range c4, wave 45).
 * The sequence, group, picture and user-data headers (fn_803D8F08, fn_803D8D4C, fn_803D88B4,
 * fn_803D86FC with the "IDCPREC"/"STCCODE" user-data parser fn_803D8570), the decode of one
 * picture (fn_803D9580, and fn_803D94D0 for a picture in memory), the handle's user-data and
 * callback setters, and the table of macroblock decoders (lbl_805C8D60, filled by fn_803D9D34)
 * that the picture header selects from.  Its start is where the .rodata after mpv_ver.c begins
 * (the picture header's table of slice decoders, then the user-data keywords); its end is the
 * handle check fn_803D9E30, which mpv_lib.c expands into the functions after it.
 * .bss: the decoder table.
 * Built with cflags_cri_mpv.  Status: NonMatching.  Not written yet: the header decoders
 * fn_803D86FC, fn_803D88B4, fn_803D8D4C, fn_803D8F08 and the picture decode fn_803D9580.
 * fn_803D8570 is two rows off (GC/2.7 reassociates data + i + 4 as data + (i + 4)).  The decoder
 * table is five arrays addressed from one pooled base: fn_803D9D34 has retail's instructions,
 * but GC/2.7 lays them out in the order of first use (the last array first) until fn_803D88B4,
 * the first user in the file, is written. */
#include "CRI/c4.h"

int fn_803AC8DC(const char *a, const char *b, unsigned long n);
int atoi(const char *s);
s32 fn_803D7224(u8 *p);
void fn_803E51A0(void);
void fn_803E93D0(void);
void fn_803E0D08(void);
SjObj *fn_803C97D4(u8 *data, s32 len);
s32 fn_803D9580(MpvHn hn, SjObj *sj);
void *memset(void *dst, int c, unsigned long n);
void fn_803DEC08(void);
void fn_803DE58C(void);
void fn_803DF8FC(void);
void fn_803DF6CC(void);
void fn_803DF618(void);
void fn_803DF540(void);

/* The macroblock decoders, by picture type and macroblock kind (one pooled block of .bss,
 * lbl_805C8D60). */
void *lbl_805C8D60[10];
void *lbl_805C8D88[10];
void *lbl_805C8DB0[10];
void *lbl_805C8DD8[20];
void *lbl_805C8E28[10];

/* Reads the user data of a sequence: "IDCPREC" selects the IDCT's precision, "STCCODE" gives
 * three numbers; returns -1 when the first of them is 8. */
s32 fn_803D8570(MpvHandle *h, u8 *data, s32 len) {
    s32 ret;
    char *p;
    s32 i;

    ret = 0;
    for (i = 0; i < len - 4; i++) {
        p = (char *)(data + i) + 4;
        if (fn_803AC8DC(p, "IDCPREC", 7) == 0) {
            if (atoi(p + 0x10) == 0) {
                h->idctPrec = 0;
            } else {
                h->idctPrec = 3;
            }
        }
        if (fn_803AC8DC(p, "STCCODE", 7) == 0) {
            h->stcCode[0] = atoi(p + 0x10);
            h->stcCode[1] = atoi(p + 0x18);
            h->stcCode[2] = atoi(p + 0x20);
        }
        if (fn_803D7224((u8 *)p) != 0) {
            break;
        }
    }
    if (h->idctPrec == 0) {
        h->idctFunc = fn_803E51A0;
        h->unk1348 = lbl_805CA8F0;
        h->unk134C = lbl_805CA8EC;
    } else {
        h->idctFunc = fn_803E93D0;
        h->unk1348 = lbl_805CA8E8;
        h->unk134C = lbl_805CA8E4;
    }
    if (h->stcCode[0] == 8) {
        ret = -1;
    } else {
        if (h->idctPrec == 0) {
            h->idctFunc = fn_803E51A0;
        } else {
            h->idctFunc = fn_803E93D0;
        }
        h->unk133C = fn_803E0D08;
    }
    return ret;
}

/* Decodes a picture held in memory; *used receives the number of bytes consumed. */
s32 fn_803D94D0(MpvHn hn, SjChunk *ck, s32 *used) {
    s32 ret;
    SjObj *sj;

    sj = fn_803C97D4(ck->data, ck->len);
    if (sj == NULL) {
        return -1;
    }
    ret = fn_803D9580(hn, sj);
    *used = ck->len - sj->vtbl->count(sj, 1);
    sj->vtbl->destroy(sj);
    return ret;
}

/* Returns the user-data callback and its data. */
void fn_803D9CE0(MpvHandle *h, void **func, void **data) {
    if (func != NULL) {
        *func = h->usrFunc;
    }
    if (data != NULL) {
        *data = h->usrData;
    }
}

/* Sets the user-data callback. */
void fn_803D9D04(MpvHandle *h, void *func, void *obj) {
    h->usrFunc = func;
    h->usrObj = obj;
    h->usrData = NULL;
}

/* Sets callback slot idx. */
void fn_803D9D18(MpvHandle *h, s32 idx, void *func, void *obj, void *data) {
    MpvCallback *cb = &h->cb[idx];

    cb->func = func;
    cb->obj = obj;
    cb->data = data;
}

/* Fills the table of macroblock decoders. */
void fn_803D9D34(void) {
    memset(lbl_805C8E28, 0, sizeof(lbl_805C8E28));
    memset(lbl_805C8DD8, 0, sizeof(lbl_805C8DD8));
    memset(lbl_805C8DB0, 0, sizeof(lbl_805C8DB0));
    memset(lbl_805C8D88, 0, sizeof(lbl_805C8D88));
    memset(lbl_805C8D60, 0, sizeof(lbl_805C8D60));
    lbl_805C8E28[1] = fn_803DEC08;
    lbl_805C8E28[2] = fn_803DEC08;
    lbl_805C8E28[3] = fn_803DE58C;
    lbl_805C8DD8[1] = fn_803DF8FC;
    lbl_805C8DD8[2] = fn_803DF8FC;
    lbl_805C8DD8[3] = fn_803DF8FC;
    lbl_805C8DD8[4] = fn_803DF8FC;
    lbl_805C8DD8[11] = fn_803DF8FC;
    lbl_805C8DD8[12] = fn_803DF8FC;
    lbl_805C8DD8[13] = fn_803DF8FC;
    lbl_805C8DD8[14] = fn_803DF8FC;
    lbl_805C8DB0[2] = fn_803DF6CC;
    lbl_805C8DB0[3] = fn_803DF6CC;
    lbl_805C8D88[3] = fn_803DF618;
    lbl_805C8D60[3] = fn_803DF540;
}
