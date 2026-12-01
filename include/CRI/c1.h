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
 *   adxt.c       .text 803C0A90-803C2D44 .rodata 805150D8-80515838 .data 80568C58-80568C60 .bss 805AB520-805AB578
 *   adxt_exec.c  .text 803C2D44-803C3C54 .rodata 80515838-80515950 .bss 805AB578-805AB588 (cut from adxt.c, wave 46)
 * adxt_exec.c ends at the share's end. */
#ifndef CRI_C1_H
#define CRI_C1_H

#include <dolphin/types.h>

#ifndef NULL
#define NULL 0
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
    u8 pad9e[0xA0 - 0x9E];
    s16 fa0;             /* 0xA0: the decryption key */
    s16 fa2;             /* 0xA2 */
    s16 fa4;             /* 0xA4 */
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
    s8 f02;              /* 0x02: the source (0 file, 1 AFS, 2 memory, 3 stream joint, 4 seamless) */
    s8 nch;              /* 0x03 */
    void *sjd;           /* 0x04: ADXSJD */
    void *f08;           /* 0x08: ADXSTM */
    void *rna;           /* 0x0C */
    s32 f10;             /* 0x10: the file stream joint */
    SJ sji;              /* 0x14 */
    SJ sjo[2];           /* 0x18 */
    s32 f20;             /* 0x20 */
    s32 f24;             /* 0x24 */
    s32 f28;             /* 0x28 */
    void *f2c;           /* 0x2C */
    s32 f30;             /* 0x30 */
    s32 f34;             /* 0x34 */
    s32 svrfreq;         /* 0x38 */
    s16 f3c;             /* 0x3C */
    s16 f3e;             /* 0x3E */
    s16 outvol;          /* 0x40 */
    s16 outpan[2];       /* 0x42 */
    s16 outbal;          /* 0x46 */
    s32 f48;             /* 0x48 */
    s32 f4c;             /* 0x4C */
    s32 f50;             /* 0x50 */
    s32 f54;             /* 0x54 */
    s32 f58;             /* 0x58 */
    s32 f5c;             /* 0x5C */
    s16 errcode;         /* 0x60 */
    u8 pad62[2];
    s32 f64;             /* 0x64 */
    s16 f68;             /* 0x68 */
    s16 f6a;             /* 0x6A */
    s8 f6c;              /* 0x6C */
    u8 f6d;              /* 0x6D */
    u8 pad6e[2];
    s8 f70;              /* 0x70 */
    s8 f71;              /* 0x71 */
    s8 f72;              /* 0x72: paused */
    u8 pad73;
    void *f74;           /* 0x74 */
    SJ f78[2];           /* 0x78 */
    SJ f80[2];           /* 0x80 */
    s32 f88;             /* 0x88 */
    s32 f8c;             /* 0x8C */
    s32 f90;             /* 0x90 */
    void *sjsl;          /* 0x94 */
    s8 f98;              /* 0x98 */
    u8 pad99[3];
    u32 f9c;             /* 0x9C */
    s32 fa0;             /* 0xA0 */
    s32 fa4;             /* 0xA4 */
    char fa8;            /* 0xA8 */
    char fa9;            /* 0xA9 */
    u8 padaa[2];
    char *fac;           /* 0xAC: the file name buffer */
    char *fb0;           /* 0xB0 */
    s32 fb4;             /* 0xB4 */
    s32 fb8;             /* 0xB8 */
    s32 fbc;             /* 0xBC */
    s32 fc0;             /* 0xC0 */
} AdxtObj;
typedef AdxtObj *ADXT;

/* An ADX encoder's per-channel predictor state (0x90 bytes; adx_enc.c's pool of 16). */
typedef struct AdxEncPred {
    s8 used;                  /* 0x00 */
    u8 pad01[3];
    s16 k1;                   /* 0x04: prediction coefficients */
    s16 k2;                   /* 0x06 */
    s16 f08;                  /* 0x08: the two previous samples */
    s16 f0a;                  /* 0x0A */
    u8 pad0c[0x14 - 0x0C];
    s32 n;                    /* 0x14: samples per block */
    s16 err[0x20];            /* 0x18: the prediction errors */
    u8 code[0x20];            /* 0x58: the 4-bit codes */
    s32 maxerr;               /* 0x78 */
    s16 scale;                /* 0x7C */
    u8 pad7e[2];
    double rscale;            /* 0x80 */
    struct AdxEncPred *next;  /* 0x88 */
    u8 pad8c[0x90 - 0x8C];
} AdxEncPred;

/* The ADX encoder handle (0x2F8 bytes; eight of them in adx_enc.c). */
typedef struct AdxEncObj {
    s8 used;                  /* 0x000 */
    s8 stat;                  /* 0x001 */
    s8 nch8;                  /* 0x002 */
    s8 eos;                   /* 0x003 */
    SJ sji[2];                /* 0x004 */
    SJ sjo;                   /* 0x00C */
    u8 pad10[0x28 - 0x10];
    s32 f28;                  /* 0x028 */
    s32 f2c;                  /* 0x02C */
    s32 f30;                  /* 0x030 */
    s32 f34;                  /* 0x034 */
    s32 f38;                  /* 0x038 */
    s32 f3c;                  /* 0x03C */
    s32 f40;                  /* 0x040 */
    s32 f44;                  /* 0x044 */
    s32 f48;                  /* 0x048 */
    s32 f4c;                  /* 0x04C */
    s32 f50;                  /* 0x050 */
    s32 f54;                  /* 0x054 */
    s32 nch;                  /* 0x058 */
    s32 sfreq;                /* 0x05C */
    s32 f60;                  /* 0x060 */
    s32 cutoff;               /* 0x064 */
    s32 blkbytes;             /* 0x068 */
    s32 f6c;                  /* 0x06C: loop count */
    s32 f70;                  /* 0x070 */
    s32 f74;                  /* 0x074 */
    s32 f78;                  /* 0x078 */
    s32 f7c;                  /* 0x07C */
    AdxEncPred *pred[2];      /* 0x080 */
    s16 f88[2];               /* 0x088 */
    s16 f8c[2];               /* 0x08C */
    s16 f90[2][0x20];         /* 0x090 */
    s16 f110[2][0x20];        /* 0x110 */
    s16 f190[2][0x20];        /* 0x190 */
    s16 f210[2][0x20];        /* 0x210 */
    s16 f290[2];              /* 0x290 */
    u8 pad294[4];
    double f298[2];           /* 0x298 */
    u8 f2a8[2][0x10];         /* 0x2A8: the encoded block of each channel */
    s16 f2c8[2];              /* 0x2C8 */
    s16 f2cc[2];              /* 0x2CC */
    s16 key;                  /* 0x2D0: the scrambling key */
    s16 keymul;               /* 0x2D2 */
    s16 keyadd;               /* 0x2D4 */
    char ainf;                /* 0x2D6 */
    u8 dataid[0x10];          /* 0x2D7 */
    u8 pad2e7;
    s16 defvol;               /* 0x2E8 */
    s16 defpan[2];            /* 0x2EA */
    char cinf;                /* 0x2EE */
    u8 pad2ef;
    void *cinfdata;           /* 0x2F0 */
    s32 cinflen;              /* 0x2F4 */
} AdxEncObj;

#endif
