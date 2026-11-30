/* CRI Sofdec SFD: the transfer entries' stream-joint (SJ) buffers, error code group 0x04
 * (0xFF0004xx).
 *
 * 0x803EF03C-0x803F05D0 (.bss 0x805CA988-0x805CA990: the two SJ interface tables the init looks
 * up). Each handle holds three transfer entries of 0x74 bytes from +0x1310 (type, use flag, two
 * state flags, the SJ and its creation record, counters); the functions take the handle and an
 * entry index. A 64-bit counter step, the SJ data sizes, flag accessors, two requests forwarded to
 * fn_803FDD44, the counters, the readers and writers that take and return SJ chunks, the entry
 * setup (0xFF000408/0xFF000409), the SJ release, the buffer setup of a new handle
 * (0xFF00040A/0xFF00040C) and the module's finish and init at the end (called by the library
 * finish and init in CRI/sfd_lib.c). The SJ objects are C "interfaces": a pointer to a function
 * table at +0. Not written yet: the buffer setup fn_803EFE5C (0x6D0 bytes). Open: the entry
 * functions that keep the entry base across the lock call (retail holds hn + i * 0x74 in one
 * register), the SJ chunk readers (scheduling) and fn_803EF03C (registers).
 */
#include <CRI/c6.h>

typedef struct SfdChunk {
    u8 *data;
    s32 len;
} SfdChunk;

typedef struct SfdSj SfdSj;
typedef struct SfdSjIf {
    void *x00;
    void *x04;
    void *x08;
    void (*destroy)(SfdSj *sj);                                 /* 0x0C */
    void *(*getuuid)(SfdSj *sj);                                /* 0x10 */
    void *x14;
    void (*getchunk)(SfdSj *sj, s32 id, s32 n, SfdChunk *ck);   /* 0x18 */
    void (*ungetchunk)(SfdSj *sj, s32 id, SfdChunk *ck);        /* 0x1C */
    void (*putchunk)(SfdSj *sj, s32 id, SfdChunk *ck);          /* 0x20 */
    s32 (*getnum)(SfdSj *sj, s32 id);                           /* 0x24 */
} SfdSjIf;
struct SfdSj {
    SfdSjIf *vt;
};

typedef struct SfdSjInfo {
    SfdChunk c1;
    SfdChunk c2;
    s32 x10;
    s32 x14;
    s32 x18;
} SfdSjInfo;

typedef struct SfdQuad {
    s32 a;
    s32 b;
    s32 c;
    s32 d;
} SfdQuad;

/* The creation record of an entry's buffer. */
typedef struct SfdSjCprm {
    s32 x00;
    SfdSj *sj;          /* 0x04 */
    void *buf;          /* 0x08 */
    s32 size;           /* 0x0C */
    s32 x10;
    s32 x14;
} SfdSjCprm;

typedef struct SfdTrnIo {
    union {
        struct {
            SfdSjCprm cprm; /* 0x00 */
            u32 lo;         /* 0x18 */
            u32 hi;         /* 0x1C */
        } s;
        SfdQuad q[2];
    } u;
    s32 cnt0;           /* 0x20 */
    s32 cnt1;           /* 0x24 */
    u8 x28[0x0C];       /* 0x28 */
} SfdTrnIo;

typedef struct SfdTrnEnt {
    s32 type;           /* 0x00 (handle +0x1310) */
    s32 used;           /* 0x04 */
    s32 fa;             /* 0x08 */
    s32 fb;             /* 0x0C */
    SfdTrnIo io;        /* 0x10 */
    s32 x44;
    s32 x48;
    s32 req;            /* 0x4C */
    u8 pad[0x74 - 0x50];
} SfdTrnEnt;

typedef struct SfdSjHn {
    u8 pad0[0x44];
    s32 x44;            /* 0x44 */
    u8 pad1[0x1310 - 0x48];
    SfdTrnEnt ent[3];   /* 0x1310 */
} SfdSjHn;

