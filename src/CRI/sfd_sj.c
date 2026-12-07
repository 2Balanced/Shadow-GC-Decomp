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
 * table at +0. The SJ types moved to CRI/c6.h in wave 46 (CRI/sfd_adx.c uses them).
 *
 * Wave 46 (agent c5): fn_803EFE5C written (eight entries: three SJ ring buffers of types 4/5,
 * two slot lists of type 1 sharing the 16 slots at +0x16B0, two plain buffers of type 2 and one
 * empty entry of type 3; the buffer block is cut into eight pointers), 91%: the shapes are
 * retail's but GC/2.7 keeps the eight pointers in registers or stores them late, where retail
 * stores each one as it adds (a running pointer) and reloads it in every entry setup.
 * Lever: the entry functions that keep hn + i * 0x74 in one register across the lock call (and
 * fold 0x1310 into the field offsets) address the entry through
 * (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt)) and ent[0]; that matched fn_803EF498,
 * fn_803EF4F4, fn_803EF3E4 and fn_803EF2C0. Open: fn_803EF03C (1 row: the high word read before
 * the branch), fn_803EF168 (1 row: retail copies the first zero into the second), fn_803EFD90
 * (retail unrolls the release loop with the io pointer kept), the SJ chunk readers (scheduling).
 * Wave 53 (agent C5): fn_803EF168 (inline SfdSjSum, n2 declared ahead of n1 and copied from it)
 * and fn_803EF068 (the getuuid tests as inline predicates compared != 0) match.  fn_803EF790 and
 * fn_803EF558 are 133 -> 53 rows (bodies in SfdSjPutN/SfdSjGetN on the entry address form; retail
 * keeps io in its own register), fn_803EF8B8/fn_803EFA14 28 -> 12 rows (c2 declared first, the
 * counts copied field by field), fn_803EFBD8 4 rows.  probes/CRI_sfd_sj_W53C5*.py.
 * Wave 54 (agent C5): fn_803EF03C (carry as a 0/1 local added to the high word) and
 * fn_803EF8B8/fn_803EFA14 (inline SfdSjInfoClear with one zero local, opt_propagation off) match.
 * Open: fn_803EF790/fn_803EF558 (53 rows: retail keeps io = h + 0x1320 in its own register and
 * folds early io uses onto h after allocation; moved-pointer spellings change nothing),
 * fn_803EFBD8 (4, same fold), fn_803EFD90/fn_803EFE5C.  probes/CRI_sfd_sj_W54C5*.py.
 * Wave 55 (agent C5): fn_803EFD90 (14 rows) is the same fold: retail keeps hn in r30 and
 * io = hn + 0x1320 + i * 0x74 in r31 per release, GC/2.7 folds io into hn's displacements.  The
 * fold survives io passed into the inline, an offset local under opt_propagation off (constant
 * or i-based, one io or one per release, block-scoped), and the release loop (41+ rows, not
 * unrolled).  The offset-local trick only keeps the pointer when the base is not live anyway.
 * probes/CRI_sfd_sj_W55C5*.py.
 * Wave 56 (agent C5): the fold is the optimization level.  From level 2 up GC/2.7 folds a pointer
 * base + constant into the displacements of every later use, in every block, whatever the opt_*
 * pragmas say; at '#pragma optimization_level 1' only the uses in the defining block fold, which
 * is retail's pattern (io = h + 0x1320 kept, the SJ read on h).  fn_803EFD90 and fn_803EFBD8
 * match at level 1 (level 1 has no common subexpressions and no copy propagation, so the SJ is
 * read once by hand and the four counters share one zero through a chained assignment).
 * fn_803EFE5C matches at level 3 (a running pointer stored into the array, the SJ entries taking
 * &buf[k] and the others &cprm->size[k]; the same source at level 4 is 158 rows).  Open:
 * fn_803EF790 (15 rows at level 4, io folded onto h) and fn_803EF558 (38, the same).  At level 1
 * fn_803EF790 is 4 rows with n passed to the inline twice (as n and as the count): every call
 * argument read from a variable keeps its copy into the pre-RA schedule at level 1, so the first
 * getchunk's `mr r5` takes the slot retail gives `li r4,0` and the function table lands in r4,
 * not r7; no opt_* pragma at level 1 removes the copy.  With the count copied in the caller the
 * copy coalesces, but that local is coloured last (r26, retail r31), and none of the 720 orders
 * of the inline's locals with the copy inside gets it above io.  Whole-unit compiler swaps:
 * GC/1.0 to 1.2.5n give 7/27, 3.0a3 and 3.0a5 13/27, 1.3 to 2.6 the same objects as 2.7.
 * probes/CRI_sfd_sj_W56C5*.py.
 * Wave 57 (agent C5): fn_803EF790 and fn_803EF558 match at level 4 and the unit links.  The fold
 * is GC/2.7's add propagation, which is all or nothing per pointer: one use it cannot fold (a
 * copy, a compare, a second definition reaching a later use) keeps io = h + 0x1320 whole.  The
 * front end removes plain copies of io before the back end sees them, so the copy is kept with
 * opt_propagation off on the outer function and restored into io in the second-chunk branch
 * (a no-op whose copies coalesce, see SfdSjPutN).  rest is declared first, c1/c2 ahead of
 * ck1/ck2 (opt_propagation off lays the frame out in declaration order), and fn_803EF558's
 * SJ reload is a local of its own (sj2) with SfdSjGetAll written out.  probes/CRI_sfd_sj_W57C5*.py.
 */
