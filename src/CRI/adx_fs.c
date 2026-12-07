/* CRI ADXF: the ADX file system (0x803C52D8..0x803C6B98, .rodata 0x80515A90..0x80516100; cut in
 * wave 45, share c2, and written in wave 46). Its .rodata holds the "adxf_Xxx" messages (AFS
 * partitions, sector reads, handles); CVFS's banner (0x80516100, after 6 bytes of padding) starts
 * the next file. Wave 46 moved the start up from 0x803C5180: ADXF_Init and ADXF_Finish, the banner
 * and the whole .bss are CRI/adxf_init.c's (they reach the variables through one pooled base,
 * while every function here reaches each variable at its own address, as code that sees them
 * only declared does).
 *
 * An ADXF handle reads sectors of a file (or of a file inside an AFS partition) through an ADX
 * stream into a memory stream joint; a partition is loaded by reading the AFS header's table of
 * file sizes into the caller's partition-information block, in pieces through a temporary buffer
 * (adxf_GetPtStat steps the load). Every API function records its entry and exit in a ring of
 * sixteen trace records (type, entry/exit, a per-type count and three arguments).
 *
 * Written from the retail code. Functions are named from their own messages (adxf_ReadNw32,
 * adxf_GetPtStat); the others keep their fn_ names. Retail keeps the messages of the many API
 * functions the game does not link (ADXF_SetReqRdSct, adxf_GetStat and its neighbours, adxf_Seek
 * with the adxf_Stop it expands, adxf_StopNw, ADXF_ReadNw, adxf_ReadSj32, adxf_SetFileInfoEx):
 * the stand-ins below, which the linker drops, keep them in place.
 * C, built with cflags_cri_sf: retail calls the small functions of this file out of line
 * (fn_803C52D8, fn_803C5A64), so the file is built without automatic inlining, and the helpers it
 * does expand (the handle creation, the stop, the checks, the trace records, the server loop) are
 * inline functions. */
#include "CRI/c2.h"

/* The ADX stream (ADXSTM, earlier files). */
void *fn_803C09D8(void *a, s32 n);              /* create */
void fn_803C0744(void *stm);                    /* destroy */
void fn_803C0478(void *stm, const char *fname, void *dir, s32 ofs, s32 nsct); /* bind a file */
void fn_803C02A0(void *stm);                    /* release the file */
s32 fn_803C0294(void *stm);                     /* status */
s32 fn_803C0258(void *stm);                     /* sectors read */
void fn_803C0018(void *stm);                    /* stop */
void fn_803BFFF0(void *stm, s32 n);
void fn_803BF880(void *stm, void *sj);          /* sets the stream joint */
void fn_803BF918(void *stm, s32 nsct);          /* sectors per request */
void fn_803BF910(void *stm, s32 sw);
void fn_803C0274(void *stm, s32 pos);           /* seek */
void fn_803C014C(void *stm, s32 nsct);          /* starts the read */
void *fn_803CA96C(void *buf, s32 size, s32 x);  /* SJMEM: creates a memory stream joint */
void fn_803BC218(void);                         /* ADX: enters the server lock */
void fn_803BC1F8(void);                         /* ADX: leaves it */
void DCInvalidateRange(void *addr, u32 n);
char *fn_803ACABC(char *dst, const char *src, unsigned long n); /* strncpy */
int fn_803A8DA8(const void *a, const void *b, unsigned long n); /* memcmp */

/* Record the entry and the exit of an API function in the trace ring. */
static inline void adxf_TraceIn(s8 type, s32 a, s32 b, s32 c) {
    AdxfTrc *e;
    lbl_805B361C = lbl_805B361C % 16;
    e = &lbl_805B3640[lbl_805B361C];
    lbl_805B3620[type]++;
    e->type = type;
    e->flag = 0;
    e->cnt = lbl_805B3620[type];
    e->a = a;
    e->b = b;
    e->c = c;
    lbl_805B361C++;
}

static inline void adxf_TraceOut(s8 type, s32 a, s32 b, s32 c) {
    AdxfTrc *e;
    lbl_805B361C = lbl_805B361C % 16;
    e = &lbl_805B3640[lbl_805B361C];
    e->type = type;
    e->flag = 1;
    e->cnt = lbl_805B3620[type];
    e->a = a;
    e->b = b;
    e->c = c;
    lbl_805B361C++;
}
#define ADXF_TRC_IN(t, x, y, z) adxf_TraceIn(t, (s32)(x), (s32)(y), (s32)(z))
#define ADXF_TRC_OUT(t, x, y, z) adxf_TraceOut(t, (s32)(x), (s32)(y), (s32)(z))

