/* CRI MWSFD (the Sofdec player library), 0x8040300C..0x80403520: the library's thin layer over the
 * other CRI modules: the SFD volume calls, the vsync wait, the SJ and ADX stream calls, the server
 * manager (SVM) registrations, and the error report (mwPly messages are printed into a 0x100-byte
 * buffer and handed to the error callback, fn_803CBADC).
 *
 * File boundaries: the frame file before it (mwsffrm.c) ends with mwPlyGetCurFrm, the last user of
 * its string pool; the SFX file after it (mwsfsfx.c) starts with the first function of the pool at
 * 0x80518EC0. This file has no strings of its own; its .bss is the message buffer and the four
 * server ids that follow it (0x805DD6F8..0x805DD808), which only these functions touch. Where the
 * file starts the binary does not say for certain: the first two functions take the player handle
 * as mwsffrm.c's do, but use nothing of that file.
 *
 * C, built with cflags_cri_sf (GC/2.7 -O4,p, no automatic inlining, no small data, read-only strings). */
#include "CRI/c8.h"

typedef struct MwsfdHn MwsfdHn;

Sint32 fn_803EEF40(void *sfd);
Sint32 fn_803EEFBC(void *sfd, Sint32 vol);
void fn_803C46E0(void);
void fn_803C8140(void *sj);
Sint32 fn_803C81E4(void *adxt);
void fn_803CB45C(Sint32 id);
void fn_803CBADC(const char *msg);
void fn_803CAF68(void);
void SVM_DelCbSvr(Sint32 type, Sint32 id);
Sint32 SVM_SetCbSvr(Sint32 type, Sint32 a, Sint32 b, Sint32 c);
void SVM_SetCbSvrId(Sint32 type, Sint32 a, Sint32 b, Sint32 c, Sint32 d);
void fn_803CB07C(void);
void fn_803CB144(void);
Sint32 fn_803C0294(void *adxt);
void fn_803C00DC(void *adxt);
void fn_803C03E4(void *adxt);
void fn_803C01D4(void *adxt);
void fn_803C04E8(void *adxt, Sint32 a, Sint32 b, Sint32 c, Sint32 d);
void fn_803BFFF0(void *adxt, Sint32 d);
void fn_803C0744(void *adxt);
void fn_803C09D8(void *adxt, Sint32 a);
void fn_803BF924(void *adxt);

/* The message buffer and the ids of the three server functions registered with SVM. */
char lbl_805DD6F8[0x100];
Sint32 lbl_805DD7F8;
Sint32 lbl_805DD7FC;
Sint32 lbl_805DD800;
Sint32 lbl_805DD804;

Sint32 fn_8040300C(MwsfdHn *hn) {
    return fn_803EEF40(*(void **)((char *)hn + 0x3C));
}

Sint32 fn_80403030(MwsfdHn *hn, Sint32 vol) {
    return fn_803EEFBC(*(void **)((char *)hn + 0x3C), vol);
}

void fn_80403054(void) {
}

void fn_80403058(void) {
}

void fn_8040305C(void) {
    fn_803C46E0();
}

void fn_8040307C(MwsfdHn *hn) {
    void *sj = *(void **)((char *)hn + 0x48);
    if (sj != NULL) {
        fn_803C8140(sj);
    }
}

Sint32 fn_804030A8(void *adxt) {
    return fn_803C81E4(adxt) == 3;
}

void fn_804030D4(void) {
    fn_803CB45C(6);
}

/* Prints an error message and passes it to the error callback. */
void fn_804030F8(const char *format, ...) {
    va_list args;
    memset(lbl_805DD6F8, 0, sizeof(lbl_805DD6F8));
    va_start(args, format);
    vsprintf(lbl_805DD6F8, format, args);
    va_end(args);
    fn_803CBADC(lbl_805DD6F8);
}

void fn_804031B4(void) {
    fn_803CAF68();
}

void fn_804031D4(void) {
    SVM_DelCbSvr(5, lbl_805DD7F8);
}

void fn_80403204(Sint32 a, Sint32 b, Sint32 c) {
    lbl_805DD7F8 = SVM_SetCbSvr(5, a, b, c);
}

void fn_80403244(void) {
    SVM_DelCbSvr(6, lbl_805DD7FC);
}

void fn_80403274(Sint32 a, Sint32 b, Sint32 c) {
    lbl_805DD7FC = SVM_SetCbSvr(6, a, b, c);
}

void fn_804032B4(void) {
    SVM_DelCbSvr(2, lbl_805DD800);
}

void fn_804032E4(Sint32 a, Sint32 b, Sint32 c, Sint32 d) {
    SVM_SetCbSvrId(2, a, b, c, d);
    lbl_805DD800 = a;
}

void fn_80403334(void) {
    fn_803CB07C();
}

void fn_80403354(void) {
    fn_803CB144();
    lbl_805DD7F8 = lbl_805DD7FC = lbl_805DD800 = lbl_805DD804 = 0;
}

Sint32 fn_80403398(void *adxt) {
    return fn_803C0294(adxt);
}

void fn_804033B8(void *adxt) {
    fn_803C00DC(adxt);
    fn_803C03E4(adxt);
}

void fn_804033EC(void *adxt) {
    fn_803C01D4(adxt);
}

void fn_8040340C(void *adxt, Sint32 a, Sint32 b, Sint32 c, Sint32 d) {
    fn_803C03E4(adxt);
    fn_803C04E8(adxt, a, b, c, d);
    fn_803BFFF0(adxt, d);
}

void fn_8040346C(void *adxt) {
    fn_803C0744(adxt);
}

void fn_8040348C(void *adxt) {
    fn_803C09D8(adxt, 0);
}

void fn_804034B0(void *adxt) {
    if (adxt != NULL) {
        fn_803BF924(adxt);
    }
}

Sint32 fn_804034D8(void *adxt) {
    return fn_803C0294(adxt) == 4;
}

Sint32 fn_80403504(void) {
    return 0;
}

Sint32 fn_8040350C(void) {
    return 0;
}

void fn_80403514(void) {
}

void fn_80403518(void) {
}

void fn_8040351C(void) {
}
