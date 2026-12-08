/* CRI MPS/GC Ver.1.924: Sofdec's MPEG system-stream (pack and PES header) layer,
 * 0x803D35D4..0x803D50D4 (25 functions), .rodata 0x80518270..0x805182C8 (the banner with its
 * "Append: MW2407 GC20Apr2004Patch2" line and the byte-order probe), .bss 0x805C8C98..0x805C8CA8.
 * A pool of 0x100-byte handles in a work area the caller supplies (init fn_803D4F90, finish
 * fn_803D4EAC, create fn_803D4BBC, destroy fn_803D4B24). Wave 46 moved 0x803D50D4..0x803D6FC0,
 * which belongs to MPV, to mpv_pic.c (see there).
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_sf (functions in definition order; retail calls even the empty functions
 * defined before their callers, so the file has no automatic inlining). The handle check and the error
 * setter exist twice, as static inline functions that the functions after them expand and as the
 * global fn_803D4D3C and fn_803D4E20 that the header readers before them call.
 *
 * The pack, system and PES header readers (fn_803D42D4, fn_803D3DE0, fn_803D35F4) are CRI's
 * bit-reader macros expanded in place (MPS_GET_BITS and friends below); a 32-bit read has a macro
 * of its own, and the system header's entry loop tests at the top (written for (;;) with a break).
 * The byte-order probe is read as the first byte of a word (dtk had split it in two).
 *
 * Matching (25/25 since wave 59, data matches; the 4-byte .bss gap after mps_work is the padding
 * to mpv_pic.c's 8-aligned .bss, main.dol OK).  Wave 47: fn_803D42D4 matches with its first 2-bit read
 * written out (retail shifts by the constant 1 in the straddling case); in fn_803D4F90 the handle
 * loop is a static inline function (mps_InitHn), which gives retail's shared zero register for
 * the cleared error fields and the loop index.  fn_803D4F90 is still 4 rows off: retail has two
 * unreachable branches after the unrolled loop (`b` to the calls, then `b` to the epilogue past
 * `li r3,0`, i.e. a value-less return jump).  About 45 shapes tried (the loop and the calls in
 * inline functions returning void or int, `return;` statements, if/do/while/break forms, dead
 * conditions after the loop, auto-inlined static helpers, pragmas, GC 1.3.2-2.6): none leaves an
 * unreachable block there; probes/CRI_mps_c5*.py.
 * Wave 52 (probes/CRI_mps_w52c1*.py): the pair reads as `if (cond) return;` after the loop with
 * its conditional branch turned into `b` after the blocks were laid out (a check after the
 * loop gives `cmpw; bge calls; li r3,..; b epilogue` in that place).  Checks of i or of an inline's
 * returned count against n, `n <= 0`, the stored count, `goto` over a dead return, and a long or
 * unsigned copy of n (which leaves `cmpw r31,r31; beq` unfolded) do not give retail's form.
 * Wave 53 (probes/CRI_mps_w53c1*.py): the same pair occurs in CRI/sfd_pts fn_803FBB88 as an
 * if/else-if chain's final `else { return; }` whose test branch was threaded to the epilogue.
 * Here `if (c) { mps_InitHn(...); } else { return; }` gives retail's whole tail (b; b; the separate
 * li r3,0) as soon as c is a real test (mps_work != 0, &mps_work != 0), but the test then stays;
 * every always-true c (1, n == n, unsigned >= 0, an inline's constant result) is folded before
 * the blocks exist, and the loop written with the calls in its exit (for (;;) / while / goto)
 * loses the unrolling.
 * Wave 54 (probes/CRI_mps_w54c1a..c.py): a local `ok = 1` (also const, also under opt_propagation,
 * opt_dead_assignments and opt_dead_code off), `switch (1)`/`switch (0)`/`switch (n & 0)` with a
 * returning default, `(n & 0) == 0`, `work == work`, a ternary, and `if (n <= 0) return;` /
 * `if (n > 0) {loop} else return;` inside mps_InitHn are all folded or keep a test (the last one
 * a second `ble` to the calls).
 * Wave 56: `#pragma optimization_level` 1 and 2 lose the eightfold unrolling (50 and 35 rows),
 * 3 gives level 4's code; the `if (1) {...} else return;`, `n == n` and `goto` shapes are the same
 * at every level.
 * Wave 57 (probes/CRI_mps_w57c1a..d.py): a labelled `return;` between the loop and the calls (also
 * inside if (0) / while (0) / switch (0)) and a flag cleared only on the never-returning path are
 * removed before layout (4 rows); the byte-order probe kept in a local and tested again stays a
 * test (36-45 rows), as do always-true tests that only code generation folds (64-bit shifts, 26-34).
 * Wave 58 (probes/CRI_mps_w58c1a..c.py): `if (n ? 1 : 1) { mps_InitHn(...); } else { return; }`
 * (equal arms survive the optimizer) gives retail's whole tail, but code generation evaluates the
 * arm into a register and tests it (`li r0,1; cmpwi r0,0; beq`: 29-30 rows; GC/2.7's back end
 * never folds a compare of a constant).  `if (1)`/`if (0)` forms under opt_dead_code and
 * opt_dead_assignments off, and `n || 1`, `(n, 1)`, `n && 0` conditions are folded before the
 * blocks exist (4 rows).
 * Wave 59 (probes/CRI_mps_w59c1a..d.py, probes/CRI_sfd_mpv_w59c1x.py): matched.  sfd_mpv's
 * fn_803F82D4 has the same kind of dead block (`b next; bl; b epilogue` after a compare of a long
 * local holding a constant).  An always-false test of a long local defined in its own block,
 * after the loop, whose then-block returns a VALUE (`long size = sizeof(MpsHn); if (size !=
 * 0x100) return -1;`, also `long err = 0; if (err != 0) return err;`) gives retail's tail with
 * no compare left: 0 rows.  The same test with a value-less `return;` keeps `li; cmpwi; bne`
 * (27-36 rows), `>` keeps the compare (4), an unsigned long or a literal sizeof folds (4), and
 * the long local declared at the top of the function stays a register and a test (14-17). */