/* A little-endian word of the AFS header. */
static inline s32 adxf_Le32(u8 *p) {
    return p[0] | (p[1] << 8) | (p[2] << 16) | (p[3] << 24);
}

long adxf_ReadNw32(AdxfHn *adxf, long nsct, void *buf);
void fn_803C5AE8(AdxfHn *adxf);

/* Invalidates the data cache over a read buffer. */
void fn_803C52D8(void *buf, long size) {
    DCInvalidateRange(buf, size);
}

/* Stand-in, not in the game (the linker drops it): keeps its message in place. */
long ADXF_SetReqRdSct(AdxfHn *adxf, long nsct) {
    if (adxf->stat == 2) {
        fn_803BD09C("E0041201:state is reading(ADXF_SetReqRdSct)");
        return -1;
    }
    adxf->rd_sct = nsct;
    return 0;
}

static inline long adxf_ChkPrmGfr(long ptid, long flid) {
    if (ptid < 0 || ptid >= 256) {
        fn_803BD09C("E9040828:'ptid' is range outside.");
        return -3;
    }
    if (lbl_805B3744[ptid] == NULL) {
        fn_803BD09C("E9040828:'ptid' is range outside.");
        return -3;
    }
    if (flid < 0 || flid >= lbl_805B3744[ptid]->nfile) {
        fn_803BD09C("E9040828:'flid' is range outside.");
        return -3;
    }
    return 0;
}

/* The name, directory, first sector and size of file `flid` of partition `ptid`. */
long fn_803C52F8(long ptid, long flid, char *fname, void **dir, long *ofs, long *nsct) {
    long ret;
    AdxfPtInfo *pt;
    long sum;
    u32 *sz32;
    long i;
    u16 *sz16;
    ret = adxf_ChkPrmGfr(ptid, flid);
    if (ret < 0) {
        *dir = NULL;
        *ofs = -1;
        *nsct = -1;
        return ret;
    }
    pt = lbl_805B3744[ptid];
    if (pt->type == 1) {
        sum = pt->top.l[0];
        sz32 = &pt->top.l[1];
        for (i = 0; i < flid; i++) {
            sum += sz32[i];
        }
        *nsct = sz32[flid];
    } else {
        sum = pt->top.s[0];
        sz16 = &pt->top.s[1];
        for (i = 0; i < flid; i++) {
            sum += sz16[i];
        }
        *nsct = sz16[flid];
    }
    fn_803ACABC(fname, pt->fname, 256);
    *dir = pt->dir;
    *ofs = pt->ofs + sum;
    return ret;
}

/* The same, under the ADX lock. */
long fn_803C5588(long ptid, long flid, char *fname, void **dir, long *ofs, long *nsct) {
    long ret;
    fn_803BC1F4();
    ret = fn_803C52F8(ptid, flid, fname, dir, ofs, nsct);
    fn_803BC1F0();
    return ret;
}

static inline long adxf_GetStat(AdxfHn *adxf) {
    if (adxf == NULL) {
        fn_803BD09C("E9040832:'adxf' is NULL.(adxf_GetStat)");
        return -3;
    }
    return adxf->stat;
}

/* Stand-ins, not in the game (the linker drops them): they keep their messages in place. */
long ADXF_GetStat(AdxfHn *adxf) {
    return adxf_GetStat(adxf);
}

long ADXF_GetNumReadSct(AdxfHn *adxf) {
    if (adxf == NULL) {
        fn_803BD09C("E9040831:'adxf' is NULL.(adxf_GetNumReadSct)");
        return -3;
    }
    return adxf->nread;
}

long ADXF_GetNumReqSct(AdxfHn *adxf) {
    if (adxf == NULL) {
        fn_803BD09C("E9040830:'adxf' is NULL.(adxf_GetNumReqSct)");
        return -3;
    }
    return adxf->rq_sct;
}

long ADXF_GetFsizeSct(AdxfHn *adxf) {
    if (adxf == NULL) {
        fn_803BD09C("E9040828:'adxf' is NULL.(adxf_GetFsizeSct)");
        return -3;
    }
    return adxf->fsize_sct;
}

