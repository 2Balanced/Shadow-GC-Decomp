/* Types and externals shared by the CRI files of share c2 (wave 45, 0x803C3C54..0x803CBD04):
 * the ADX decoder handles, ADXGC/ADXGCSDK, the ADX decoders, ADXF, CVFS, LSC, the stream joints
 * (SJ) and SVM. Private to this share; the CRI headers of the other shares are unified later.
 * Written from the retail binary only. */
#ifndef CRI_C2_H
#define CRI_C2_H

typedef signed char s8;
typedef unsigned char u8;
typedef signed short s16;
typedef unsigned short u16;
typedef signed long s32;
typedef unsigned long u32;

#ifndef NULL
#define NULL 0
#endif

void *memset(void *dst, int c, unsigned long n);
void *memcpy(void *dst, const void *src, unsigned long n);
char *strcpy(char *dst, const char *src);
char *strcat(char *dst, const char *src);
unsigned long strlen(const char *s);
int sprintf(char *dst, const char *fmt, ...);

/* The ADX library's lock and its error report (earlier ADX files). */
void fn_803BC1F0(void); /* leaves the ADX critical section */
void fn_803BC1F4(void); /* enters it */
void fn_803BD09C(const char *msg); /* reports an ADX error */

/* LSC, the loading stream controller (CRI/lsc_api.c, CRI/lsc.c). */
typedef struct {
    s32 id;         /* 0x00 */
    char *fname;    /* 0x04 */
    u32 sum;        /* 0x08: sum of the name's characters */
    s32 ofs;        /* 0x0C */
    s32 x10;        /* 0x10 */
    s32 x14;        /* 0x14 */
    s32 stat;       /* 0x18: 0 queued, 1 reading, 2 done */
    s32 nread;      /* 0x1C */
} LscStm;

typedef struct {
    s8 used;        /* 0x00 */
    s8 stat;        /* 0x01: 0 stop, 1 wait, 2 exec, 3 error */
    s8 reading;     /* 0x02 */
    s8 cbflag;      /* 0x03 */
    s8 pause;       /* 0x04 */
    s8 pad5[3];
    void *sj;       /* 0x08 */
    s32 x0C;
    s32 x10;
    s32 minval;     /* 0x14 */
    s32 bufsize;    /* 0x18 */
    s32 widx;       /* 0x1C */
    s32 ridx;       /* 0x20 */
    s32 nstm;       /* 0x24 */
    void *stm;      /* 0x28: the ADX stream that reads */
    s32 x2C;
    s32 x30;
    s32 x34;
    LscStm stms[16]; /* 0x38 */
} Lsc;

typedef void (*LscErrFunc)(void *obj, const char *msg);

/* The stream joints (CRI/sj_mem.c, CRI/sj_rbf.c). */
typedef struct {
    u32 data1;
    u16 data2;
    u16 data3;
    u8 data4[8];
} SjUuid;

typedef struct {
    s8 *data;
    s32 len;
} SjChunk;

typedef void (*SjErrFunc)(void *obj, s32 code);

/* ADXF, the ADX file system (CRI/adxf_init.c defines its variables, CRI/adx_fs.c uses them). */
typedef struct {
    struct {
        void (*f[16])(void *sj);
    } *vtbl;
} AdxfSj;

typedef struct {
    s8 used;            /* 0x00 */
    s8 stat;            /* 0x01: 1 stop, 2 reading, 3 end, 4 error */
    s8 stopnw;          /* 0x02 */
    s8 stopping;        /* 0x03 */
    void *stm;          /* 0x04 */
    AdxfSj *sj;         /* 0x08 */
    s32 fsize_sct;      /* 0x0C */
    s32 fsize;          /* 0x10 */
    s32 pos;            /* 0x14 */
    s32 rq_ofs;         /* 0x18 */
    s32 rq_sct;         /* 0x1C */
    s32 nread;          /* 0x20 */
    void *buf;          /* 0x24 */
    s32 bufsize;        /* 0x28 */
    s32 rd_sct;         /* 0x2C */
    s32 ofs;            /* 0x30 */
    void *dir;          /* 0x34 */
    const char *fname;  /* 0x38 */
    s32 fofs;           /* 0x3C */
    s32 fnsct;          /* 0x40 */
} AdxfHn;

typedef struct {
    s32 x00;            /* 0x000 */
    s32 size;           /* 0x004: bytes the block needs for the file table */
    s32 nfile;          /* 0x008 */
    u16 nfile16;        /* 0x00C */
    u8 x0E;             /* 0x00E */
    s8 type;            /* 0x00F: 1 = 32-bit file sizes, else 16-bit */
    char fname[256];    /* 0x010 */
    void *dir;          /* 0x110 */
    s32 ofs;            /* 0x114 */
    union {
        u32 l[1];
        u16 s[2];
    } top;              /* 0x118: the first file's sector, then each file's size in sectors */
} AdxfPtInfo;

typedef struct {
    s8 type;
    s8 flag;            /* 0 entry, 1 exit */
    u16 cnt;
    s32 a;
    s32 b;
    s32 c;
} AdxfTrc;

extern s32 lbl_805B3608;
extern s32 lbl_805B360C;
extern s32 lbl_805B3610;
extern AdxfHn *lbl_805B3614;
extern s32 lbl_805B3618;
extern s32 lbl_805B361C;
extern u16 lbl_805B3620[16];
extern AdxfTrc lbl_805B3640[16];
extern s32 lbl_805B3740;
extern AdxfPtInfo *lbl_805B3744[256];
extern AdxfHn lbl_805B3B44[16];
extern const char *lbl_805B3F84;
extern void *lbl_805B3F88;
extern s32 lbl_805B3F8C;
extern u8 lbl_805B3F90[0x2080];

void fn_803C5AC0(void); /* ADXF_CloseAll (CRI/adx_fs.c) */

#endif
