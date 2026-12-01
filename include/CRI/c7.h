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
    u8 pad_044[0x8A0 - 0x44];
    s32 f_8A0;
    s32 f_8A4;
    s32 f_8A8;
    u8 pad_8AC[0xAD0 - 0x8AC];
    s32 f_AD0;
    s32 f_AD4;
    s32 f_AD8;
    u8 pad_ADC[0xD0C - 0xADC];
    s32 f_D0C;
    s32 f_D10;
    s32 f_D14;
    u8 pad_D18[0xDA8 - 0xD18];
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
    s32 f_0054;                   /* +0x54: pause nesting count */
    s32 f_0058;                   /* +0x58 */
    s32 f_005C;                   /* +0x5C */
    u8 pad_0060[0x18];
    u8 f_0078[0x894];             /* +0x78: an object of the SFD main file (fn_803F12D0/fn_803F12BC) */
    s32 f_090C[5];                /* +0x90C */
    s32 f_0920;                   /* +0x920 */
    s32 f_0924[5];                /* +0x924 */
    s32 f_0938;                   /* +0x938 */
    u8 pad_093C[0x14];
    s32 f_0950;                   /* +0x950 */
    s32 f_0954;                   /* +0x954 */
    s32 f_0958;                   /* +0x958 */
    s32 f_095C;                   /* +0x95C */
    s32 f_0960;                   /* +0x960 */
    u8 pad_0964[0x4];
    s32 f_0968;                   /* +0x968 */
    s32 f_096C;                   /* +0x96C */
    s32 f_0970;                   /* +0x970 */
    s32 f_0974;                   /* +0x974 */
    s32 f_0978;                   /* +0x978 */
    s32 f_097C;                   /* +0x97C */
    s32 f_0980;                   /* +0x980 */
    u8 pad_0984[0x4];
    s64 f_0988[12];               /* +0x988 */
    u8 pad_09E8[0x10];
    s32 f_09F8;                   /* +0x9F8 */
    s32 f_09FC;                   /* +0x9FC */
    u8 pad_0A00[0xC];
    s32 flag[100];                /* +0xA0C */
    s32 flag2[16];                /* +0xB9C */
    u8 pad_0BDC[0x154];
    s32 f_0D30[4];                /* +0xD30 */
    void *f_0D40;                /* +0xD40 */
    u8 pad_0D44[0x4];
    s32 f_0D48;                   /* +0xD48 */
    u8 pad_0D4C[0x9C];
    s32 f_0DE8;                   /* +0xDE8 */
    s32 f_0DEC;                   /* +0xDEC */
    u8 pad_0DF0[0x58];
    s32 f_0E48;                   /* +0xE48: the time conversion of fn_803FD3B0: on, */
    u8 pad_0E4C[0x20];
    s32 f_0E6C;                   /* +0xE6C: numerator, */
    s32 f_0E70;                   /* +0xE70: denominator, */
    s32 f_0E74;                   /* +0xE74: offset for its own unit, */
    s32 f_0E78;                   /* +0xE78: unit */
    u8 pad_0E7C[0x130];
    s32 f_0FAC;                   /* +0xFAC */
    s32 f_0FB0;                   /* +0xFB0 */
    s32 f_0FB4;                   /* +0xFB4 */
    s32 f_0FB8;                   /* +0xFB8 */
    s32 f_0FBC;                   /* +0xFBC */
    s32 f_0FC0;                   /* +0xFC0 */
    u8 pad_0FC4[0x14];
    s32 f_0FD8;                   /* +0xFD8 */
    s32 f_0FDC;                   /* +0xFDC */
    s32 f_0FE0;                   /* +0xFE0 */
    u8 pad_0FE4[0x8];
    s32 f_0FEC;                   /* +0xFEC: frames held early in a row (fn_803FC4F0) */
    f32 f_0FF0;                   /* +0xFF0: the time last held early */
    s32 f_0FF4;                   /* +0xFF4: the last decision */
    f32 f_0FF8;                   /* +0xFF8: the time it was made for */
    s32 f_0FFC;                   /* +0xFFC */
    s32 f_1000;                   /* +0x1000: the time at the last change of the time source */
    SfdTimeFn time_fn;            /* +0x1004 */
    s32 time_last;                /* +0x1008 */
    s32 time_acc;                 /* +0x100C */
    s32 time_unit;                /* +0x1010 */
    s32 time_wrap;                /* +0x1014 */
    s32 time_arg;                 /* +0x1018 */
    u8 pad_101C[0x2C4];
    s32 f_12E0[3];                /* +0x12E0 */
    u8 pad_12EC[0x24];
    u8 f_1310[0x18];              /* +0x1310 */
    SfdPts pts[8];                /* +0x1328 */
    u8 pad_16C8[0x868];
    SfdStm stm[9];                /* +0x1F30 */
    u8 pad_2194[0x1384];
    SfdEntList el8;               /* +0x3518 */
    u8 pad_354C[0x4];
    SfdTimeInfo *tinfo;          /* +0x3550 */
    s32 f_3554;                   /* +0x3554 */
    s32 f_3558;                   /* +0x3558: -3 by default (fn_803FC02C) */
    s32 f_355C;                   /* +0x355C */
    SfdStat64 st[5];              /* +0x3560 */
    SfdStat64 st5;                /* +0x3600 */
    s64 t_3620;                   /* +0x3620: the clock when the first frame was taken */
    s64 t_3628;                   /* +0x3628 */
    s64 t_3630;                   /* +0x3630 */
    s32 f_3638;                   /* +0x3638 */
    f32 f_363C;                   /* +0x363C */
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