long ADXF_Tell(AdxfHn *adxf) {
    if (adxf == NULL) {
        fn_803BD09C("E9040827:'adxf' is NULL.(ADXF_Tell)");
        return -3;
    }
    return adxf->pos;
}

/* Gives a handle's stream joint back once its read has ended. */
static inline void adxf_FreeSj(AdxfHn *adxf) {
    AdxfSj *sj;
    if (adxf->sj != NULL && adxf->stopnw == 0) {
        if (lbl_805B3740 == 1) {
            fn_803C52D8(adxf->buf, adxf->bufsize);
        }
        sj = adxf->sj;
        adxf->sj = NULL;
        sj->vtbl->f[3](sj);
    }
}

static inline void adxf_Stop(AdxfHn *adxf) {
    ADXF_TRC_IN(5, adxf, -1, -1);
    if (adxf == NULL) {
        fn_803BD09C("E9040822:'adxf' is NULL.(adxf_Stop)");
        return;
    }
    if (adxf->stat == 1) {
        return;
    }
    if (adxf->stat == 3) {
        adxf->stat = 1;
        return;
    }
    if (adxf->stm == NULL) {
        fn_803BD09C("E9040823:'adxf->stm' is NULL.(adxf_Stop)");
        return;
    }
    fn_803C0018(adxf->stm);
    fn_803BC218();
    adxf->nread = fn_803C0258(adxf->stm) - adxf->pos;
    adxf_FreeSj(adxf);
    adxf->stat = 1;
    fn_803BC1F8();
    ADXF_TRC_OUT(5, adxf, -1, -1);
}

long adxf_Seek(AdxfHn *adxf, long pos, long type) {
    if (adxf == NULL) {
        fn_803BD09C("E9040825:'adxf' is NULL.(adxf_Seek)");
        return -3;
    }
    adxf_Stop(adxf);
    if (type == 0) {
        adxf->pos = pos;
    } else {
        fn_803BD09C("E9040826:'type' is illigal.(adxf_Seek)");
        return -3;
    }
    return adxf->pos;
}

long adxf_StopNw(AdxfHn *adxf) {
    if (adxf == NULL) {
        fn_803BD09C("E2092301:'adxf' is NULL.(adxf_StopNw)");
        return -3;
    }
    if (adxf->stm == NULL) {
        fn_803BD09C("E2092302:'adxf->stm' is NULL.(adxf_StopNw)");
        return -3;
    }
    adxf->stopping = 1;
    return 0;
}

/* ADXF_ExecServer: follows the reads of the handles. */
static inline void adxf_ExecServer(void) {
    AdxfHn *adxf;
    long i;
    adxf = lbl_805B3B44;
    for (i = 0; i < 16; i++, adxf++) {
        if (adxf->used == 1) {
            if (adxf->stat == 2) {
                adxf->stat = fn_803C0294(adxf->stm);
                adxf->nread = fn_803C0258(adxf->stm) - adxf->pos;
                if (adxf->stat == 3 || adxf->stat == 4) {
                    adxf->pos += adxf->nread;
                    adxf_FreeSj(adxf);
                }
            }
            if (adxf->stopping == 1 && fn_803C0294(adxf->stm) == 1) {
                adxf->nread = fn_803C0258(adxf->stm) - adxf->pos;
                adxf_FreeSj(adxf);
                adxf->stat = 1;
                adxf->stopping = 0;
            }
        }
    }
}

void fn_803C55F0(void) {
    fn_803BC1F4();
    fn_803BC218();
    adxf_ExecServer();
    fn_803BC1F8();
    fn_803BC1F0();
}

static inline long adxf_ReadNw(AdxfHn *adxf, long nsct, void *buf) {
    if ((u32)buf & 31) {
        fn_803BD09C("E0120401:'buf' isn't 32byte alignment.(adxf_ReadNw)");
        return -3;
    }
    return adxf_ReadNw32(adxf, nsct, buf);
}

/* Stand-in, not in the game (the linker drops it): keeps its message in place. */
long ADXF_ReadNw(AdxfHn *adxf, long nsct, void *buf) {
    return adxf_ReadNw(adxf, nsct, buf);
}

