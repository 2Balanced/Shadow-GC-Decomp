/* Types and declarations shared by the CRI files of agent c3's share (0x803CB4A0-0x803D6FC0):
 * mfci.c, gcci.c, axrna.c, sud.c, sfxcnv.c, sfx.c, sfxa.c, sfxz.c, sfxsud.c, dct.c, mps.c.
 * Private to that share until the CRI headers are unified. */
#ifndef CRI_C3_H
#define CRI_C3_H

typedef unsigned long size_t;

/* MSL's string and memory functions that the project still knows by their addresses
 * (see PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/string.c and mem.c). */
#define strncpy fn_803ACABC
#define strncmp fn_803AC8DC
#define memcmp fn_803A8DA8
char *strncpy(char *dst, const char *src, size_t n);
int strncmp(const char *a, const char *b, size_t n);
int memcmp(const void *a, const void *b, size_t n);
void *memset(void *dst, int c, size_t n);
void *memcpy(void *dst, const void *src, size_t n);
size_t strlen(const char *s);
char *strcpy(char *dst, const char *src);
char *strcat(char *dst, const char *src);
int strcmp(const char *a, const char *b);
int sprintf(char *dst, const char *fmt, ...);
unsigned long strtoul(const char *s, char **end, int base);

/* SFX alpha handle (sfxa.c); sfx.c sets its callbacks. */
typedef void (*SfxAlphaFunc)(void *dst, int a0, int a1, int a2);
typedef void (*SfxAlphaTermFunc)(int p0, int p1, int p2, void *arg);

typedef struct SfxAHn {
    int used;               /* 0x00 */
    int busy;               /* 0x04 */
    int param0;             /* 0x08 */
    int param1;             /* 0x0C */
    int param2;             /* 0x10 */
    unsigned char alpha0;   /* 0x14 */
    unsigned char alpha1;   /* 0x15 */
    unsigned char alpha2;   /* 0x16 */
    SfxAlphaTermFunc term;  /* 0x18 */
    SfxAlphaFunc func1;     /* 0x1C */
    SfxAlphaFunc func0;     /* 0x20 */
} SfxAHn;

/* Sofdec SFX handle (sfx.c; sfxcnv.c converts frames through it). */
typedef void (*SfxErrFunc)(void *obj, const char *msg);
typedef void (*SfxCnvFunc)(void *src, void *dst, void *prm);
typedef void (*SfxTblFunc)(void *tbl);

typedef struct SfxHn {
    int used;               /* 0x00 */
    int compo;              /* 0x04 */
    int out_width;          /* 0x08 */
    int out_height;         /* 0x0C */
    int out_flag;           /* 0x10 */
    int zinf_set;           /* 0x14 */
    int zinf_lo;            /* 0x18 */
    int zinf_hi;            /* 0x1C */
    char pad_20[4];         /* 0x20 */
    void *zhn;              /* 0x24 */
    int field_28;           /* 0x28 */
    int field_2C;           /* 0x2C */
    SfxAHn *ahn;            /* 0x30 */
    int tbl_mode;           /* 0x34 */
    unsigned char *tbl0;    /* 0x38 */
    unsigned char *tbl1;    /* 0x3C */
    unsigned char *tbl2;    /* 0x40 */
    unsigned char *tbl3;    /* 0x44 */
    char pad_48[8];         /* 0x48 */
    void *work;             /* 0x50 */
    int wsize;              /* 0x54 */
    int updown;             /* 0x58 */
    int field_5C;           /* 0x5C */
    char pad_60[4];         /* 0x60 */
    int flip;               /* 0x64 */
    SfxCnvFunc cnv_func;    /* 0x68 */
    SfxCnvFunc alpha_func;  /* 0x6C */
    SfxTblFunc tbl_func;    /* 0x70 */
    int bpp;                /* 0x74 */
    char pad_78[0x20];      /* 0x78 */
} SfxHn;

/* A frame as the SFX converter receives it. */
typedef struct SfxPlane {
    unsigned char *ptr;     /* 0x00 */
    int pitch;              /* 0x04 */
    int height;             /* 0x08 */
    int pad;                /* 0x0C */
} SfxPlane;

typedef struct SfxFrm {
    int fmt;                /* 0x00 */
    SfxPlane plane[3];      /* 0x04 */
    char pad_34[0x10];      /* 0x34 */
    int width;              /* 0x44 */
    int height;             /* 0x48 */
    int alpha;              /* 0x4C */
    char pad_50[0x38];      /* 0x50 */
    char *sud;              /* 0x88 */
    int sud_size;           /* 0x8C */
    int field_90;           /* 0x90 */
    int compo;              /* 0x94 */
} SfxFrm;

/* CFT's picture buffer (the converter's source and destination). */
typedef struct CftPlane {
    unsigned char *ptr;     /* 0x00 */
    int width;              /* 0x04 */
    int height;             /* 0x08 */
    int pitch;              /* 0x0C */
} CftPlane;

typedef struct CftBuf {
    int type;               /* 0x00 */
    CftPlane plane[4];      /* 0x04 */
} CftBuf;

typedef struct CftPrm {
    void *tbl;              /* 0x00 */
    void *work;             /* 0x04 */
    int field_08;           /* 0x08 */
    int field_0C;           /* 0x0C */
    int field_10;           /* 0x10 */
    int field_14;           /* 0x14 */
    int height;             /* 0x18 */
    int updown;             /* 0x1C */
} CftPrm;

/* sfx.c */
void fn_803D104C(SfxHn *hn, void *frm, const char *msg);
int fn_803D1024(SfxFrm *frm, const char *tag);
int fn_803D102C(void);
int fn_803D103C(void);
/* sfxa.c */
int fn_803D1460(SfxAHn *hn);
void fn_803D1468(SfxAHn *hn, int alpha, void *dst);
void fn_803D14AC(SfxAHn *hn, int alpha, void *dst);
void fn_803D14F0(SfxAHn *hn, int alpha, void *arg);

/* AXRNA: the error and lock helpers (axrna_err.c), the RNA handles (axrna.c) and their A-RAM
 * resources (rnares.c). */
typedef void (*AxrnaErrFunc)(void *obj, const char *msg);

typedef struct AxrnaRes {
    int used;               /* 0x00 */
    unsigned long adr;      /* 0x04: in samples (bytes / 2) */
    unsigned long size;     /* 0x08: in samples */
} AxrnaRes;

/* axrna_err.c */
void fn_803CDAC4(const char *msg);
void fn_803CDB1C(AxrnaErrFunc func, void *obj);
void fn_803CDB30(void);
void fn_803CDB50(void);
/* rnares.c */
unsigned long fn_803CF394(AxrnaRes *res);
unsigned long fn_803CF3AC(AxrnaRes *res);
void fn_803CF3C4(AxrnaRes *res);
AxrnaRes *fn_803CF3D8(void);
void fn_803CF4E0(void);
void fn_803CF64C(void);

#endif
