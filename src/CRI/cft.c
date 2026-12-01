/* CRI CFT ("CRI CFT/GC Ver.1.72 Build:Feb 28 2005 19:35:58", "Append: MW2407 GC20Apr2004Patch2"),
 * 0x80409E1C..0x8040ABC8 (8 functions): the colour-format transform's table setup and the
 * converters MWSFD's SFX layer calls for the luminance-key modes, and its Finish/Init pair
 * (fn_8040AB94, fn_8040AB98 with the banner).
 *
 * File boundaries: .rodata 0x8051A240..0x8051A2B0 (its float constants and the banner), .data
 * 0x80569E38..0x80569E60 (coefficients), .bss 0x805E03C0..0x805E0720. Wave 47 split the first
 * half of the old range (0x80408680..0x80409E1C, .rodata from 0x8051A1F0, .bss from 0x805DEFA0)
 * off into CRI/cftcnv.c: that half reaches its constants from one pooled base the functions here
 * never use, and this half repeats two of its constants (255.0 and the 2^52 conversion double),
 * which one unit would have merged. The file ends with the share at 0x8040ABC8, where the game's
 * Sonicteam heap code starts.
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_sf.
 *
 * NonMatching. Not written yet: fn_80409E1C (table setup), fn_8040A0E0, fn_8040A30C,
 * fn_8040A630 and fn_8040A4A8 (the last uses paired-single loads and stores). */
#include "CRI/c8.h"

/* The converters' argument blocks (see CRI/cftcnv.c's fn_80409C84). */
typedef struct CftFrm {
    void *f00;
    void *f04;              /* 0x04 */
    void *f08;
    void *f0C;
    void *f10;              /* 0x10 */
    void *f14;              /* 0x14 */
    void *f18;
    void *f1C;
    void *f20;              /* 0x20 */
    void *f24;              /* 0x24 */
    void *f28;
    void *f2C;
    void *f30;              /* 0x30 */
} CftFrm;

typedef struct CftSrc {
    void *f00;
    void *f04;              /* 0x04 */
    void *f08;              /* 0x08 */
    void *f0C;              /* 0x0C */
    void *f10;              /* 0x10 */
} CftSrc;

typedef struct CftDst {
    void *f00;
    void *f04;
    void *f08;
    void *f0C;
    void *f10;
    void *f14;
    void *f18[5];
} CftDst;

typedef struct CftArg {
    void *f00;
    void *f04;
    void *f08;
    void *f0C;
    void *f10[2];
} CftArg;

void fn_80409D20(void);                     /* cftcnv.c: builds the coefficient tables */
void fn_8040A0E0(CftDst *dst, CftArg *arg);
void fn_8040A30C(CftDst *dst, CftArg *arg);

static const char cft_build[] =
    "\nCRI CFT/GC Ver.1.72 Build:Feb 28 2005 19:35:58\n\0Append: MW2407 GC20Apr2004Patch2\n";
static const char *cft_build_ptr;

/* SFX's alpha conversion callback: picks the converter for the frame's mode. */
void fn_8040A044(CftFrm *frm, CftSrc *src, Uint32 *mode) {
    CftArg arg;
    CftDst dst;
    dst.f00 = frm->f04;
    dst.f04 = frm->f14;
    dst.f08 = frm->f24;
    dst.f0C = frm->f10;
    dst.f10 = frm->f20;
    dst.f14 = frm->f30;
    arg.f00 = src->f04;
    arg.f04 = src->f08;
    arg.f08 = src->f0C;
    arg.f0C = src->f10;
    if (*mode == 0) {
        fn_8040A30C(&dst, &arg);
    } else {
        fn_8040A0E0(&dst, &arg);
    }
}

/* Finish. */
void fn_8040AB94(void) {
}

/* Init: publishes the banner and builds the coefficient tables. */
void fn_8040AB98(void) {
    cft_build_ptr = cft_build;
    fn_80409D20();
}