/* Starts reading `nsct` sectors from the handle's position into the stream joint. */
static inline long adxf_ReadSj(AdxfHn *adxf, long nsct, void *sj) {
    long ret;
    if (fn_803C0294(adxf->stm) != 1) {
        fn_803C0018(adxf->stm);
    }
    fn_803BC218();
    adxf->rq_ofs = adxf->ofs + adxf->pos;
    adxf->rq_sct = (nsct < adxf->fsize_sct - adxf->pos) ? nsct : adxf->fsize_sct - adxf->pos;
    ret = 0;
    adxf->nread = 0;
    if (adxf->rq_sct == 0) {
        adxf->stat = 3;
    } else {
        fn_803BFFF0(adxf->stm, -1);
        fn_803BF880(adxf->stm, sj);
        fn_803BF918(adxf->stm, adxf->rd_sct);
        adxf->stat = 2;
        adxf->stopping = 0;
        fn_803BF910(adxf->stm, 0);
        fn_803C0274(adxf->stm, adxf->pos);
        fn_803C014C(adxf->stm, adxf->rq_sct);
        ret = adxf->rq_sct;
    }
    fn_803BC1F8();
    return ret;
}

/* adxf_ReadNw32: reads `nsct` sectors into `buf` (32-byte aligned) without waiting. */
long adxf_ReadNw32(AdxfHn *adxf, long nsct, void *buf) {
    long size;
    long ret;
    AdxfSj *sj;
    ADXF_TRC_IN(4, adxf, nsct, buf);
    if (adxf == NULL) {
        fn_803BD09C("E9040816:'adxf' is NULL.(adxf_ReadNw32)");
        return -3;
    }
    if (nsct < 0) {
        fn_803BD09C("E9040817:'nsct' is negative.(adxf_ReadNw32)");
        return -3;
    }
    if (buf == NULL) {
        fn_803BD09C("E9040818:'buf' is NULL.(adxf_ReadNw32)");
        return -3;
    }
    if (adxf->stat == 2) {
        return 0;
    }
    if (adxf->sj != NULL) {
        fn_803BD09C("E9040821:'sj' must be NULL.(adxf_ReadNw32)");
        return -1;
    }
    size = nsct << 11;
    sj = fn_803CA96C(buf, size, 0);
    if (sj == NULL) {
        return -2;
    }
    fn_803BC218();
    adxf->buf = buf;
    adxf->bufsize = size;
    adxf->sj = sj;
    if (lbl_805B3740 == 1) {
        fn_803C52D8(adxf->buf, adxf->bufsize);
    }
    ret = adxf_ReadSj(adxf, nsct, adxf->sj);
    if (ret <= 0) {
        fn_803BC218();
        if (adxf->sj != NULL) {
            adxf->sj->vtbl->f[3](adxf->sj);
            adxf->sj = NULL;
        }
        fn_803BC1F8();
    }
    adxf->stopnw = 0;
    fn_803BC1F8();
    ADXF_TRC_OUT(4, adxf, nsct, buf);
    return ret;
}

/* Stand-in, not in the game (the linker drops it): keeps its messages in place. */
long adxf_ReadSj32(AdxfHn *adxf, long nsct, void *sj) {
    if (adxf == NULL) {
        fn_803BD09C("E9040811:'adxf' is NULL.(adxf_ReadSj32)");
        return -3;
    }
    if (nsct < 0) {
        fn_803BD09C("E9040812:'nsct'is negative.(adxf_ReadSj32)");
        return -3;
    }
    if (sj == NULL) {
        fn_803BD09C("E9040813:'sj'is NULL.(adxf_ReadSj32)");
        return -3;
    }
    return adxf_ReadSj(adxf, nsct, sj);
}

/* Closes every open handle. */
void fn_803C5A64(void) {
    long i;
    for (i = 0; i < 16; i++) {
        if (lbl_805B3B44[i].used == 1) {
            fn_803C5AE8(&lbl_805B3B44[i]);
        }
    }
}

/* ADXF_CloseAll. */
void fn_803C5AC0(void) {
    fn_803BC1F4();
    fn_803C5A64();
    fn_803BC1F0();
}

