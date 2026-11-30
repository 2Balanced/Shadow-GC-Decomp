#ifndef CRI_C7_H
#define CRI_C7_H

/* Shared types of the CRI Sofdec files of share c7 (src/CRI/sfd_*.c, sfh_info.c; wave 45).
 * Private to this share until the CRI headers are unified.  Every name here is a placeholder
 * taken from the binary (addresses, offsets); the library's own names are not known.
 *
 * SfdHn is the SFD playback handle (the first argument of nearly every function, checked by
 * fn_803F1378).  Only the fields these files touch are spelled out; the rest is padding, so the
 * offsets in the names are the real ones. */
#include <dolphin/types.h>

#ifndef NULL
#define NULL 0
#endif

/* A stream-type handler: tables of 14 of them sit in .rodata (fn_803FE2E0 copies a list of
 * fifteen table pointers and calls entry 0 of each, fn_803FE264 entry 1). */
typedef s32 (*SfdHdlFn)();

/* The application's time callback (handle +0x1004, its argument at +0x1018). */
typedef void (*SfdTimeFn)(s32 arg, s32 *a, s32 *b);

/* One stream slot of the handle (nine of them from +0x1F30, 0x44 bytes each). */
typedef struct SfdStm {
    s32 f_00;               /* +0x1F30 */
    s32 f_04;               /* +0x1F34 */
    void *p08;              /* +0x1F38: slot 8: its SfdEntList */
    SfdHdlFn *hdl;          /* +0x1F3C: the slot's handler table */
    s32 sj;                 /* +0x1F40: fn_803EF280's second argument */
    s32 f_14;               /* +0x1F44 */
    s32 f_18;               /* +0x1F48 */
    s32 f_1C;               /* +0x1F4C */
    s32 f_20;               /* +0x1F50 */
    u8 pad_24[0x20];
} SfdStm;

/* One of the eight time-stamp queues from +0x1328 (0x74 bytes each, sfd_pts.c). */
typedef struct SfdPts {
    s32 f_00;               /* +0x1328 */
    s32 f_04;               /* +0x132C */
    u8 pad_08[0x18];
    struct SfdPtsRec *buf;  /* +0x1348: 16-byte records */
    s32 f_24;               /* +0x134C: capacity */
    s32 f_28;               /* +0x1350: count */
    s32 f_2C;               /* +0x1354 */
    s32 f_30;               /* +0x1358: read index */
    s32 f_34;               /* +0x135C */
    s32 f_38;               /* +0x1360 */
    u8 pad_3C[0x38];
} SfdPts;

/* Stream slot 8's list of three entries (at +0x3518, fn_803FE4A4). */
typedef struct SfdEnt {
    s32 a;
    s32 b;
    s32 c;
    s32 d;
} SfdEnt;

typedef struct SfdEntList {
    s32 n;
    SfdEnt e[3];
} SfdEntList;

/* 64-bit running statistics (fn_803FE93C resets, fn_803FE8A8 adds a sample). */
typedef struct SfdStat64 {
    s64 sum;
    s64 min;
    s64 max;
    s32 count;
} SfdStat64;

/* A 16-byte time-stamp record of a queue (copied with lfd/stfd: 8-aligned). */
typedef struct SfdPtsRec {
    s64 t;
    u32 pos;
    u32 len;
} SfdPtsRec;

/* The object at handle +0x3550 (set by fn_803FBFD0): frame-rate and timing values. */
typedef struct SfdTimeInfo {
    s32 f_000;
    s32 f_004;
    s32 f_008;
    s32 f_00C;
    u8 pad_010[0x8];
    s32 f_018;
    u8 pad_01C[0x24];
    s32 f_040;
    u8 pad_044[0xDA8 - 0x44];
    s32 f_DA8;              /* the resulting rate */
    s32 f_DAC;
    s32 f_DB0;
    s32 f_DB4;
    s32 f_DB8;
    s32 f_DBC;
    s32 f_DC0;
    s32 f_DC4;
    s32 f_DC8;
    s32 f_DCC;
    s32 f_DD0;              /* an override: used as it stands when positive */
    s32 f_DD4;
} SfdTimeInfo;