#include "CRI/c3.h"

typedef long long Sint64;

typedef int (*MpsErrFunc)(void *obj, int code);
typedef int (*MpsDecFunc)(struct MpsHn *hn, unsigned char *buf, int len, int *used, int *kind);

typedef struct MpsTime {
    Sint64 pts;             /* 0x00 */
    int field_08;           /* 0x08 */
    int field_0C;           /* 0x0C */
} MpsTime;

typedef struct MpsInfo {
    int field[8];           /* 0x00 */
} MpsInfo;

typedef struct MpsPes {
    Sint64 pts;             /* 0x00 */
    Sint64 dts;             /* 0x08 */
    int field[6];           /* 0x10 */
} MpsPes;

typedef struct MpsHn {
    int stat;               /* 0x00: 1 free, 2 in use */
    MpsErrFunc err_func;    /* 0x04 */
    void *err_obj;          /* 0x08 */
    int err_code;           /* 0x0C */
    int field_10;           /* 0x10 */
    int field_14;           /* 0x14 */
    MpsTime time;           /* 0x18 */
    MpsInfo info;           /* 0x28 */
    MpsInfo stm[3];         /* 0x48 */
    MpsPes pes;             /* 0xA8 */
    int field_D0;           /* 0xD0 */
    MpsDecFunc dec_func;    /* 0xD4 */
    int field_D8;           /* 0xD8 */
    int field_DC;           /* 0xDC */
    int field_E0;           /* 0xE0 */
    void *cb0_func;         /* 0xE4 */
    void *cb0_obj;          /* 0xE8 */
    void *cb1_func;         /* 0xEC */
    void *cb1_obj;          /* 0xF0 */
    void *cb2_func;         /* 0xF4 */
    void *cb2_obj;          /* 0xF8 */
    int field_FC;           /* 0xFC */
} MpsHn;

