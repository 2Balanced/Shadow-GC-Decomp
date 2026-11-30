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

#endif