/* ADXF_Close. */
void fn_803C5AE8(AdxfHn *adxf) {
    void *stm;
    ADXF_TRC_IN(3, adxf, -1, -1);
    if (adxf == NULL) {
        return;
    }
    if (adxf->stat == 2) {
        adxf_Stop(adxf);
    }
    if (adxf->stm != NULL) {
        adxf->used = 0;
        stm = adxf->stm;
        adxf->stm = NULL;
        fn_803C02A0(stm);
        fn_803C0744(stm);
    }
    memset(adxf, 0, sizeof(AdxfHn));
    ADXF_TRC_OUT(3, adxf, -1, -1);
}

static inline AdxfHn *adxf_CreateAdxFs(void) {
    AdxfHn *adxf = NULL;
    long i;
    for (i = 0; i < 16; i++) {
        if (lbl_805B3B44[i].used == 0) {
            adxf = &lbl_805B3B44[i];
            break;
        }
    }
    if (adxf == NULL) {
        fn_803BD09C("E04041201:not enough ADXF handle (adxf_CreateAdxFs)");
        return NULL;
    }
    if ((adxf->stm = fn_803C09D8(NULL, 0x100)) == NULL) {
        fn_803BD09C("E02111001:can't create stm handle (adxf_CreateAdxFs)");
        return NULL;
    }
    adxf->stat = 1;
    adxf->rq_ofs = 0;
    adxf->rq_sct = 0;
    adxf->nread = 0;
    adxf->rd_sct = 0x200;
    adxf->stopnw = 0;
    adxf->sj = NULL;
    adxf->stopping = 0;
    adxf->used = 1;
    return adxf;
}

static inline long adxf_BindFile(AdxfHn *adxf, const char *fname, void *dir, long ofs, long nsct) {
    adxf->ofs = ofs;
    adxf->dir = dir;
    adxf->fname = fname;
    adxf->fnsct = nsct;
    adxf->fofs = ofs;
    adxf->pos = 0;
    fn_803C0478(adxf->stm, adxf->fname, adxf->dir, adxf->fofs, adxf->fnsct);
    if (fn_803C0294(adxf->stm) == 4) {
        fn_803C02A0(adxf->stm);
        return -1;
    }
    adxf->fsize_sct = nsct;
    adxf->fsize = nsct << 11;
    return 0;
}

/* ADXF_OpenAfs: opens file `flid` of partition `ptid`. */
AdxfHn *fn_803C5DC4(long ptid, long flid) {
    AdxfHn *adxf;
    char fname[256];
    void *dir;
    long ofs;
    long nsct;
    long ret;
    ADXF_TRC_IN(2, ptid, flid, -1);
    adxf = adxf_CreateAdxFs();
    if (adxf != NULL) {
        if (fn_803C52F8(ptid, flid, fname, &dir, &ofs, &nsct) < 0) {
            ret = -3;
        } else {
            adxf->ofs = ofs;
            adxf->dir = dir;
            adxf->fname = lbl_805B3744[ptid]->fname;
            adxf->fnsct = nsct;
            adxf->fofs = ofs;
            adxf->pos = 0;
            fn_803C0478(adxf->stm, adxf->fname, adxf->dir, adxf->fofs, adxf->fnsct);
            if (fn_803C0294(adxf->stm) == 4) {
                fn_803C02A0(adxf->stm);
                ret = -1;
            } else {
                adxf->fsize_sct = nsct;
                adxf->fsize = nsct << 11;
                ret = 0;
            }
        }
        if (ret < 0) {
            fn_803C5AE8(adxf);
            adxf = NULL;
        }
    }
    ADXF_TRC_OUT(2, ptid, flid, -1);
    return adxf;
}

/* ADXF_OpenFileEx: opens `nsct` sectors of a file from sector `ofs`. */
AdxfHn *fn_803C6074(const char *fname, void *dir, long ofs, long nsct) {
    AdxfHn *adxf;
    ADXF_TRC_IN(1, fname, dir, -1);
    adxf = adxf_CreateAdxFs();
    if (adxf != NULL) {
        if (adxf_BindFile(adxf, fname, dir, ofs, nsct) < 0) {
            fn_803C5AE8(adxf);
            adxf = NULL;
        }
    }
    ADXF_TRC_OUT(1, fname, dir, -1);
    return adxf;
}