void fn_803F1338(void *lock);
void fn_803F1358(void *lock);
s32 fn_803FDD44(void *hn, s32 a, s32 b, s32 c, s32 d);
s32 fn_803FDCE8(void *hn, s32 id);
void fn_803FB7E0(void *p);
SfdSj *fn_803CA96C(void *work, s32 n, s32 m);
SfdSj *fn_803C97D4(void *work, s32 n);
s32 fn_803C9A7C(SfdSj *sj, s32 a, s32 b);
s32 fn_803C8E8C(SfdSj *sj);

void *lbl_805CA98C;
void *lbl_805CA988;

void fn_803F0530(void *work) {
    SfdSj *sj;
    u8 tmp[0x10];
    sj = fn_803CA96C(tmp, 8, 0);
    lbl_805CA98C = sj->vt->getuuid(sj);
    sj->vt->destroy(sj);
    sj = fn_803C97D4(tmp, 8);
    lbl_805CA988 = sj->vt->getuuid(sj);
    sj->vt->destroy(sj);
}

void fn_803F052C(void *work) {
}

void fn_803EFD90(SfdSjHn *hn) {
    SfdTrnIo *io;
    s32 i;
    for (i = 0; i < 3; i++) {
        io = &hn->ent[i].io;
        if (hn->ent[i].type == 5 && io->u.s.cprm.sj != NULL) {
            io->u.s.cprm.sj->vt->destroy(io->u.s.cprm.sj);
            io->u.s.cprm.sj = NULL;
        }
    }
}

static inline s32 SfdSjCprmBad(SfdSjCprm *cprm) {
    if (cprm->sj == NULL) {
        return -1;
    }
    if (cprm->x00 == 0) {
        if (cprm->buf == NULL) {
            return -1;
        }
        if (cprm->size <= 0) {
            return -1;
        }
        if (cprm->x14 > 0) {
            return -1;
        }
    }
    return 0;
}

static inline s32 SfdSjEntIdx(void *hn) {
    if (fn_803FDCE8(hn, 1) != 0) {
        return 0;
    }
    if (fn_803FDCE8(hn, 2) != 0) {
        return 1;
    }
    if (fn_803FDCE8(hn, 3) != 0) {
        return 2;
    }
    return 0;
}

s32 fn_803EFBD8(SfdSjHn *hn, SfdSjCprm *cprm) {
    s32 idx;
    SfdTrnIo *io;
    s32 used;
    s32 lock[2];
    if (SfdSjCprmBad(cprm) != 0) {
        return fn_803F1478(hn, 0xFF000408);
    }
    idx = SfdSjEntIdx(hn);
    io = &hn->ent[idx].io;
    if (hn->ent[idx].type != 4) {
        return fn_803F1478(hn, 0xFF000409);
    }
    used = (cprm->sj != NULL);
    fn_803F1358(lock);
    hn->ent[idx].used = used;
    io->u.s.cprm = *cprm;
    io->u.s.lo = 0;
    io->u.s.hi = 0;
    io->cnt0 = 0;
    io->cnt1 = 0;
    fn_803FB7E0(io->x28);
    fn_803F1338(lock);
    return 0;
}

void fn_803EFBA4(SfdSjHn *hn, s32 i, s32 j, SfdQuad *q) {
    hn->ent[i].io.u.q[j] = *q;
}

void fn_803EFB70(SfdSjHn *hn, s32 i, s32 j, SfdQuad *q) {
    *q = hn->ent[i].io.u.q[j];
}

static inline void SfdSjGetAll(SfdSj *sj, s32 id, SfdChunk *c1, SfdChunk *c2) {
    s32 n = sj->vt->getnum(sj, id);
    sj->vt->getchunk(sj, id, 0x7FFFFFFF, c1);
    if (c1->len < n) {
        sj->vt->getchunk(sj, id, 0x7FFFFFFF, c2);
        sj->vt->ungetchunk(sj, id, c2);
    } else {
        c2->data = NULL;
        c2->len = 0;
    }
    sj->vt->ungetchunk(sj, id, c1);
}