#include <CRI/c6.h>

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
    s32 x50;            /* 0x50 */
    u8 pad[0x74 - 0x54];
} SfdTrnEnt;

/* The io area of the entries without an SJ (types 1 to 3). */
typedef struct SfdTrnSlot {
    s32 x00;
    u8 pad[0x88 - 0x04];
} SfdTrnSlot;

typedef struct SfdTrnBuf {
    u8 *buf;            /* 0x00 (entry +0x10) */
    s32 size;           /* 0x04 */
    s32 x08;
    s32 x0c;
    SfdTrnSlot *slot;   /* 0x10 */
    s32 x14;
    s32 x18;
    s32 x1c;
    s32 x20;
    s32 x24;
    s32 x28;
    s32 x2c;
} SfdTrnBuf;

typedef struct SfdSjHn {
    u8 pad0[0x44];
    s32 x44;            /* 0x44 */
    u8 pad1[0x1310 - 0x48];
    SfdTrnEnt ent[8];   /* 0x1310 */
    SfdTrnSlot slot[16]; /* 0x16B0 */
} SfdSjHn;

/* The buffer parameters of a new handle: one block cut into seven buffers. */
typedef struct SfdSjBufCprm {
    s32 x00;
    u8 *buf;            /* 0x04 */
    s32 size[7];        /* 0x08 */
    s32 x24;
    s32 align;          /* 0x28 */
} SfdSjBufCprm;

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

static inline s32 SfdSjCreate(SfdSjCprm *cprm, u8 *buf, s32 size, s32 rest) {
    cprm->x00 = 0;
    cprm->buf = buf;
    cprm->size = size - rest;
    if (cprm->size <= 0) {
        return fn_803F1478(NULL, 0xFF00040C);
    }
    cprm->x10 = rest;
    cprm->x14 = 0;
    cprm->sj = fn_803CA96C(buf, cprm->size, rest);
    if (cprm->sj == NULL) {
        return fn_803F1478(NULL, 0xFF00040A);
    }
    return 0;
}

static inline void SfdSjEntHead(SfdTrnEnt *ent, s32 type, s32 used) {
    ent->type = type;
    ent->used = used;
    ent->fa = 0;
    ent->fb = 0;
    ent->req = 9;
    ent->x50 = 9;
}

/* buf: the entry's slot in the caller's cut (read only when the entry has a size). */
static inline s32 SfdSjSetSjEnt(SfdTrnEnt *ent, u8 **buf, s32 size, s32 rest) {
    s32 used;
    s32 type;
    s32 err;
    SfdSjCprm cprm;
    s32 lock;
    if (size == 0) {
        used = 0;
        type = 4;
    } else {
        used = 1;
        type = 5;
        err = SfdSjCreate(&cprm, *buf, size, rest);
        if (err != 0) {
            return err;
        }
        fn_803F1358(&lock);
        ent->used = 1;
        ent->io.u.s.cprm = cprm;
        ent->io.u.s.lo = 0;
        ent->io.u.s.hi = 0;
        ent->io.cnt0 = 0;
        ent->io.cnt1 = 0;
        fn_803FB7E0(ent->io.x28);
        fn_803F1338(&lock);
    }
    SfdSjEntHead(ent, type, used);
    return 0;
}

