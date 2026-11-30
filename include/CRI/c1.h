/* CRI ADX, share c1 (0x803B61F0-0x803C3C54): types shared by src/CRI/adxt_init.c .. adxt.c.
 * Private to this share; field names are placeholders named after their offsets unless the code
 * makes the meaning plain.
 *
 * The share's source files, cut from the binary (wave 45). A new file starts where its .rodata,
 * .data or .bss group starts on an 8-byte boundary after padding (strings inside one file are only
 * 4-aligned), where a duplicate string ("(c)CRI") or a module banner appears, and where a small
 * function stops being expanded into its callers (the library is built with automatic inlining, so
 * a small callee left as a call lives in another file or is defined after its caller):
 *   adxt_init.c  .text 803B61F0-803B6464 .rodata 80514558-805145E0 .bss 805A5850-805A64B0 (banner ADXT/GC 9.44)
 *   adxsjd.c     .text 803B6464-803B7808 .rodata 805145E0-80514668 .bss 805A64B0-805A6F38
 *   adxb_wav.c   .text 803B7808-803B8690 .rodata 80514668-80514688 .data 80568A38-80568A40
 *   adxb_ahx.c   .text 803B8690-803B879C .bss 805A6F38-805A6F48
 *   adxb_aiff.c  .text 803B879C-803B9314 .rodata 80514688-80514698
 *   adxb_au.c    .text 803B9314-803BA1EC .rodata 80514698-805146A8 .data 80568A40-80568C40
 *   adxb.c       .text 803BA1EC-803BBAC4 .rodata 805146A8-80514F30 .bss 805A6F48-805A7EF0 (banner SKG/GC 0.64)
 *   adxb_spsd.c  .text 803BBAC4-803BBFE0 .rodata 80514F30-80514F38
 *   adx_sjsel.c  .text 803BBFE0-803BC1F0
 *   adx_crs.c    .text 803BC1F0-803BC298 .bss 805A7EF0-805A7F00
 *   adx_dcd.c    .text 803BC298-803BCB40 .rodata 80514F38-80514F80
 *   adx_err.c    .text 803BCB40-803BD190 .rodata 80514F80-80514F88 .bss 805A7F00-805A8028
 *   adxt_svr.c   .text 803BD190-803BD688 .rodata 80514F88-80515090 .bss 805A8028-805A8478
 *   adx_enc.c    .text 803BD688-803BE194 .bss 805A8478-805AA608
 *   adx_encd.c   .text 803BE194-803BF880 .rodata 80515090-805150A8 .data 80568C40-80568C48
 *   adx_stmf.c   .text 803BF880-803C0A90 .rodata 805150A8-805150D8 .data 80568C48-80568C58 .bss 805AA608-805AB520
 *   adxt.c       .text 803C0A90-803C3C54 .rodata 805150D8-80515950 .data 80568C58-80568C60 .bss 805AB520-805AB588
 * adxt.c starts in this share and ends past it (0x803C0C78), so it belongs to this share. */
#ifndef CRI_C1_H
#define CRI_C1_H

#include <dolphin/types.h>

#ifndef NULL
#define NULL 0
/* A stream joint (SJ): an object whose first word is its interface, a table of functions. */
typedef struct SjObj SjObj;
typedef SjObj *SJ;
typedef struct SjChunk {
    u8 *data;            /* 0x00 */
    s32 len;             /* 0x04 */
} SjChunk;
typedef struct SjIf {
    void *f00;
    void *f04;
    void *f08;
    void (*f0c)(SJ sj);                                   /* 0x0C */
    void *f10;
    void (*f14)(SJ sj);                                   /* 0x14 */
    void (*f18)(SJ sj, s32 id, s32 n, SjChunk *ck);       /* 0x18 */
    void (*f1c)(SJ sj, s32 id, SjChunk *ck);              /* 0x1C */
    void (*f20)(SJ sj, s32 id, SjChunk *ck);              /* 0x20 */
    s32 (*f24)(SJ sj, s32 id);                            /* 0x24 */
} SjIf;
struct SjObj {
    SjIf *vtbl;
};

/* The ADXT player handle (0xC4 bytes; 16 of them in adxt_init.c's handle table). */
typedef struct AdxtObj {
    char used;           /* 0x00 */
    s8 stat;             /* 0x01 */
    s8 f02;              /* 0x02 */
    s8 nch;              /* 0x03 */
    void *sjd;           /* 0x04 */
    void *f08;           /* 0x08 */
    void *rna;           /* 0x0C */
    s32 f10;             /* 0x10 */
    SJ sji;              /* 0x14 */
    u8 pad18[0x38 - 0x18];
    s32 svrfreq;         /* 0x38 */
    s16 f3c;             /* 0x3C */
    s16 f3e;             /* 0x3E */
    s16 outvol;          /* 0x40 */
    s16 outpan[2];       /* 0x42 */
    u8 pad46[0x60 - 0x46];
    s16 errcode;         /* 0x60 */
    u8 pad62[2];
    s32 f64;             /* 0x64 */
    s16 f68;             /* 0x68 */
    s16 f6a;             /* 0x6A */
    u8 f6c;              /* 0x6C */
    u8 f6d;              /* 0x6D */
    u8 pad6e[0x94 - 0x6E];
    void *sjsl;          /* 0x94 */
    u8 pad98[0xA9 - 0x98];
    char fa9;            /* 0xA9 */
    u8 padaa[0xC4 - 0xAA];
} AdxtObj;
typedef AdxtObj *ADXT;

#endif

