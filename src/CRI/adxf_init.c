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

s32 adxf_init_cnt;
s32 adxf_ld_stat;
s32 adxf_ld_ptid;
AdxfHn *adxf_ld_hn;
s32 adxf_ld_idx;
s32 adxf_trc_idx;
u16 adxf_trc_cnt[16];
AdxfTrc adxf_trc[16];
s32 adxf_dcinv;
AdxfPtInfo *adxf_ptinfo[256];
AdxfHn adxf_hn[16];
const char *adxf_build_ptr;
void *adxf_ld_tmpbuf;
s32 adxf_ld_tbsize;
u8 adxf_ldbuf[0x2080];

/* Stand-in, not in the game (nothing calls it and the linker drops it). GC/2.7 lays .bss out in
 * the order the variables are first used (and puts the ones this file does not use behind them);
 * retail has them in the order they are defined, which ADXF_Finish does not use them in. */
void adxf_bss_order(void) {
    adxf_init_cnt = 0;
    adxf_ld_stat = 0;
    adxf_ld_ptid = 0;
    adxf_ld_hn = NULL;
    adxf_ld_idx = 0;
    adxf_trc_idx = 0;
    adxf_trc_cnt[0] = 0;
    adxf_trc[0].type = 0;
    adxf_dcinv = 0;
    adxf_ptinfo[0] = NULL;
    adxf_hn[0].used = 0;
    adxf_build_ptr = NULL;
    adxf_ld_tmpbuf = NULL;
    adxf_ld_tbsize = 0;
    adxf_ldbuf[0] = 0;
}

/* ADXF_Finish. */
void fn_803C5180(void) {
    if (--adxf_init_cnt == 0) {
        fn_803C5AC0();
        adxf_ld_stat = 1;
        adxf_ld_ptid = -1;
        adxf_ld_hn = NULL;
        adxf_ld_idx = 0;
        adxf_dcinv = 0;
        adxf_trc_idx = 0;
        memset(adxf_trc_cnt, 0, sizeof(adxf_trc_cnt));
        memset(adxf_trc, 0xFF, sizeof(adxf_trc));
        memset(adxf_ptinfo, 0, sizeof(adxf_ptinfo));
        memset(adxf_hn, 0, sizeof(adxf_hn));
    }
}

/* ADXF_Init. */
void fn_803C5224(void) {
    adxf_build_ptr = lbl_80515A40;
    if (adxf_init_cnt == 0) {
        memset(adxf_hn, 0, sizeof(adxf_hn));
        memset(adxf_ptinfo, 0, sizeof(adxf_ptinfo));
        memset(adxf_trc, 0xFF, sizeof(adxf_trc));
        memset(adxf_trc_cnt, 0, sizeof(adxf_trc_cnt));
        adxf_trc_idx = 0;
        adxf_dcinv = 0;
        adxf_ld_idx = 0;
        adxf_ld_hn = NULL;
        adxf_ld_ptid = -1;
        adxf_ld_stat = 1;
    }
    adxf_init_cnt++;
}