typedef struct MpsWork {
    MpsErrFunc err_func;    /* 0x00 */
    void *err_obj;          /* 0x04 */
    int err_code;           /* 0x08 */
    int count;              /* 0x0C */
    MpsHn hn[1];            /* 0x10 */
} MpsWork;

void fn_804022CC(void *dst, int val, unsigned int nwords); /* sftmr.c: fills words */
int fn_803D4874(unsigned char *p);
void fn_803D35F4(MpsHn *hn, unsigned char *buf, int *size, int mode);
void fn_803D3DE0(MpsHn *hn, unsigned char *buf, int *size);

// lbl_80518270: mps build
static const char lbl_80518270[] =
    "\nCRI MPS/GC Ver.1.924 Build:Feb 28 2005 19:36:08\n\0Append: MW2407 GC20Apr2004Patch2\n";
// lbl_805182C4: mps endian
static const unsigned int lbl_805182C4 = 0x01020304;

// lbl_805C8C98: mps cur
static MpsHn *lbl_805C8C98 = 0;
// lbl_805C8C9C: mps version
static const char *lbl_805C8C9C = 0;
// lbl_805C8CA0: mps work
static MpsWork *lbl_805C8CA0;

int fn_803D4D3C(MpsHn *hn);
int fn_803D4E20(MpsHn *hn, int code);

void fn_803D35D4(void *dst, void *src, size_t n) {
    memcpy(dst, src, n);
}

/* CRI's bit reader, expanded in place: `p` is the next word, `cur` holds the bits being read
 * (left-aligned), `next` the word after them and `pos` how many bits of `cur` were used. */
#define MPS_BIT_INIT(start)                                                                     \
    p = (unsigned int *)((unsigned int)(start) & ~3);                                           \
    pos = (int)((unsigned int)(start) - (unsigned int)p) << 3;                                        \
    cur = p[0];                                                                                 \
    next = p[1];                                                                                \
    p += 2;                                                                                     \
    cur <<= pos;

#define MPS_GET_BITS(n, v)                                                                      \
    if (pos >= 32 - (n)) {                                                                      \
        pos -= 32 - (n);                                                                        \
        if (pos != 0) {                                                                         \
            cur |= next >> ((n) - pos);                                                         \
            v = cur >> (32 - (n));                                                              \
            cur = next << pos;                                                                  \
        } else {                                                                                \
            v = cur >> (32 - (n));                                                              \
            cur = next;                                                                         \
        }                                                                                       \
        next = *p++;                                                                            \
    } else {                                                                                    \
        v = cur >> (32 - (n));                                                                  \
        cur <<= (n);                                                                            \
        pos += (n);                                                                             \
    }

#define MPS_SKIP_BITS(n)                                                                        \
    pos += (n);                                                                                 \
    if (pos >= 32) {                                                                            \
        pos -= 32;                                                                              \
        cur = next << pos;                                                                      \
        next = *p++;                                                                            \
    } else {                                                                                    \
        cur <<= (n);                                                                            \
    }

#define MPS_GET_BIT(v)                                                                          \
    v = cur >> 31;                                                                              \
    if (pos == 31) {                                                                            \
        cur = next;                                                                             \
        next = *p++;                                                                            \
        pos = 0;                                                                                \
    } else {                                                                                    \
        cur <<= 1;                                                                              \
        pos++;                                                                                  \
    }

#define MPS_PEEK_BITS(n, v)                                                                     \
    v = cur >> (32 - (n));                                                                      \
    if (pos > 32 - (n)) {                                                                       \
        v |= next >> (64 - (n) - pos);                                                          \
    }