s32 fn_803EFA14(SfdSjHn *hn, s32 i, SfdSjInfo *out) {
    SfdSj *sj;
    SfdChunk c1;
    SfdChunk c2;
    out->c1.data = NULL;
    out->c1.len = 0;
    out->c2.data = NULL;
    out->c2.len = 0;
    out->x10 = 0;
    out->x14 = 0;
    out->x18 = 0;
    sj = hn->ent[i].io.u.s.cprm.sj;
    if (hn->ent[i].used == 0 || sj == NULL) {
        return 0;
    }
    SfdSjGetAll(sj, 0, &c1, &c2);
    out->c1 = c1;
    out->c2 = c2;
    return 0;
}

s32 fn_803EF8B8(SfdSjHn *hn, s32 i, SfdSjInfo *out) {
    SfdSj *sj;
    SfdChunk c1;
    SfdChunk c2;
    out->c1.data = NULL;
    out->c1.len = 0;
    out->c2.data = NULL;
    out->c2.len = 0;
    out->x10 = 0;
    out->x14 = 0;
    out->x18 = 0;
    sj = hn->ent[i].io.u.s.cprm.sj;
    if (hn->ent[i].used == 0 || sj == NULL) {
        return 0;
    }
    SfdSjGetAll(sj, 1, &c1, &c2);
    out->c1 = c1;
    out->c2 = c2;
    return 0;
}

s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {
    s32 err = 0;
    SfdTrnIo *io = &hn->ent[i].io;
    SfdSj *sj = io->u.s.cprm.sj;
    SfdChunk ck1;
    SfdChunk ck2;
    s32 rest;
    if (n == 0) {
        return err;
    }
    if (hn->ent[i].used == 0 || sj == NULL) {
        return 0;
    }
    sj->vt->getchunk(sj, 0, n, &ck2);
    sj->vt->putchunk(sj, 1, &ck2);
    if (ck2.len < n) {
        rest = n - ck2.len;
        sj->vt->getchunk(sj, 0, rest, &ck1);
        sj->vt->putchunk(sj, 1, &ck1);
        if (ck1.len < rest) {
            err = fn_803F1478(hn, 0xFF00040B);
        }
    }
    if (io->cnt0 >= 0) {
        io->cnt0 += n;
    }
    hn->x44 = 1;
    return err;
}

s32 fn_803EF558(SfdSjHn *hn, s32 i, s32 n) {
    s32 err = 0;
    SfdTrnIo *io = &hn->ent[i].io;
    SfdSj *sj = io->u.s.cprm.sj;
    SfdChunk ck1;
    SfdChunk ck2;
    SfdChunk c1;
    SfdChunk c2;
    s32 rest;
    if (n == 0) {
        return err;
    }
    if (hn->ent[i].used == 0 || sj == NULL) {
        return 0;
    }
    sj->vt->getchunk(sj, 1, n, &ck2);
    sj->vt->putchunk(sj, 0, &ck2);
    if (ck2.len < n) {
        rest = n - ck2.len;
        sj->vt->getchunk(sj, 1, rest, &ck1);
        sj->vt->putchunk(sj, 0, &ck1);
        if (ck1.len < rest) {
            err = fn_803F1478(hn, 0xFF00040B);
        }
    }
    if (i == 1) {
        sj = io->u.s.cprm.sj;
        SfdSjGetAll(sj, 1, &c1, &c2);
        if ((io->u.s.lo < (u32)c1.data || io->u.s.lo >= (u32)c1.data + c1.len) &&
            (io->u.s.lo < (u32)c2.data || io->u.s.lo >= (u32)c2.data + c2.len)) {
            io->u.s.lo = 0;
            io->u.s.hi = 0;
        }
    }
    if (io->cnt1 >= 0) {
        io->cnt1 += n;
    }
    hn->x44 = 1;
    return err;
}

void fn_803EF4F4(SfdSjHn *hn, s32 i, s32 *a, s32 *b) {
    s32 lock[2];
    fn_803F1358(lock);
    *a = hn->ent[i].io.u.s.lo;
    *b = hn->ent[i].io.u.s.hi;
    fn_803F1338(lock);
}