typedef struct SfdHn {
    u8 pad_0000[0x44];
    s32 f_0044;                   /* +0x44 */
    s32 f_0048;                   /* +0x48 */
    s32 f_004C;                   /* +0x4C */
    s32 f_0050;                   /* +0x50 */
    u8 pad_0054[0x8CC];
    s32 f_0920;                   /* +0x920 */
    u8 pad_0924[0x2C];
    s32 f_0950;                   /* +0x950 */
    s32 f_0954;                   /* +0x954 */
    u8 pad_0958[0x18];
    s32 f_0970;                   /* +0x970 */
    u8 pad_0974[0x98];
    s32 flag[100];                /* +0xA0C */
    s32 flag2[16];                /* +0xB9C */
    u8 pad_0BDC[0x154];
    s32 f_0D30[4];                /* +0xD30 */
    void *f_0D40;                /* +0xD40 */
    u8 pad_0D44[0x4];
    s32 f_0D48;                   /* +0xD48 */
    u8 pad_0D4C[0x260];
    s32 f_0FAC;                   /* +0xFAC */
    s32 f_0FB0;                   /* +0xFB0 */
    u8 pad_0FB4[0x8];
    s32 f_0FBC;                   /* +0xFBC */
    s32 f_0FC0;                   /* +0xFC0 */
    u8 pad_0FC4[0x14];
    s32 f_0FD8;                   /* +0xFD8 */
    s32 f_0FDC;                   /* +0xFDC */
    u8 pad_0FE0[0x1C];
    s32 f_0FFC;                   /* +0xFFC */
    u8 pad_1000[0x4];
    SfdTimeFn time_fn;            /* +0x1004 */
    s32 time_last;                /* +0x1008 */
    s32 time_acc;                 /* +0x100C */
    s32 time_unit;                /* +0x1010 */
    s32 time_wrap;                /* +0x1014 */
    s32 time_arg;                 /* +0x1018 */
    u8 pad_101C[0x30C];
    SfdPts pts[8];                /* +0x1328 */
    u8 pad_16C8[0x868];
    SfdStm stm[9];                /* +0x1F30 */
    u8 pad_2194[0x1384];
    SfdEntList el8;               /* +0x3518 */
    u8 pad_354C[0x4];
    SfdTimeInfo *tinfo;          /* +0x3550 */
} SfdHn;

/* The library's global state (0x805CABA8, 0x228 bytes, defined in the SFD main file). */
typedef struct SfdLib {
    s32 cond[100];          /* the default of each handle condition (fn_803FC0E8 with no handle) */
    s32 f_190[29];          /* +0x190; [8] and [10] are frame counts (sfd_tmr.c) */
    SfdHn *hn[8];           /* +0x204: the live handles */
    s32 f_224;
} SfdLib;

extern SfdLib lbl_805CABA8;
extern SfdHn *lbl_805CABA0;     /* the handle fn_803F1378 last accepted */

/* Error reporting (SFD main file).  Codes are 0xFF000000 | n. */
extern s32 fn_803F1378(SfdHn *hn);                  /* nonzero when the handle is not valid */
extern s32 fn_803F1478(SfdHn *hn, s32 err);        /* returns err */

/* sfd_time.c */
extern s32 fn_803FC0D8(SfdHn *hn, s32 n);
extern s32 fn_803FC468(SfdHn *hn);
extern void fn_803FC178(SfdHn *hn, s32 n, s32 v);

/* sfd_hdl.c */
extern s32 fn_803FDD04(SfdHn *hn, s32 stm);
extern void fn_803FDD14(SfdHn *hn, s32 stm, s32 v);
extern s32 fn_803FDD24(SfdHn *hn, s32 stm);
extern void fn_803FDD34(SfdHn *hn, s32 stm, s32 v);
extern s32 fn_803FDCE8(SfdHn *hn, s32 stm);
extern s32 fn_803FDD44(SfdHn *hn, s32 stm, s32 k, s32 a, s32 b);
extern s32 fn_803FDD98(SfdHn *hn, s32 k);
extern void fn_803FDE28(SfdHn *hn, SfdHdlFn **tbl);
extern s32 fn_803FDFA8(SfdHn *hn, SfdHdlFn **tbl);

#endif