#define MPS_GET_WORD(v)                                                                         \
    if (pos != 0) {                                                                             \
        v = cur | (next >> (32 - pos));                                                         \
        cur = next << pos;                                                                      \
    } else {                                                                                    \
        v = cur;                                                                                \
        cur = next;                                                                             \
    }                                                                                           \
    next = *p++;

/* Reads a PES packet header; `mode` 2 is the MPEG-2 layout. */
void fn_803D35F4(MpsHn *hn, unsigned char *buf, int *size, int mode) {
    int pos;
    unsigned int cur;
    unsigned int next;
    unsigned int *p;
    int id;
    int type;
    int no;
    unsigned int v;
    unsigned int t2;
    unsigned int t1;
    unsigned int t0;
    int scale;
    int len;
    MPS_BIT_INIT(buf + 3);
    MPS_GET_BITS(8, id);
    hn->pes.field[0] = id;
    if (id >= 0xE0 && id <= 0xEF) {
        no = id - 0xE0;
        type = 1;
    } else if (id >= 0xC0 && id <= 0xDF) {
        no = id - 0xC0;
        type = 0;
    } else if (id == 0xBD) {
        type = 2;
        no = 1;
    } else if (id == 0xBF) {
        type = 2;
        no = 2;
    } else if (id == 0xBE) {
        type = 3;
        no = 0;
    } else {
        type = 4;
        no = 0;
    }
    hn->pes.field[1] = type;
    hn->pes.field[2] = no;
    if (mode == 2) {
        MPS_GET_BITS(16, hn->pes.field[3]);
        len = 6;
    } else {
        MPS_GET_WORD(hn->pes.field[3]);
        len = 8;
    }
    if (id == 0xBF || id == 0xBE) {
        *size = len;
        hn->pes.field[5] = hn->pes.field[3];
        return;
    }
    for (;;) {
        MPS_PEEK_BITS(8, v);
        if (v != 0xFF) {
            break;
        }
        MPS_SKIP_BITS(8);
    }
    MPS_PEEK_BITS(2, v);
    if (v == 1) {
        MPS_SKIP_BITS(2);
        MPS_GET_BIT(scale);
        MPS_GET_BITS(13, t0);
        t0 <<= 7;
        if (scale != 0) {
            t0 <<= 3;
        }
        hn->pes.field[4] = t0;
    }
    MPS_PEEK_BITS(4, v);
    if (v == 2) {
        MPS_SKIP_BITS(4);
        MPS_GET_BITS(3, t2);
        MPS_SKIP_BITS(1);
        MPS_GET_BITS(15, t1);
        MPS_SKIP_BITS(1);
        MPS_GET_BITS(15, t0);
        MPS_SKIP_BITS(1);
        hn->pes.pts = ((Sint64)t2 << 30) | ((Sint64)t1 << 15) | t0;
        hn->pes.dts = -1;
    } else if (v == 3) {
        MPS_SKIP_BITS(4);
        MPS_GET_BITS(3, t2);
        MPS_SKIP_BITS(1);
        MPS_GET_BITS(15, t1);
        MPS_SKIP_BITS(1);
        MPS_GET_BITS(15, t0);
        MPS_SKIP_BITS(1);
        hn->pes.pts = ((Sint64)t2 << 30) | ((Sint64)t1 << 15) | t0;
        MPS_SKIP_BITS(4);
        MPS_GET_BITS(3, t2);
        MPS_SKIP_BITS(1);
        MPS_GET_BITS(15, t1);
        MPS_SKIP_BITS(1);
        MPS_GET_BITS(15, t0);
        MPS_SKIP_BITS(1);
        hn->pes.dts = ((Sint64)t2 << 30) | ((Sint64)t1 << 15) | t0;
    } else {
        MPS_SKIP_BITS(8);
        hn->pes.pts = -1;
        hn->pes.dts = -1;
    }
    *size = (unsigned char *)(p - 2) + ((pos + 7) >> 3) - buf;
    hn->pes.field[5] = hn->pes.field[3] + len - *size;
}