/* size: the entry's size in the buffer parameters (read twice). */
static inline void SfdSjSetSlotEnt(SfdTrnEnt *ent, SfdSjHn *hn, u8 *buf, s32 *size) {
    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;
    s32 i;
    SfdSjEntHead(ent, 1, *size != 0);
    p->buf = buf;
    p->size = *size;
    p->x08 = 0;
    p->x0c = 0;
    p->slot = hn->slot;
    for (i = 0; i < 16; i++) {
        p->slot[i].x00 = 0;
    }
}

static inline void SfdSjSetBufEnt(SfdTrnEnt *ent, u8 *buf, s32 *size) {
    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;
    SfdSjEntHead(ent, 2, *size != 0);
    p->buf = buf;
    p->size = *size;
    p->x08 = 0;
    p->x0c = 0;
    p->slot = NULL;
    p->x14 = 0;
    p->x18 = 0;
    p->x1c = 0;
    p->x20 = 0;
    p->x24 = 0;
    p->x28 = 0;
    p->x2c = 0;
}

static inline void SfdSjSetNullEnt(SfdTrnEnt *ent) {
    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;
    SfdSjEntHead(ent, 3, 1);
    p->buf = NULL;
    p->size = 0;
    p->x08 = 0;
    p->x0c = 0;
    p->slot = NULL;
    p->x14 = 0;
    p->x18 = 0;
    p->x1c = 0;
    p->x20 = 0;
    p->x24 = 0;
    p->x28 = 0;
    p->x2c = 0;
}

/* Optimization level 3 (see the header): the block is cut with a running pointer whose eight
 * values stay in the array (retail stores each one as it adds and reloads them per entry).  The
 * SJ entries take their buffer by address and the other entries their size by address, so the
 * buffer is read inside the creation branch and the sizes are read again after the entry head. */
#pragma optimization_level 3
s32 fn_803EFE5C(SfdSjHn *hn, SfdTrnEnt *ent, SfdSjBufCprm *cprm) {
    u8 *buf[8];
    u8 *p;
    s32 err;
    s32 i;
    p = cprm->buf;
    for (i = 0; i < 7; i++) {
        buf[i] = p;
        p += cprm->size[i];
    }
    buf[7] = p;
    err = SfdSjSetSjEnt(&ent[0], &buf[0], cprm->size[0], cprm->size[0] % cprm->align);
    if (err != 0) {
        return err;
    }
    err = SfdSjSetSjEnt(&ent[1], &buf[1], cprm->size[1], 0x800);
    if (err != 0) {
        return err;
    }
    err = SfdSjSetSjEnt(&ent[2], &buf[2], cprm->size[2], 0);
    if (err != 0) {
        return err;
    }
    SfdSjSetSlotEnt(&ent[3], hn, buf[3], &cprm->size[3]);
    SfdSjSetBufEnt(&ent[4], buf[4], &cprm->size[4]);
    SfdSjSetSlotEnt(&ent[5], hn, buf[5], &cprm->size[5]);
    SfdSjSetBufEnt(&ent[6], buf[6], &cprm->size[6]);
    SfdSjSetNullEnt(&ent[7]);
    return 0;
}
#pragma optimization_level reset

/* Optimization level 1 (see the header): the SJ is read once by hand, since level 1 has no
 * common subexpressions. */
static inline void SfdSjRelease(SfdSjHn *hn, s32 i) {
    SfdTrnIo *io = &hn->ent[i].io;
    SfdSj *sj;
    if (hn->ent[i].type == 5) {
        sj = io->u.s.cprm.sj;
        if (sj != NULL) {
            sj->vt->destroy(sj);
            io->u.s.cprm.sj = NULL;
        }
    }
}

#pragma optimization_level 1
void fn_803EFD90(SfdSjHn *hn) {
    SfdSjRelease(hn, 0);
    SfdSjRelease(hn, 1);
    SfdSjRelease(hn, 2);
}
#pragma optimization_level reset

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

