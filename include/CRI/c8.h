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
    void *reserved18[3];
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

/* @@PLY begin (generated) */
typedef struct MwPly {
    Sint32 used;                                /* 0x000 */
    Sint32 stat;                                /* 0x004 */
    char pad008[0x10];
    Sint32 f018;                                /* 0x018 */
    char pad01C[0x20];
    void *sfd;                                  /* 0x03C: the SFD handle */
    void *adxt;                                 /* 0x040 */
    char pad044[0x4];
    void *sj;                                   /* 0x048 */
    char pad04C[0x8];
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
    char pad0AC[0x8];
    Sint32 nHdr;                                /* 0x0B4 */
    Sint32 f0B8;                                /* 0x0B8 */
    Sint32 hdrIdx;                              /* 0x0BC */
    MwHdrEnt hdr[8];                            /* 0x0C0 */
    char f160[0x18];                            /* 0x160 */
    void *f178;                                 /* 0x178 */
    char pad17C[0x14];
    Sint32 f190;                                /* 0x190 */
    char pad194[0x10];
    char *fname;                                /* 0x1A4 */
    char pad1A8[0x4];
    Sint32 reqStart;                            /* 0x1AC */
    Sint32 f1B0;                                /* 0x1B0 */
    Sint32 f1B4;                                /* 0x1B4 */
    Sint32 f1B8;                                /* 0x1B8 */
    MwObj *obj1BC;                              /* 0x1BC */
    char pad1C0[0xC0];
    MwStm stm;                                  /* 0x280 */
    char pad298[0xC];
    Sint32 frmApi;                              /* 0x2A4: 1 once the get/rel frame API is used */
} MwPly;

typedef struct MwsfdWork {
    char pad000[0x10];
    Sint32 f010;                                /* 0x010 */
    char pad014[0x10];
    Sint32 busy;                                /* 0x024 */
    char pad028[0x10];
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