typedef struct MpsSysEntry {
    unsigned char id;       /* 0x00 */
    unsigned char scale;    /* 0x01 */
    unsigned short size;    /* 0x02 */
} MpsSysEntry;

/* What a system header tells the callback at 0xE4. */
typedef struct MpsSysInfo {
    int rate;               /* 0x00 */
    unsigned char audio;    /* 0x04 */
    unsigned char fixed;    /* 0x05 */
    unsigned char csps;     /* 0x06 */
    unsigned char alock;    /* 0x07 */
    unsigned char vlock;    /* 0x08 */
    unsigned char video;    /* 0x09 */
    unsigned char restrict; /* 0x0A */
    unsigned char reserved; /* 0x0B */
    int count;              /* 0x0C */
    MpsSysEntry ent[50];    /* 0x10 */
} MpsSysInfo;

/* Reads a system header. */
void fn_803D3DE0(MpsHn *hn, unsigned char *buf, int *size) {
    int pos;
    unsigned int *p;
    unsigned int cur;
    unsigned int next;
    unsigned int flags;
    unsigned int id;
    unsigned int scale;
    unsigned int bsize;
    unsigned char *end;
    MpsSysInfo info;
    MPS_BIT_INIT(buf + 4);
    MPS_GET_BITS(16, hn->info.field[0]);
    MPS_SKIP_BITS(1);
    MPS_GET_BITS(22, hn->info.field[1]);
    MPS_SKIP_BITS(1);
    MPS_GET_BITS(6, hn->info.field[2]);
    MPS_GET_BIT(hn->info.field[4]);
    MPS_GET_BIT(hn->info.field[5]);
    MPS_GET_BIT(hn->info.field[6]);
    MPS_GET_BIT(hn->info.field[7]);
    MPS_SKIP_BITS(1);
    MPS_GET_BITS(5, hn->info.field[3]);
    MPS_GET_BITS(8, flags);
    info.count = 0;
    for (;;) {
        if ((cur >> 31) == 0) {
            break;
        }
        MPS_GET_BITS(8, id);
        MPS_SKIP_BITS(2);
        MPS_GET_BIT(scale);
        MPS_GET_BITS(13, bsize);
        info.ent[info.count].id = id;
        info.ent[info.count].scale = scale;
        info.ent[info.count].size = bsize;
        info.count++;
    }
    end = (unsigned char *)(p - 2) + ((pos + 7) >> 3);
    *size = end - buf;
    if (fn_803D4874(end) == 0 && fn_803D4874(end + 1) == 0x40000) {
        (*size)++;
    }
    if (hn->cb0_func != 0) {
        info.rate = hn->info.field[1];
        info.audio = hn->info.field[2];
        info.fixed = hn->info.field[4];
        info.csps = hn->info.field[5];
        info.alock = hn->info.field[6];
        info.vlock = hn->info.field[7];
        info.video = hn->info.field[3];
        info.restrict = (flags >> 7) & 1;
        info.reserved = flags & 0x7F;
        ((void (*)(void *, MpsSysInfo *))hn->cb0_func)(hn->cb0_obj, &info);
    }
}

