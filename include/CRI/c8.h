/* Types shared by the CRI files of share c8 (0x804021BC..0x8040ABC8: the GC timer/math helpers, the
 * MWSFD player library and CFT). Private to this share until the CRI headers are unified. */
#ifndef CRI_C8_H
#define CRI_C8_H

typedef signed char Sint8;
typedef unsigned char Uint8;
typedef signed short Sint16;
typedef unsigned short Uint16;
typedef signed long Sint32;
typedef unsigned long Uint32;
typedef signed long long Sint64;
typedef unsigned long long Uint64;
typedef float Float32;
typedef double Float64;

#ifndef NULL
#define NULL 0
#endif

/* The C library functions the files call (MSL). */
typedef unsigned long size_t;
void *memset(void *dst, int c, size_t n);
void *memcpy(void *dst, const void *src, size_t n);
size_t strlen(const char *s);
char *strcpy(char *dst, const char *src);
int sprintf(char *s, const char *format, ...);

/* The compiler's variable-argument list (as MSL's stdarg.h has it). */
#ifndef CRI_C8_VA_LIST
#define CRI_C8_VA_LIST
void *__va_arg(void *ap, int type);
typedef struct __va_list_struct {
    char gpr;
    char fpr;
    char reserved[2];
    char *input_arg_area;
    char *reg_save_area;
} va_list[1];
#define va_start(ap, fmt) ((void)fmt, __builtin_va_info(&ap))
#define va_arg(ap, t) (*((t *)__va_arg(ap, 1)))
#define va_end(ap) ((void)0)
#endif
int vsprintf(char *s, const char *format, va_list arg);

/* MWSFD: the stream interface (mwstm.c). */
typedef struct MwStmIf {
    void *reserved0;
    void (*release)(void);                      /* 0x04: called when the last user goes */
    void *reserved8;
    void *reservedC;
    void (*destroy)(void *stm);                 /* 0x10 */
    void (*start)(void *hn, void *arg);         /* 0x14 */
    void (*stop)(void *hn);                     /* 0x18 */
    Sint32 (*getStat)(void *hn);                /* 0x1C */
    void *reserved20;
    void (*func24)(void *hn, Sint32 arg);       /* 0x24 */
    void (*func28)(void *hn, Sint32 arg);       /* 0x28 */
    Sint32 (*func2C)(void *hn);                 /* 0x2C */
} MwStmIf;

typedef struct MwObjVtbl {
    void *reserved[3];
    void (*destroy)(void *obj);                 /* 0x0C */
    void *reserved10;
    void (*reset)(void *obj);                   /* 0x14 */
    Sint32 (*getChunk)(void *obj, Sint32 id, Sint32 len, void *ck);  /* 0x18 */
    void *reserved1C;
    void (*putChunk)(void *obj, Sint32 id, void *ck);  /* 0x20 */
    Sint32 (*query)(void *obj, Sint32 what);    /* 0x24 */
} MwObjVtbl;

typedef struct MwObj {
    MwObjVtbl *vtbl;
} MwObj;

typedef struct MwStm {
    Sint32 used;                                /* 0x00 */
    Sint32 reserved4;
    Sint32 reserved8;
    MwObj *obj;                                 /* 0x0C */
    void *sj;                                   /* 0x10 */
    void *hn;                                   /* 0x14 */
} MwStm;

typedef struct MwStmLib {
    MwStmIf *funcs;
    Sint32 nuser;
} MwStmLib;

/* MWSFD: the player handle (MWPLY) and the library work area. */
typedef void (*MwsfdCb)(void *arg);

/* One record of the picture headers seen in the stream (mwsffrm.c). */
typedef struct MwHdrEnt {
    Sint32 valid;
    Sint32 no;
    Sint32 gopTop;
    Sint32 tmpRef;
    Sint32 type;
} MwHdrEnt;

/* The creation parameters (mwPlyCreateSofdec, mwPlyCalcWorkCprmSfd; 0x30 bytes). */
typedef struct MwsfdCrePrm {
    Sint32 ftype;                               /* 0x00 */
    Sint32 f04;                                 /* 0x04 */
    Sint32 f08;                                 /* 0x08 */
    Sint32 f0C;                                 /* 0x0C */
    Sint32 nfrm;                                /* 0x10: the frame pool (14 at most) */
    Sint32 f14;                                 /* 0x14 */
    void *work;                                 /* 0x18 */
    Uint32 wksize;                              /* 0x1C */
    Sint32 compo;                               /* 0x20 */
    Sint32 bufFmt;                              /* 0x24 */
    Sint32 f28;                                 /* 0x28 */
    Sint32 f2C;                                 /* 0x2C */
} MwsfdCrePrm;