void fn_803EF498(SfdSjHn *hn, s32 i, s32 a, s32 b) {
    SfdTrnEnt *ent = &hn->ent[i];
    s32 lock[2];
    fn_803F1358(lock);
    ent->io.u.s.lo = a;
    ent->io.u.s.hi = b;
    fn_803F1338(lock);
}

s32 fn_803EF488(SfdSjHn *hn, s32 i) {
    return hn->ent[i].io.u.s.cprm.size;
}

s32 fn_803EF478(SfdSjHn *hn, s32 i) {
    return hn->ent[i].io.cnt1;
}

s32 fn_803EF3E4(SfdSjHn *hn, s32 i) {
    s32 lock[2];
    s32 n;
    s32 m;
    fn_803F1358(lock);
    n = hn->ent[i].io.cnt0;
    m = hn->ent[i].io.cnt1;
    if (n == 0 && m != 0) {
        n = m + hn->ent[i].io.u.s.cprm.sj->vt->getnum(hn->ent[i].io.u.s.cprm.sj, 1);
    }
    if (n < 0) {
        n = 0x7FFFFFFF;
    }
    fn_803F1338(lock);
    return n;
}

s32 fn_803EF390(SfdSjHn *hn, s32 i, SfdSj **out) {
    *out = NULL;
    if (hn->ent[i].used == 0) {
        return fn_803F1478(hn, 0xFF000401);
    }
    *out = hn->ent[i].io.u.s.cprm.sj;
    return 0;
}

void fn_803EF370(SfdSjHn *hn, s32 i, s32 n) {
    if (hn->ent[i].io.cnt1 >= 0) {
        hn->ent[i].io.cnt1 += n;
    }
}

s32 fn_803EF324(SfdSjHn *hn, s32 i, s32 a, s32 b) {
    if (hn->ent[i].used == 0) {
        return fn_803FDD44(hn, hn->ent[i].req, 0xB, a, b);
    }
    return 0;
}

s32 fn_803EF2C0(SfdSjHn *hn, s32 i, s32 a, s32 b) {
    s32 ret = 0;
    if (hn->ent[i].used == 0) {
        ret = fn_803FDD44(hn, hn->ent[i].req, 0xC, a, b);
    }
    hn->x44 = 1;
    return ret;
}

void fn_803EF2B0(SfdSjHn *hn, s32 i, s32 v) {
    hn->ent[i].fa = v;
}

s32 fn_803EF2A0(SfdSjHn *hn, s32 i) {
    return hn->ent[i].fa;
}

void fn_803EF290(SfdSjHn *hn, s32 i, s32 v) {
    hn->ent[i].fb = v;
}

s32 fn_803EF280(SfdSjHn *hn, s32 i) {
    return hn->ent[i].fb;
}

s32 fn_803EF168(SfdSjHn *hn, s32 i) {
    SfdSj *sj = hn->ent[i].io.u.s.cprm.sj;
    SfdChunk c1;
    SfdChunk c2;
    if (hn->ent[i].used == 0 || sj == NULL) {
        return 0;
    }
    SfdSjGetAll(sj, 1, &c1, &c2);
    return c1.len + c2.len;
}

void fn_803EF068(SfdSj *sj, s32 *a, s32 *b) {
    if (sj->vt->getuuid(sj) == lbl_805CA98C) {
        *a = fn_803C9A7C(sj, 1, 1);
        *b = fn_803C9A7C(sj, 0, 1);
    } else if (sj->vt->getuuid(sj) == lbl_805CA988) {
        *a = fn_803C8E8C(sj);
        *b = *a - sj->vt->getnum(sj, 1);
    } else {
        *a = 0;
        *b = 0;
    }
}

s64 fn_803EF03C(s64 t, u32 v) {
    s64 hi;
    s64 c;
    if (v < (u32)t) {
        c = 1;
    } else {
        c = 0;
    }
    hi = t >> 32;
    hi += c;
    return (hi << 32) | v;
}