/* Stand-in, not in the game (the linker drops it): keeps its message in place. */
long adxf_SetFileInfoEx(AdxfHn *adxf, const char *fname, void *dir, long ofs, long nsct) {
    if (fname == NULL) {
        fn_803BD09C("E9081901:illigal parameter fname=null.(adxf_SetFileInfoEx)");
        return -3;
    }
    return adxf_BindFile(adxf, fname, dir, ofs, nsct);
}

void fn_803C6760(void);

/* adxf_GetPtStat: steps the load of partition `ptid` and returns its state. */
long adxf_GetPtStat(long ptid) {
    u16 *sz16 = NULL;
    u16 *top16 = NULL;
    u32 *sz32 = NULL;
    u32 *top32 = NULL;
    AdxfPtInfo *pt;
    long st;
    long n;
    long i;
    long end;
    long sct;
    u8 *p;
    if (ptid != lbl_805B3610) {
        fn_803BD09C("E0041303:illigal parameter 'ptid'.(adxf_GetPtStat)");
        return -3;
    }
    if (lbl_805B3614 == NULL && lbl_805B3610 != -1) {
        return lbl_805B360C;
    }
    lbl_805B360C = adxf_GetStat(lbl_805B3614);
    if (lbl_805B360C != 3) {
        return lbl_805B360C;
    }
    pt = lbl_805B3744[ptid];
    if (pt->type == 1) {
        top32 = pt->top.l;
        sz32 = top32 + 1;
    } else {
        top16 = pt->top.s;
        sz16 = top16 + 1;
    }
    if (pt->nfile == 0) {
        if (fn_803A8DA8(lbl_805B3F88, "AFS", 3) != 0) {
            fn_803BD09C("E0040701:Illigal format(not AFS).(adxf_GetPtStat)");
            lbl_805B360C = 4;
            fn_803C6760();
            return lbl_805B360C;
        }
        p = (u8 *)lbl_805B3F88 + 4;
        n = adxf_Le32(p);
        if (n > 0x10000) {
            fn_803BD09C("E0040702:Illigal number of file.(adxf_GetPtStat)");
            lbl_805B360C = 4;
            fn_803C6760();
            return lbl_805B360C;
        }
        pt->nfile = pt->nfile16 = n;
        if (pt->type == 1) {
            pt->size = ((pt->nfile + 1) * 4 + 0x11C) & ~3;
        } else {
            pt->size = ((pt->nfile + 1) * 2 + 0x11A) & ~3;
        }
        if (pt->type == 1) {
            p = (u8 *)lbl_805B3F88 + 8;
            *top32 = adxf_Le32(p) / 2048;
        } else {
            p = (u8 *)lbl_805B3F88 + 8;
            *top16 = adxf_Le32(p) / 2048;
        }
        i = 3;
    } else {
        i = 1;
    }
    end = (lbl_805B3F8C << 11) / 4;
    for (; i < end; i += 2) {
        if (pt->type == 1) {
            p = (u8 *)lbl_805B3F88 + i * 4;
            n = adxf_Le32(p);
            sct = n / 2048;
            if (n % 2048 > 0) {
                sct++;
            }
            sz32[lbl_805B3618++] = sct;
        } else {
            p = (u8 *)lbl_805B3F88 + i * 4;
            n = adxf_Le32(p);
            sct = n / 2048;
            if (n % 2048 > 0) {
                sct++;
            }
            if (sct & 0xFFFF0000) {
                fn_803BD09C("E2122501:AFS file has 128MB or more of inside file.(adxf_GetPtStat)");
                lbl_805B360C = 4;
                fn_803C6760();
                return lbl_805B360C;
            }
            sz16[lbl_805B3618++] = sct;
        }
        if (lbl_805B3618 >= pt->nfile) {
            lbl_805B360C = 3;
            fn_803C6760();
            break;
        }
    }
    if (i >= end) {
        if (adxf_ReadNw(lbl_805B3614, lbl_805B3F8C, lbl_805B3F88) < 0) {
            lbl_805B360C = 4;
            fn_803C6760();
        } else {
            lbl_805B360C = lbl_805B3614->stat;
        }
    }
    return lbl_805B360C;
}

/* ADXF_GetPtStat. */
long fn_803C6720(long ptid) {
    long ret;
    fn_803BC1F4();
    ret = adxf_GetPtStat(ptid);
    fn_803BC1F0();
    return ret;
}