/* The parsed Sofdec stream header (CRI SFH) and the checks every reader expands (src/CRI/sfh.c,
 * src/CRI/sfh_info.c; wave 46).  Behind a guard so the other files of the share see none of it. */
#ifdef CRI_SFH_INLINES
/* One stream entry of the header (0x40 bytes).  Video entries (ids 0xE0-0xEF) and audio entries
 * (0xC0-0xDF) read the bytes after the id differently. */
typedef struct SfhEnt {
    u8 pad_00[0x18];
    union {
        struct {
            u8 id;          /* +0x18: the stream id */
            u8 f_19;
            u16 f_1A;       /* byte-swapped */
            u8 f_1C;
            u8 f_1D;
            u8 f_1E;
            u8 f_1F;        /* frame-rate code */
            u8 f_20;
            u8 f_21;
            u8 f_22;
            u8 f_23;
            u8 f_24;
            u8 f_25;
            u8 f_26;
            u8 f_27;
        } v;
        struct {
            u8 id;
            u8 f_19;
            u8 f_1A;
            u8 f_1B;
            u32 f_1C;       /* byte-swapped */
        } a;
    } u;
    u8 pad_28[0x18];
} SfhEnt;

/* The parsed header data: little-endian words at the start, the stream entries from +0x180. */
typedef struct SfhData {
    u8 pad_000[0x20];
    char magic[0x18];       /* +0x20: "SofdecStream" and blanks */
    u8 ver_maj;             /* +0x38: the header's own version */
    u8 ver_min;
    u8 pad_03A[0x26];
    char ver_str[0x20];     /* +0x60: "... Ver.x.yy ..." */
    u32 f_80;
    u8 f_84;
    u8 pad_085[0x3];
    s16 f_88;
    u8 pad_08A[0x2];
    u32 f_8C;
    u8 pad_090[0x20];
    u8 f_B0;
    u8 f_B1;
    u8 f_B2;
    u8 f_B3;
    u32 f_B4;
    u32 f_B8;
    u32 f_BC;
    u32 f_C0;
    u8 pad_0C4[0xBC];
    SfhEnt ent[26];
} SfhData;

typedef struct SfhInfo {
    s32 state;
    SfhData *data;
    u32 size;
    s32 ver;
} SfhInfo;

static inline s32 SfhStateOk(SfhInfo *sh) {
    s32 ok;

    switch (sh->state) {
    case -1:
    case 0:
    case 1:
        ok = 0;
        break;
    default:
        ok = 1;
        break;
    }
    return ok;
}

static inline s32 SfhVerOk(SfhInfo *sh) {
    s32 ok = 0;

    if (sh->ver == 107 || sh->ver >= 110) {
        ok = 1;
    }
    return ok;
}

static inline s32 SfhReady(SfhInfo *sh) {
    if (!SfhStateOk(sh)) {
        return 0;
    }
    if (!SfhVerOk(sh)) {
        return 0;
    }
    return 1;
}

static inline SfhEnt *SfhFind0(SfhData *data, u32 id) {
    s32 i;
    SfhEnt *p;
    SfhEnt *e;

    e = NULL;
    for (i = 0; i < 26; i++) {
        p = &data->ent[i];
        if (p->u.v.id == id) {
            e = p;
            break;
        }
    }
    return e;
}

static inline SfhEnt *SfhFind(SfhInfo *sh, u8 id) {
    SfhData *data = sh->data;

    if (!SfhReady(sh)) {
        return NULL;
    }
    return SfhFind0(data, id);
}

static inline u32 SfhKind(u32 id) {
    if (id >= 0xC0 && id <= 0xDF) {
        return 0xC0;
    }
    if (id >= 0xE0 && id <= 0xEF) {
        return 0xE0;
    }
    if (id == 0xBD || id == 0xBF) {
        return 0xBD;
    }
    return 0;
}

static inline SfhData *SfhGetData(SfhInfo *sh) {
    SfhData *data = sh->data;
    return data;
}

static inline s32 SfhIsVideo1(SfhEnt *e, u8 id) {
    if (SfhKind(id) != 0xE0) {
        return 0;
    }
    if (e->u.v.f_20 > 1) {
        return 0;
    }
    if (e->u.v.f_20 == 0) {
        return 0;
    }
    return 1;
}

#endif

#endif