/* @@PLY begin (generated) */
typedef struct MwPly {
    Sint32 used;                                /* 0x000 */
    Sint32 stat;                                /* 0x004 */
    MwsfdCrePrm cprm;                           /* 0x008: the creation parameters */
    char pad038[0x4];
    void *sfd;                                  /* 0x03C: the SFD handle */
    void *adxt;                                 /* 0x040 */
    char pad044[0x4];
    void *sj;                                   /* 0x048 */
    Sint32 f04C;                                /* 0x04C */
    Sint32 f050;                                /* 0x050 */
    Sint32 f054;                                /* 0x054 */
    char pad058[0x4];
    Sint32 busy;                                /* 0x05C */
    Sint32 inSvr;                               /* 0x060 */
    Sint32 inDec;                               /* 0x064 */
    Sint32 playing;                             /* 0x068 */
    char pad06C[0x4];
    Sint8 f070;                                 /* 0x070 */
    Sint8 f071;                                 /* 0x071 */
    Sint8 f072;                                 /* 0x072 */
    char pad073[0x5];
    void *curFrm;                               /* 0x078: the frame got last */
    Sint32 nGetFrm;                             /* 0x07C */
    Sint32 nRelFrm;                             /* 0x080 */
    Sint32 nSkipFrm;                            /* 0x084 */
    Sint32 f088;                                /* 0x088 */
    Sint32 f08C;                                /* 0x08C */
    Sint32 f090;                                /* 0x090 */
    Sint32 f094;                                /* 0x094 */
    Sint32 f098;                                /* 0x098 */
    Sint32 f09C;                                /* 0x09C */
    Sint32 f0A0;                                /* 0x0A0 */
    Sint32 f0A4;                                /* 0x0A4 */
    void *sfx;                                  /* 0x0A8 */
    void *sfxWk;                                /* 0x0AC */
    Sint32 sfxWkSize;                           /* 0x0B0 */
    Sint32 nHdr;                                /* 0x0B4 */
    Sint32 f0B8;                                /* 0x0B8 */
    Sint32 hdrIdx;                              /* 0x0BC */
    MwHdrEnt hdr[8];                            /* 0x0C0 */
    char f160[0x18];                            /* 0x160 */
    void *f178;                                 /* 0x178 */
    MwObj *addInfSj;                            /* 0x17C: the additional-information SJ */
    void *f180;                                 /* 0x180 */
    Sint32 f184;                                /* 0x184 */
    void *f188;                                 /* 0x188 */
    char pad18C[0x4];
    Sint32 f190;                                /* 0x190 */
    Sint32 f194;                                /* 0x194 */
    char *f198;                                 /* 0x198 */
    Sint32 f19C;                                /* 0x19C */
    char pad1A0[0x4];
    char *fname;                                /* 0x1A4 */
    Sint32 fnameLen;                            /* 0x1A8: the size of the file name buffer */
    Sint32 reqStart;                            /* 0x1AC */
    Sint32 f1B0;                                /* 0x1B0 */
    Sint32 f1B4;                                /* 0x1B4 */
    Sint32 f1B8;                                /* 0x1B8 */
    MwObj *obj1BC;                              /* 0x1BC */
    MwObj *sj1C0;                               /* 0x1C0 */
    Sint32 f1C4;                                /* 0x1C4 */
    Sint32 f1C8;                                /* 0x1C8 */
    Sint32 f1CC;                                /* 0x1CC */
    Sint32 f1D0;                                /* 0x1D0 */
    Sint32 f1D4;                                /* 0x1D4 */
    Sint32 f1D8;                                /* 0x1D8 */
    Sint32 f1DC;                                /* 0x1DC */
    MwObj *sj1E0;                               /* 0x1E0 */
    Sint32 f1E4;                                /* 0x1E4 */
    Sint32 f1E8;                                /* 0x1E8 */
    char *wkBuf;                                /* 0x1EC: the work area of the creation parameters */
    Uint32 wkSize;                              /* 0x1F0 */
    char *wkPtr;                                /* 0x1F4 */
    Uint32 wkUsed;                              /* 0x1F8 */
    Sint32 nAlloc;                              /* 0x1FC */
    void *alloc[32];                            /* 0x200: what MWSFD_Malloc handed out */
    MwStm stm;                                  /* 0x280 */
    char pad298[0x8];
    Sint32 f2A0;                                /* 0x2A0 */
    Sint32 frmApi;                              /* 0x2A4: 1 once the get/rel frame API is used */
} MwPly;

typedef struct MwsfdWork {
    Sint32 f000;                                /* 0x000 */
    Float32 rate;                               /* 0x004 */
    Sint32 f008;                                /* 0x008 */
    Sint32 f00C;                                /* 0x00C */
    Sint32 f010;                                /* 0x010 */
    char pad014[0x10];
    Sint32 busy;                                /* 0x024 */
    void *(*malloc)(void *obj, Sint32 size);    /* 0x028 */
    void (*free)(void *obj, void *p);           /* 0x02C */
    void *mobj;                                 /* 0x030 */
    char pad034[0x4];
    Sint32 f038;                                /* 0x038 */
    Sint32 f03C;                                /* 0x03C */
    MwsfdCb cb40;                               /* 0x040 */
    void *cbArg44;                              /* 0x044 */
    MwsfdCb cb48;                               /* 0x048 */
    void *cbArg4C;                              /* 0x04C */
    MwsfdCb cb50;                               /* 0x050 */
    void *cbArg54;                              /* 0x054 */
    Sint32 lock58;                              /* 0x058 */
    Sint32 lock5C;                              /* 0x05C */
    char pad060[0x8];
    Sint32 err;                                 /* 0x068 */
    MwPly ply[8];                               /* 0x06C */
} MwsfdWork;
/* @@PLY end */


#endif