/* Ends a partition load: closes its handle. */
void fn_803C6760(void) {
    fn_803C5AE8(lbl_805B3614);
    lbl_805B3614 = NULL;
    lbl_805B3618 = 0;
    lbl_805B3F8C = 0;
}

static inline long adxf_ChkPrmPt(long ptid, void *ptinfo) {
    if (ptid < 0 || ptid >= 256) {
        fn_803BD09C("E9040801:partition ID is range outside.(adxf_ChkPrmPt)");
        return -3;
    }
    if (ptinfo == NULL) {
        fn_803BD09C("E9040802:'ptinfo' is NULL.(adxf_ChkPrmPt)");
        return -3;
    }
    return 0;
}

/* Starts loading partition `ptid` from an AFS file (a file of partition `afs_ptid`, or `fname`). */
long fn_803C67A8(long ptid, long afs_ptid, long afs_flid, const char *fname, void *dir, long ofs,
                 long nsct, AdxfPtInfo *ptinfo, void *tmpbuf, long tbsize, long type) {
    long ret;
    long fofs;
    long fnsct;
    if (lbl_805B360C == 2) {
        fn_803BD09C("E20040917 : It is impossible to load AFS files in parallel.");
        return -1;
    }
    if (lbl_805B3614 != NULL) {
        fn_803C5AE8(lbl_805B3614);
        lbl_805B3614 = NULL;
    }
    lbl_805B3610 = -1;
    lbl_805B360C = 1;
    if (tmpbuf == NULL) {
        fn_803BD09C("E1110701:'tmpbuf' is null.(load partition)");
        lbl_805B360C = 4;
        return -3;
    }
    if (tbsize <= 0) {
        fn_803BD09C("E1110702:'tbsize' <= 0.(load partition)");
        lbl_805B360C = 4;
        return -3;
    }
    ret = adxf_ChkPrmPt(ptid, ptinfo);
    if (ret < 0) {
        lbl_805B360C = 4;
        return ret;
    }
    if (lbl_805B3610 >= 0) {
        fn_803BD09C("E0042401:multi-load partition.(load partition)");
        lbl_805B360C = 4;
        return -1;
    }
    lbl_805B360C = 2;
    lbl_805B3610 = ptid;
    lbl_805B3618 = 0;
    memset(ptinfo, 0, sizeof(AdxfPtInfo));
    lbl_805B3744[ptid] = ptinfo;
    ptinfo->x00 = 0;
    if (fname == NULL) {
        lbl_805B3614 = fn_803C5DC4(afs_ptid, afs_flid);
        if (lbl_805B3614 == NULL) {
            fn_803BD09C("E9040804:can't open file.(load partition)");
            lbl_805B360C = 4;
            return -1;
        }
        ret = fn_803C52F8(afs_ptid, afs_flid, ptinfo->fname, &dir, &fofs, &fnsct);
        if (ret < 0) {
            lbl_805B360C = 4;
            return ret;
        }
        ptinfo->ofs = fofs;
    } else {
        lbl_805B3614 = fn_803C6074(fname, dir, ofs, nsct);
        if (lbl_805B3614 == NULL) {
            fn_803BD09C("E9040804:can't open file.(load partition)");
            lbl_805B360C = 4;
            return -1;
        }
        fn_803ACABC(ptinfo->fname, fname, 256);
        ptinfo->ofs = ofs;
    }
    ptinfo->dir = dir;
    ptinfo->x0E = 0;
    ptinfo->type = type;
    lbl_805B3F88 = tmpbuf;
    lbl_805B3F8C = tbsize / 2048;
    ret = adxf_ReadNw(lbl_805B3614, lbl_805B3F8C, tmpbuf);
    if (ret < 0) {
        fn_803C5AE8(lbl_805B3614);
        lbl_805B360C = 4;
        return ret;
    }
    ptinfo->nfile = 0;
    return 0;
}

/* ADXF_LoadPartitionNw: loads partition `ptid` from the AFS file `fname`, through the file's own
 * buffer. */
long fn_803C6AF0(long ptid, const char *fname, void *dir, void *ptinfo) {
    long ret;
    fn_803BC1F4();
    ret = fn_803C67A8(ptid, 0, 0, fname, dir, 0, 0xFFFFF, ptinfo,
                      (void *)(((u32)lbl_805B3F90 + 32) & ~31), 0x800, 0);
    fn_803BC1F0();
    return ret;
}