/* Optimization level 1 (see the header): one zero for the four counters through a chained
 * assignment. */
#pragma optimization_level 1
s32 fn_803EFBD8(SfdSjHn *hn, SfdSjCprm *cprm) {
    s32 used;
    SfdTrnIo *io;
    SfdSjHn *h;
    s32 idx;
    s32 lock[2];
    if (SfdSjCprmBad(cprm) != 0) {
        return fn_803F1478(hn, 0xFF000408);
    }
    idx = SfdSjEntIdx(hn);
    h = (SfdSjHn *)((u8 *)hn + idx * sizeof(SfdTrnEnt));
    io = &h->ent[0].io;
    if (h->ent[0].type != 4) {
        return fn_803F1478(hn, 0xFF000409);
    }
    used = (cprm->sj != NULL);
    fn_803F1358(lock);
    h->ent[0].used = used;
    io->u.s.cprm = *cprm;
    io->cnt1 = io->cnt0 = io->u.s.hi = io->u.s.lo = 0;
    fn_803FB7E0(io->x28);
    fn_803F1338(lock);
    return 0;
}
#pragma optimization_level reset

void fn_803EFBA4(SfdSjHn *hn, s32 i, s32 j, SfdQuad *q) {
    hn->ent[i].io.u.q[j] = *q;
}

void fn_803EFB70(SfdSjHn *hn, s32 i, s32 j, SfdQuad *q) {
    *q = hn->ent[i].io.u.q[j];
}