/* Reads a pack header. */
void fn_803D42D4(MpsHn *hn, unsigned char *buf, int *size) {
    unsigned int *p;
    int pos;
    unsigned int cur;
    unsigned int next;
    unsigned int kind;
    unsigned int scr2;
    unsigned int scr1;
    unsigned int scr0;
    unsigned int rate;
    MPS_BIT_INIT(buf + 4);
    /* The first 2-bit read is written out: retail shifts the next word by the constant 1 in the
     * straddling case (pos 31, the only one left once pos 30 is taken out), where the reader's
     * macro shifts by 2 - pos. */
    if (pos >= 30) {
        pos -= 30;
        if (pos != 0) {
            cur |= next >> 1;
            kind = cur >> 30;
            cur = next << 1;
        } else {
            kind = cur >> 30;
            cur = next;
        }
        next = *p++;
    } else {
        kind = cur >> 30;
        cur <<= 2;
        pos += 2;
    }
    MPS_SKIP_BITS(2);
    MPS_GET_BITS(3, scr2);
    MPS_SKIP_BITS(1);
    MPS_GET_BITS(15, scr1);
    MPS_SKIP_BITS(1);
    MPS_GET_BITS(15, scr0);
    MPS_SKIP_BITS(1);
    MPS_SKIP_BITS(1);
    MPS_GET_BITS(22, rate);
    hn->time.pts = ((Sint64)scr2 << 30) | ((Sint64)scr1 << 15) | scr0;
    hn->time.field_08 = (kind == 0);
    hn->time.field_0C = rate;
    *size = 12;
}

/* The default stream reader: walks the headers in `buf`. */
int fn_803D4540(MpsHn *hn, unsigned char *buf, int len, int *used, int *kind) {
    int found;
    int code;
    int size;
    while (len >= 4) {
        size = found = 0;
        code = fn_803D4874(buf);
        switch (code) {
        case 0x10000:
            fn_803D42D4(hn, buf, &size);
            found = 1;
            break;
        case 0x20000:
            fn_803D3DE0(hn, buf, &size);
            found = 1;
            break;
        case 0x40000:
            fn_803D35F4(hn, buf, &size, hn->field_10);
            if (hn->cb2_func != 0) {
                ((void (*)(void *, int))hn->cb2_func)(hn->cb2_obj, (unsigned char)hn->pes.field[0]);
            }
            break;
        case 0x80000:
            break;
        }
        *kind |= code;
        buf += size;
        len -= size;
        *used += size;
        if (found == 0) {
            break;
        }
    }
    if (*kind & 0x20000) {
        int no;
        if (hn->info.field[2] != 0) {
            no = 0;
        } else if (hn->info.field[3] != 0) {
            no = 1;
        } else {
            no = 2;
        }
        hn->stm[no] = hn->info;
    }
    return 0;
}

int fn_803D46EC(MpsHn *hn, unsigned char *buf, int len, int *used, int *kind) {
    *used = 0;
    *kind = 0;
    if (fn_803D4D3C(hn) != 0) {
        return fn_803D4E20(0, 0xFF020301);
    }
    return hn->dec_func(hn, buf, len, used, kind);
}

void fn_803D4770(MpsHn *hn, void *func, void *obj) {
    if (fn_803D4D3C(hn) == 0) {
        hn->cb2_func = func;
        hn->cb2_obj = obj;
    }
}

void fn_803D47C4(MpsHn *hn, void *func, void *obj) {
    if (fn_803D4D3C(hn) == 0) {
        hn->cb1_func = func;
        hn->cb1_obj = obj;
    }
}

void fn_803D4818(MpsHn *hn, void *func, void *obj) {
    if (fn_803D4D3C(hn) == 0) {
        hn->cb0_func = func;
        hn->cb0_obj = obj;
    }
}

void fn_803D486C(void) {
}

void fn_803D4870(void) {
}

/* The kind of start code at `p` (pack, system header, other stream headers). */
int fn_803D4874(unsigned char *p) {
    if (p[0] == 0 && p[1] == 0 && p[2] == 1) {
        switch (p[3]) {
        case 0xB9:
            return 0x80000;
        case 0xBA:
            return 0x10000;
        case 0xBB:
            return 0x20000;
        default:
            if (p[3] >= 0xBC) {
                return 0x40000;
            }
            break;
        }
    }
    return 0;
}

int fn_803D48F0(MpsHn *hn, MpsPes *pes) {
    if (fn_803D4D3C(hn) != 0) {
        return fn_803D4E20(0, 0xFF020203);
    }
    *pes = hn->pes;
    return 0;
}