/* The ADXB decoder object (0xF8 bytes; 16 of them in adxb.c's bss). */
typedef struct AdxbObj {
    s16 used;            /* 0x00 */
    s16 f02;             /* 0x02 */
    s32 stat;            /* 0x04 */
    void *adxpd;         /* 0x08 */
    s8 hdrtype;          /* 0x0C */
    s8 nbits;            /* 0x0D */
    s8 nch;              /* 0x0E */
    s8 blklen;           /* 0x0F */
    s32 f10;             /* 0x10 */
    s32 f14;             /* 0x14 */
    s32 f18;             /* 0x18 */
    s16 f1c;             /* 0x1C */
    s16 f1e;             /* 0x1E */
    s32 f20;             /* 0x20 */
    s16 f24;             /* 0x24 */
    s16 f26;             /* 0x26 */
    s32 f28;             /* 0x28 */
    s32 f2c;             /* 0x2C */
    s32 f30;             /* 0x30 */
    s32 f34;             /* 0x34 */
    s32 f38;             /* 0x38 */
    s32 f3c;             /* 0x3C */
    s32 f40;             /* 0x40 */
    s32 f44;             /* 0x44 */
    s16 *f48;            /* 0x48 */
    s32 f4c;             /* 0x4C */
    s32 f50;             /* 0x50 */
    s32 f54;             /* 0x54 */
    s32 f58;             /* 0x58 */
    s16 *f5c;            /* 0x5C */
    s32 f60;             /* 0x60 */
    s32 f64;             /* 0x64 */
    s32 f68;             /* 0x68 */
    s32 f6c;             /* 0x6C */
    s32 f70;             /* 0x70 */
    s32 f74;             /* 0x74 */
    s32 (*f78)(void *obj, s32 *a, s32 *b, s32 *c); /* 0x78 */
    void *f7c;           /* 0x7C */
    void (*f80)(void *obj, s32 a, s32 b); /* 0x80 */
    void *f84;           /* 0x84 */
    s32 f88;             /* 0x88 */
    s32 f8c;             /* 0x8C */
    s32 f90;             /* 0x90 */
    s32 f94;             /* 0x94 */
    s16 f98;             /* 0x98 */
    s16 f9a;             /* 0x9A */
    s16 f9c;             /* 0x9C */
    u8 pad9e[0xA6 - 0x9E];
    s16 fa6;             /* 0xA6 */
    s16 fa8;             /* 0xA8 */
    s16 faa;             /* 0xAA */
    s32 fac;             /* 0xAC */
    s32 fb0;             /* 0xB0 */
    void *ahx;           /* 0xB4 */
    s32 ahx_n;           /* 0xB8 */
    s32 ahx_frames;      /* 0xBC */
    s32 fc0;             /* 0xC0 */
    u8 fc4[0x10];        /* 0xC4 */
    s16 fd4;             /* 0xD4 */
    s16 fd6[2];          /* 0xD6 */
    u8 padda[0xDC - 0xDA];
    void *fdc;           /* 0xDC */
    u8 pade0[0xE8 - 0xE0];
    s32 fe8;             /* 0xE8 */
    s32 fec;             /* 0xEC */
    void (*ff0)(void *obj, s32 a, s32 b); /* 0xF0 */
    void *ff4;           /* 0xF4 */
} AdxbObj;
typedef AdxbObj *ADXB;

/* A stream joint (SJ): an object whose first word is its interface, a table of functions. */
typedef struct SjObj SjObj;
typedef SjObj *SJ;
typedef struct SjChunk {
    u8 *data;            /* 0x00 */
    s32 len;             /* 0x04 */
} SjChunk;
typedef struct SjIf {
    void *f00;
    void *f04;
    void *f08;
    void (*f0c)(SJ sj);                                   /* 0x0C */
    void *f10;
    void (*f14)(SJ sj);                                   /* 0x14 */
    void (*f18)(SJ sj, s32 id, s32 n, SjChunk *ck);       /* 0x18 */
    void (*f1c)(SJ sj, s32 id, SjChunk *ck);              /* 0x1C */
    void (*f20)(SJ sj, s32 id, SjChunk *ck);              /* 0x20 */
    s32 (*f24)(SJ sj, s32 id);                            /* 0x24 */
} SjIf;
struct SjObj {
    SjIf *vtbl;
};

/* The ADXT player handle (0xC4 bytes; 16 of them in adxt_init.c's handle table). */
typedef struct AdxtObj {
    char used;           /* 0x00 */
    s8 stat;             /* 0x01 */
    s8 f02;              /* 0x02 */
    s8 nch;              /* 0x03 */
    void *sjd;           /* 0x04 */
    void *f08;           /* 0x08 */
    void *rna;           /* 0x0C */
    s32 f10;             /* 0x10 */
    SJ sji;              /* 0x14 */
    u8 pad18[0x38 - 0x18];
    s32 svrfreq;         /* 0x38 */
    s16 f3c;             /* 0x3C */
    s16 f3e;             /* 0x3E */
    s16 outvol;          /* 0x40 */
    s16 outpan[2];       /* 0x42 */
    u8 pad46[0x60 - 0x46];
    s16 errcode;         /* 0x60 */
    u8 pad62[2];
    s32 f64;             /* 0x64 */
    s16 f68;             /* 0x68 */
    s16 f6a;             /* 0x6A */
    u8 f6c;              /* 0x6C */
    u8 f6d;              /* 0x6D */
    u8 pad6e[0x94 - 0x6E];
    void *sjsl;          /* 0x94 */
    u8 pad98[0xA9 - 0x98];
    char fa9;            /* 0xA9 */
    u8 padaa[0xC4 - 0xAA];
} AdxtObj;
typedef AdxtObj *ADXT;

#endif