static inline void SfdSjInfoClear(SfdSjInfo *out) {
    s32 z = 0;
    out->c1.data = NULL;
    out->c1.len = z;
    out->c2.data = NULL;
    out->c2.len = z;
    out->x10 = z;
    out->x14 = z;
    out->x18 = z;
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

#pragma opt_propagation off
s32 fn_803EFA14(SfdSjHn *hn, s32 i, SfdSjInfo *out) {
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    SfdSj *sj;
    SfdChunk c2;
    SfdChunk c1;
    SfdSjInfoClear(out);
    sj = h->ent[0].io.u.s.cprm.sj;
    if (h->ent[0].used == 0 || sj == NULL) {
        return 0;
    }
    SfdSjGetAll(sj, 0, &c1, &c2);
    out->c1.data = c1.data;
    out->c1.len = c1.len;
    out->c2.data = c2.data;
    out->c2.len = c2.len;
    return 0;
}

s32 fn_803EF8B8(SfdSjHn *hn, s32 i, SfdSjInfo *out) {
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    SfdSj *sj;
    SfdChunk c2;
    SfdChunk c1;
    SfdSjInfoClear(out);
    sj = h->ent[0].io.u.s.cprm.sj;
    if (h->ent[0].used == 0 || sj == NULL) {
        return 0;
    }
    SfdSjGetAll(sj, 1, &c1, &c2);
    out->c1.data = c1.data;
    out->c1.len = c1.len;
    out->c2.data = c2.data;
    out->c2.len = c2.len;
    return 0;
}

#pragma opt_propagation reset

/* 'io = save' changes nothing at run time.  Under opt_propagation off in the caller the copy
 * reaches the back end as a second definition of io, so GC/2.7's add propagation cannot fold
 * io = h + 0x1320 into the later displacements (retail keeps io in its own register); the two
 * copies coalesce and cost no code.  rest is declared first for its register (r26). */
static inline s32 SfdSjPutN(SfdSjHn *hn, s32 i, s32 n) {
    s32 rest;
    s32 err = 0;
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    SfdTrnIo *io = &h->ent[0].io;
    SfdTrnIo *save = io;
    SfdSj *sj = io->u.s.cprm.sj;
    SfdChunk ck1;
    SfdChunk ck2;
    if (n == 0) {
        return 0;
    }
    if (h->ent[0].used == 0 || sj == NULL) {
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
        io = save;
    }
    if (io->cnt0 >= 0) {
        io->cnt0 += n;
    }
    hn->x44 = 1;
    return err;
}

#pragma opt_propagation off
s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {
    return SfdSjPutN(hn, i, n);
}
#pragma opt_propagation reset

/* The same io copy as SfdSjPutN.  SfdSjGetAll is written out here: through the inline the
 * reloaded SJ coalesces into the inline's parameter, which numbers below rest and is coloured
 * r25; as a local of its own (sj2) it takes retail's r26.  c1/c2 come first for the frame. */
static inline s32 SfdSjGetN(SfdSjHn *hn, s32 i, s32 n) {
    s32 rest;
    s32 err = 0;
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    SfdTrnIo *io = &h->ent[0].io;
    SfdTrnIo *save = io;
    SfdSj *sj = io->u.s.cprm.sj;
    SfdSj *sj2;
    SfdChunk c1;
    SfdChunk c2;
    SfdChunk ck1;
    SfdChunk ck2;
    s32 num;
    if (n == 0) {
        return 0;
    }
    if (h->ent[0].used == 0 || sj == NULL) {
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
        io = save;
    }
    if (i == 1) {
        sj2 = io->u.s.cprm.sj;
        num = sj2->vt->getnum(sj2, 1);
        sj2->vt->getchunk(sj2, 1, 0x7FFFFFFF, &c1);
        if (c1.len < num) {
            sj2->vt->getchunk(sj2, 1, 0x7FFFFFFF, &c2);
            sj2->vt->ungetchunk(sj2, 1, &c2);
        } else {
            c2.data = NULL;
            c2.len = 0;
        }
        sj2->vt->ungetchunk(sj2, 1, &c1);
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

#pragma opt_propagation off
s32 fn_803EF558(SfdSjHn *hn, s32 i, s32 n) {
    return SfdSjGetN(hn, i, n);
}
#pragma opt_propagation reset

void fn_803EF4F4(SfdSjHn *hn, s32 i, s32 *a, s32 *b) {
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    s32 lock[2];
    fn_803F1358(lock);
    *a = h->ent[0].io.u.s.lo;
    *b = h->ent[0].io.u.s.hi;
    fn_803F1338(lock);
}

void fn_803EF498(SfdSjHn *hn, s32 i, s32 a, s32 b) {
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    s32 lock[2];
    fn_803F1358(lock);
    h->ent[0].io.u.s.lo = a;
    h->ent[0].io.u.s.hi = b;
    fn_803F1338(lock);
}

s32 fn_803EF488(SfdSjHn *hn, s32 i) {
    return hn->ent[i].io.u.s.cprm.size;
}

s32 fn_803EF478(SfdSjHn *hn, s32 i) {
    return hn->ent[i].io.cnt1;
}

s32 fn_803EF3E4(SfdSjHn *hn, s32 i) {
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    s32 lock[2];
    s32 n;
    s32 m;
    fn_803F1358(lock);
    n = h->ent[0].io.cnt0;
    m = h->ent[0].io.cnt1;
    if (n == 0 && m != 0) {
        n = m + h->ent[0].io.u.s.cprm.sj->vt->getnum(h->ent[0].io.u.s.cprm.sj, 1);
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
    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));
    if (h->ent[0].used == 0) {
        ret = fn_803FDD44(hn, h->ent[0].req, 0xC, a, b);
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

static inline s32 SfdSjSum(SfdSjHn *hn, s32 i) {
    SfdSj *sj = hn->ent[i].io.u.s.cprm.sj;
    SfdChunk c1;
    SfdChunk c2;
    s32 n2;
    s32 n1;
    n1 = 0;
    n2 = n1;
    if (hn->ent[i].used != 0 && sj != NULL) {
        SfdSjGetAll(sj, 1, &c1, &c2);
        n1 = c1.len;
        n2 = c2.len;
    }
    return n1 + n2;
}

s32 fn_803EF168(SfdSjHn *hn, s32 i) {
    return SfdSjSum(hn, i);
}

static inline s32 SfdSjIsRbf(SfdSj *sj) {
    return sj->vt->getuuid(sj) == lbl_805CA98C;
}

static inline s32 SfdSjIsMem(SfdSj *sj) {
    return sj->vt->getuuid(sj) == lbl_805CA988;
}

void fn_803EF068(SfdSj *sj, s32 *a, s32 *b) {
    if (SfdSjIsRbf(sj) != 0) {
        *a = fn_803C9A7C(sj, 1, 1);
        *b = fn_803C9A7C(sj, 0, 1);
    } else if (SfdSjIsMem(sj) != 0) {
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
    hi = (hi << 32) | v;
    return hi;
}