int fn_803D4970(MpsHn *hn, MpsInfo *info) {
    if (fn_803D4D3C(hn) != 0) {
        return fn_803D4E20(0, 0xFF020202);
    }
    *info = hn->info;
    return 0;
}

int fn_803D4A08(MpsHn *hn, MpsInfo *info, int no) {
    if (fn_803D4D3C(hn) != 0) {
        return fn_803D4E20(0, 0xFF020202);
    }
    *info = hn->stm[no];
    return 0;
}

int fn_803D4AB4(MpsHn *hn, MpsTime *time) {
    if (fn_803D4D3C(hn) != 0) {
        return fn_803D4E20(0, 0xFF020201);
    }
    *time = hn->time;
    return 0;
}

void fn_803D4B1C(void) {
}

void fn_803D4B20(void) {
}

static inline int mps_ChkHn(MpsHn *hn) {
    lbl_805C8C98 = hn;
    if (hn == 0) {
        return -1;
    }
    if (hn->stat == 1) {
        return -1;
    }
    return 0;
}

static inline int mps_SetErr(MpsHn *hn, int code) {
    if (hn == 0) {
        MpsWork *work = lbl_805C8CA0;
        work->err_code = code;
        if (code != 0 && work->err_func != 0) {
            work->err_func(work->err_obj, code);
        }
    } else {
        hn->err_code = code;
        if (code != 0 && hn->err_func != 0) {
            hn->err_func(hn->err_obj, code);
        }
    }
    return code;
}

static inline int mps_Destroy(MpsHn *hn) {
    if (mps_ChkHn(hn) != 0) {
        return mps_SetErr(0, 0xFF020103);
    }
    hn->stat = 1;
    return 0;
}

/* Destroy. */
int fn_803D4B24(MpsHn *hn) {
    if (mps_ChkHn(hn) != 0) {
        return mps_SetErr(0, 0xFF020103);
    }
    hn->stat = 1;
    return 0;
}

static inline MpsHn *mps_SearchFree(void) {
    MpsHn *hn = lbl_805C8CA0->hn;
    int i;
    for (i = 0; i < lbl_805C8CA0->count; i++, hn++) {
        if (hn->stat == 1) {
            return hn;
        }
    }
    return 0;
}

/* Create. */
MpsHn *fn_803D4BBC(void) {
    MpsHn *hn = mps_SearchFree();
    if (hn == 0) {
        return 0;
    }
    fn_804022CC(hn, 0, sizeof(MpsHn) / 4);
    hn->stat = 2;
    hn->err_func = 0;
    hn->err_obj = 0;
    hn->err_code = 0;
    hn->field_10 = 2;
    hn->time.pts = -1;
    hn->time.field_08 = -1;
    hn->time.field_0C = -1;
    hn->info.field[0] = -1;
    hn->info.field[1] = -1;
    hn->info.field[2] = -1;
    hn->info.field[3] = -1;
    hn->info.field[4] = -1;
    hn->info.field[5] = -1;
    hn->info.field[6] = -1;
    hn->info.field[7] = -1;
    hn->stm[0].field[0] = -1;
    hn->stm[0].field[1] = -1;
    hn->stm[0].field[2] = -1;
    hn->stm[0].field[3] = -1;
    hn->stm[0].field[4] = -1;
    hn->stm[0].field[5] = -1;
    hn->stm[0].field[6] = -1;
    hn->stm[0].field[7] = -1;
    hn->stm[1].field[0] = -1;
    hn->stm[1].field[1] = -1;
    hn->stm[1].field[2] = -1;
    hn->stm[1].field[3] = -1;
    hn->stm[1].field[4] = -1;
    hn->stm[1].field[5] = -1;
    hn->stm[1].field[6] = -1;
    hn->stm[1].field[7] = -1;
    hn->stm[2].field[0] = -1;
    hn->stm[2].field[1] = -1;
    hn->stm[2].field[2] = -1;
    hn->stm[2].field[3] = -1;
    hn->stm[2].field[4] = -1;
    hn->stm[2].field[5] = -1;
    hn->stm[2].field[6] = -1;
    hn->stm[2].field[7] = -1;
    hn->pes.pts = -1;
    hn->pes.dts = -1;
    hn->pes.field[0] = -1;
    hn->pes.field[1] = -1;
    hn->pes.field[2] = -1;
    hn->pes.field[3] = -1;
    hn->pes.field[4] = -1;
    hn->pes.field[5] = -1;
    hn->field_D0 = 0;
    hn->dec_func = fn_803D4540;
    hn->field_D8 = 0;
    hn->field_DC = 0;
    hn->field_E0 = 0;
    hn->cb0_func = 0;
    hn->cb0_obj = 0;
    return hn;
}

