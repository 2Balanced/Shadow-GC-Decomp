/* CRI ADXF: the file system's initialisation and its variables (0x803C5180..0x803C52D8, .rodata
 * 0x80515A40..0x80515A90, .bss 0x805B3608..0x805B6010; cut from CRI/adx_fs.c in wave 46, share c2).
 * The two functions reach the .bss from one pooled base, so the variables are defined in this
 * file; the rest of ADXF (CRI/adx_fs.c) reaches each with its own address, as code that only sees
 * them declared does. The .rodata is the banner.
 *
 * Written from the retail code; ADXF_Init and ADXF_Finish keep their fn_ names. C, built with
 * cflags_cri_sf. */
#include "CRI/c2.h"

// lbl_80515A40: adxf build
static const char lbl_80515A40[] =
    "\nADXF/GC Ver.7.30 Build:Feb 28 2005 15:49:08\n\0Append: MW2407 GC20Apr2004Patch2\n";

// lbl_805B3608: adxf init cnt
s32 lbl_805B3608;
// lbl_805B360C: adxf ld stat
s32 lbl_805B360C;
// lbl_805B3610: adxf ld ptid
s32 lbl_805B3610;
// lbl_805B3614: adxf ld hn
AdxfHn *lbl_805B3614;
// lbl_805B3618: adxf ld idx
s32 lbl_805B3618;
// lbl_805B361C: adxf trc idx
s32 lbl_805B361C;
// lbl_805B3620: adxf trc cnt
u16 lbl_805B3620[16];
// lbl_805B3640: adxf trc
AdxfTrc lbl_805B3640[16];
// lbl_805B3740: adxf dcinv
s32 lbl_805B3740;
// lbl_805B3744: adxf ptinfo
AdxfPtInfo *lbl_805B3744[256];
// lbl_805B3B44: adxf hn
AdxfHn lbl_805B3B44[16];
// lbl_805B3F84: adxf build ptr
const char *lbl_805B3F84;
// lbl_805B3F88: adxf ld tmpbuf
void *lbl_805B3F88;
// lbl_805B3F8C: adxf ld tbsize
s32 lbl_805B3F8C;
// lbl_805B3F90: adxf ldbuf
u8 lbl_805B3F90[0x2080];

/* Stand-in, not in the game (nothing calls it and the linker drops it). GC/2.7 lays .bss out in
 * the order the variables are first used (and puts the ones this file does not use behind them);
 * retail has them in the order they are defined, which ADXF_Finish does not use them in. */
void adxf_bss_order(void) {
    lbl_805B3608 = 0;
    lbl_805B360C = 0;
    lbl_805B3610 = 0;
    lbl_805B3614 = NULL;
    lbl_805B3618 = 0;
    lbl_805B361C = 0;
    lbl_805B3620[0] = 0;
    lbl_805B3640[0].type = 0;
    lbl_805B3740 = 0;
    lbl_805B3744[0] = NULL;
    lbl_805B3B44[0].used = 0;
    lbl_805B3F84 = NULL;
    lbl_805B3F88 = NULL;
    lbl_805B3F8C = 0;
    lbl_805B3F90[0] = 0;
}

/* ADXF_Finish. */
void fn_803C5180(void) {
    if (--lbl_805B3608 == 0) {
        fn_803C5AC0();
        lbl_805B360C = 1;
        lbl_805B3610 = -1;
        lbl_805B3614 = NULL;
        lbl_805B3618 = 0;
        lbl_805B3740 = 0;
        lbl_805B361C = 0;
        memset(lbl_805B3620, 0, sizeof(lbl_805B3620));
        memset(lbl_805B3640, 0xFF, sizeof(lbl_805B3640));
        memset(lbl_805B3744, 0, sizeof(lbl_805B3744));
        memset(lbl_805B3B44, 0, sizeof(lbl_805B3B44));
    }
}

/* ADXF_Init. */
void fn_803C5224(void) {
    lbl_805B3F84 = lbl_80515A40;
    if (lbl_805B3608 == 0) {
        memset(lbl_805B3B44, 0, sizeof(lbl_805B3B44));
        memset(lbl_805B3744, 0, sizeof(lbl_805B3744));
        memset(lbl_805B3640, 0xFF, sizeof(lbl_805B3640));
        memset(lbl_805B3620, 0, sizeof(lbl_805B3620));
        lbl_805B361C = 0;
        lbl_805B3740 = 0;
        lbl_805B3618 = 0;
        lbl_805B3614 = NULL;
        lbl_805B3610 = -1;
        lbl_805B360C = 1;
    }
    lbl_805B3608++;
}