/* Checks a handle (and remembers it). */
int fn_803D4D3C(MpsHn *hn) {
    lbl_805C8C98 = hn;
    if (hn == 0) {
        return -1;
    }
    if (hn->stat == 1) {
        return -1;
    }
    return 0;
}

/* Sets the error callback of a handle, or the module's with a null handle. */
int fn_803D4D6C(MpsHn *hn, MpsErrFunc func, void *obj) {
    if (hn == 0) {
        MpsWork *work = lbl_805C8CA0;
        work->err_func = func;
        work->err_obj = obj;
    } else {
        if (mps_ChkHn(hn) != 0) {
            return mps_SetErr(0, 0xFF020101);
        }
        hn->err_func = func;
        hn->err_obj = obj;
    }
    return 0;
}

int fn_803D4E20(MpsHn *hn, int code) {
    return mps_SetErr(hn, code);
}

/* Finish. */
void fn_803D4EAC(void) {
    MpsHn *hn = lbl_805C8CA0->hn;
    int i = 0;
    int n = lbl_805C8CA0->count;
    for (; i < n; hn++, i++) {
        if (hn->stat != 1) {
            mps_Destroy(hn);
        }
    }
    fn_803D486C();
    fn_803D4B1C();
}

static inline void mps_ResetErr(MpsWork *work) {
    work->err_func = 0;
    work->err_obj = 0;
    work->err_code = 0;
}

/* Init: `n` handles in `work`. */
static inline void mps_InitHn(MpsHn *hn, int n) {
    int i;
    for (i = 0; i < n; i++) {
        hn[i].stat = 1;
    }
}

int fn_803D4F90(int n, MpsWork *work) {
    MpsHn *hn;
    int i;
    lbl_805C8C9C = lbl_80518270;
    if (*(const unsigned char *)&lbl_805182C4 != 1) {
        for (;;) {
            ((void (*)(void))-1)();
        }
    }
    lbl_805C8CA0 = work;
    fn_804022CC(work, 0, (sizeof(MpsWork) + (n - 1) * sizeof(MpsHn)) / 4);
    mps_ResetErr(lbl_805C8CA0);
    lbl_805C8CA0->count = n;
    mps_InitHn(lbl_805C8CA0->hn, n);
    /* A handle-size check written like sfd_mpv's fn_803F82D4 (a constant read from a long
     * variable): a reconstruction, not known to be the original's code.  It is always false and
     * changes nothing at run time.  GC/2.7 does not fold a compare of long values, so the
     * `return` block survives the optimizer; code generation then resolves the branch and drops
     * the compare and the dead block's return value, which leaves retail's `b; b` between the
     * handle loop and the calls (a value-less `return;` keeps the compare and its branch). */
    {
        long size = sizeof(MpsHn);
        if (size != 0x100) {
            return -1;
        }
    }
    fn_803D4870();
    fn_803D4B20();
    return 0;
}
