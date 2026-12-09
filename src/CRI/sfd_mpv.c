/* CRI Sofdec SFD: the video (MPV decoder) transfer module, error code group 0x0F (0xFF000Fxx).
 *
 * 0x803F3564-0x803F90A8 (.rodata 0x805186D0-0x80518708: the module's 14-entry table; .bss
 * 0x805CB5E8-0x805DD688). The table lists fn_803F8348 (the init), fn_803F82B0 and fn_803F8290
 * at the file's top end and fn_803F4084 down to fn_803F3564; the code after the init (to
 * 0x803F90A8, the accessors on handle +0x1FC0) is the module's too (neighbour c7 started at
 * 0x803F90A8). The constant tables at 0x80518708-0x8051892C (frame rates, time codes, the
 * library's default parameters) are the next file's .rodata. No hand-written assembly in it.
 *
 * The handle keeps the module's work at +0x23A8 (pointer at +0x1FC0): the MPV decoder, the
 * creation parameters the library keeps in lbl_805CB5E8..lbl_805CB640 between handles, the picture the decoder
 * is working on, 16 frame entries of 0xE8 bytes (buffer, time code, picture information and a
 * slot of the user data buffer kept at +0x1000) and the frame queues. The handle's time code
 * block at +0xD30 is shared with CRI/sfd_time.c (fn_803FD830, fn_803FD868 take it).
 *
 * Matching since wave 61 (55 of 55 functions; the history of the last rows follows).
 * Written in full (wave 46); .rodata and .bss match, .text is longer than retail. 35 of 55
 * functions match (wave 47 closed ten with the allocator trace and shape search: loop counters
 * declared first, array indexing instead of a walked pointer in fn_803F85A0/fn_803F861C, a cursor
 * local in SfdMpvSetBuf, declaration orders from tools/shapesearch.py). fn_803F3B80 keeps a compare whose branch retail
 * folded away; no source shape tried reproduces it. fn_803F8F74 matched with the work pointer
 * in a local and the frame cursor started from it in the for. Wave 50 closed two more (37 of 55):
 * fn_803F5AA8 once the history slot was written tbl[k] (no entry pointer, no history local; the
 * allocator trace showed both had to be back-end temporaries), fn_803F567C with the plain time
 * code split as s = n / fps; f = n % fps; ... and n >>= 1 after the field bit. GC/2.7 rewrites
 * a + (b - 3) as (a + b) - 3 and a + b - 3 as a + (b - 3), so the split macro writes the latter
 * to get retail's addi before add. fn_803F3B80: with opt_dead_assignments off a dead store in the
 * branch leaves retail's compare without the branch, but li then follows the compare. Open,
 * mostly register allocation: retail keeps an inline function's pointer
 * parameter (or a pointer local) in a register of its own and folds only its first use into the
 * base (fn_803F3CF4's parameter checks, fn_803F6A70's time code, also CRI/sfd_sfh.c's
 * fn_803F11A4 and CRI/sfd_mps.c's fn_803F1890, which matched once the pointer was a local
 * assigned after a call); no pragma, flag set or compiler version reproduces it here. The search
 * macros SFD_MPV_FIND/FINDB stand for code retail repeats with the caller's variables.
 * Wave 51: fn_803F3564 takes retail's path for a missing frame (err = 0, then the err check and
 * the state stores; it returned early before). Allocator traces (tools/autowant.py --colsim)
 * of the register-only rows: fn_803F3564 needs the info->data address numbered between the
 * frame pointer and the last copy temporaries; fn_803F4084 needs the work pointer numbered
 * above the pool base; fn_803F3BA0 (work pointer declared before mpv) needs the handle to have
 * one more neighbour; in the search loops (fn_803F7368, fn_803F42F4) retail increments the
 * cursor before the counter, which tmp[i] indexing reproduces, but the counter must then be
 * numbered above the n1/n2 temporaries. No source shape tried gives any of these numberings
 * (probes/CRI_sfd_mpv_w51c1*.py).
 * Wave 51, second round: fn_803F7E74 matches with its first-frame block and its output-space
 * check in inlines of their own (SfdMpvStartDec, SfdMpvChkOut: their locals are inline locals,
 * coloured ahead of the function's), the inlines' common "return 0" shared (if (...) { ... }
 * return 0;) so a failed test branches to it, the CSE'd x02C load in SfdMpvOutFull and an
 * unsigned test of the record length. Retail keeps a pointer to a time code in a register where
 * GC/2.7 folds it into hn; a pointer walked once (p = &hn->tm.tcC0; tc = p++;) is not propagated
 * and gives retail's addi (fn_803F4D04, fn_803F47F4, fn_803F6DB8). Open there: retail's switch
 * trees on w->x074 test 4 first (GC/2.7 drops a trailing case whose body is a plain break).
 * Wave 52 (41 of 55): the x074 trees are cases 2, 3, 4 and 5 with case 4 kept apart while the
 * switch is lowered by a store that is dropped afterwards (a dead store under opt_dead_assignments
 * and opt_propagation off in fn_803F47F4; r = 0 in SfdMpvSkipState) and "case 5: default:"
 * last. fn_803F47F4 then matched with its flag a local of the block; fn_803F4D04 with
 * SfdMpvSkipLate's tm declared last and tested through tm, the state update in an inline of its
 * own (SfdMpvSetState: its a/b sit above SfdMpvSkipLate's in the frame, as retail has them), and
 * x074 read into an inline local under opt_propagation off. fn_803F4584 matched with retail's
 * statement order (pitches before mbh, csize after the first plane's base) and the x04 load in a
 * local of its own under opt_propagation off (the x00 load must be numbered above it). Closer:
 * fn_803F770C (sj read before the stores, the non-NULL branch first, an early "return 0" that
 * retail takes whatever *len is, the split search's code set inside its if; registers left),
 * fn_803F5858 (the dead "b" from a return in both arms; SfdMpvTcNext's n as tref + 1, f + n, then
 * + fld / 2 and the odd bit computed with the halving; one callee-saved register too many),
 * fn_803F6A70 (tc and base walked once, which also gives retail's 96-byte frame). Open:
 * fn_803F5134's loop (retail keeps n + 1 and adjusts it on each unrolled exit; no loop shape or
 * unroll pragma tried gives it), fn_803F87EC (retail keeps &lib->prm, lib->wk and lib->bufs in
 * registers and folds only their first uses), fn_803F3B80 (r = 0 must stay ahead of the compare;
 * every form tried sinks it into the return block).
 * Wave 53 (43 of 55): the "library" block at lbl_805CB5E8 is seven separate globals, not one
 * struct: fn_803F87EC keeps &prm, wk and bufs in registers of their own because each is a global
 * of its own off one pooled base (matched; fn_803F3CF4 also closer). fn_803F3564 matched with
 * SfdMpvGetFrmInfo written out (info a plain local, numbered below the inline's p) and the copy
 * in an inline whose local p reads info->data before the copy, under opt_propagation off.
 * fn_803F7368: k is the counter i (one variable, 31 -> 26 rows); left: the cursor p of the case-8
 * split must be numbered above n1/n2 (colsim), as in fn_803F42F4. fn_803F3CF4: the frame loop in
 * an inline (SfdMpvInitFrms) gives retail's shared zero/counter register and w->frm base; left:
 * retail's tail block was allocated with the pair addresses in eight volatile registers (only the
 * first eight addi hoisted), ours hoists all sixteen in the first scheduling pass. fn_803F3B80:
 * every empty or redundant if, ternary and switch form either drops the compare or keeps a
 * beqlr (probes/CRI_sfd_mpv_w53c2j/k.py).
 * Wave 54 (44 of 55): fn_803F3BA0 matched with the fn_803D9FD8 result passed through an identity
 * inline (SfdMpvResult), which gives the handle the extra neighbour the allocator needed.
 * fn_803F4084 now calls SfdMpvSetBuf itself (21 -> 6 rows; left: its buf web gets r9 where retail
 * keeps r4). fn_803F6DB8 (60 -> 22): SfdMpvSkipDec walks both time code pointers once, s = sj
 * before the loop and the fn_803F47F4 exit through end; left: mpv coloured late (retail r25)
 * and a w/err swap. fn_803F6A70 (101 -> 88): a second out pair (a2, b2) for the else branch's
 * fn_803F05D0 call and the pairs declared b before a give retail's stack slots; left: stmw r26,
 * and retail's d < 0 check sits on the else path only (moving it there alone is worse). The
 * split searches step the cursor in the for's increment (p++, i++): fn_803F7368 26 -> 23.
 * Probes: probes/CRI_sfd_mpv_w54c2*.py.
 * Wave 55 (still 44 of 55): fn_803F6DB8 22 -> 10 with mpv a caller local loaded before the call
 * and passed to SfdMpvSkipDec (left: SkipDec's w/sj swap, mpv r29 where retail shares r25 with
 * res/err). fn_803F42F4 33 -> 16: the c1+c2 sum and the -3 as two statements, the closing check
 * on its own counter k with index addressing (no q pointer), lim = n2 + n1 - 3, and the
 * fn_803D7224 result in a u32 t before the and (retail's and. operand order). Left: n1/n2 swap,
 * because a ternary-assigned local is numbered above the CSE temporaries in reverse textual
 * order and retail wants n2 above n1 (a goto reordering proves it but breaks the layout), and a
 * missing mr r31,r0 after the max. fn_803F7368 23 -> 16: case 4 searches into its own pos2.
 * SFD_MPV_SPLIT computes lim = n2 + n1 - 3 (fn_803F770C 100 -> 97). fn_803F4084 (6) is blocked
 * by the loop optimizer: buf += size becomes a new induction variable, so retail's in-place
 * add r4,r4,r7 is never formed. fn_803F3B80 (2): with propagation off the four instructions
 * appear but li r3,0 folds into the return block. Probes: probes/CRI_sfd_mpv_w55c2*.py.
 * Wave 56 (47 of 55): fn_803F6DB8 matched with s = sj before the SfdMpvSkipDec call (sj a split
 * web of s), the time code walk pointer p of the caller declared at function level after tc and
 * mpv read inside SfdMpvSkipDec in a block local after its p blocks (colsim: the inline's w above
 * sj, tc above the caller's w, mpv pushed in the second pass). fn_803F42F4 and fn_803F7368
 * matched once retail's lim = n1 + n2 - 3 was paired with n1 numbered below n2: n1 written as
 * if/else (not a ternary) in a later web of n1, so the c1.len load coalesces into it (as a first
 * web it stays a copy: mr r27,r0). fn_803F42F4 gives n1 its first web as n1 = si.c1.len before
 * the c1.len check; fn_803F7368 as the c2 overlap n1 = (q + 4) - ... (SFD_MPV_FIND2/SPLIT2: the
 * same search with the if/else n1; fn_803F770C keeps SFD_MPV_FIND, every mix of the two and an
 * early n1 there is worse, 97 -> 104..159). fn_803F42F4's max is n1 = (n1 > 0) ? n1 : 0; skip = n1;
 * under opt_dead_assignments off (retail's and r0 + mr r31,r0). #pragma optimization_level 1/2 is
 * worse on every open function; level 3 equals 4 except fn_803F5858 108 -> 102, fn_803F6A70
 * 88 -> 99 (not kept). Left: fn_803F3B80 (2): level 1 puts li ahead of the compare but in r4 with
 * a copy and the then-store kept; every empty if, loop, goto or pragma form drops the compare.
 * fn_803F4084 (6): the in-place add r4,r4,r7 needs buf to stay one vreg; opt_lifetimes off has no
 * effect, opt_propagation off gives it but costs 92 rows. fn_803F6A70 (88, 52 of 91 nodes wrong),
 * fn_803F5858 (108, 45 of 76): SfdMpvTcNext's time code arithmetic, where retail keeps the
 * quotient, sign bit and /60 constant in r29..r31 (5858) and one callee-saved register fewer;
 * expanding it with 5858's own unused locals is worse. fn_803F770C (97): 23 of 121 nodes, the four
 * searches' n1/n2 and the len/sj/code registers. Probes: probes/CRI_sfd_mpv_w56c2*.py.
 * Wave 57 (49 of 55): fn_803F3B80 matched at #pragma optimization_level 1 with a dead flag (see its
 * comment): level 2 and up put r's zero in the return block, after the compare. fn_803F4084
 * matched with its own copy of the buffer setup (SfdMpvSetLibBuf): retail's late in-place add is
 * buf += size on one variable (the anti-dependence keeps the add after the last store of buf in the
 * first scheduling pass), which GC/2.7 does for an integer (count--, buf as a u32) and never for a
 * pointer; as a parameter of the shared inline the u32 buf is numbered below i (colsim wants it
 * above, and fn_803F83FC then swaps i and p), as locals in retail's load order it matches.
 * fn_803F5134: eight more loop shapes give the same unrolled loop (the counter stepped in every
 * copy). fn_803F770C: colsim needs code with three more neighbours for hn/code/len/sj's saved
 * registers. Probes: probes/CRI_sfd_mpv_w57c2*.py.
 * Wave 58 (50 of 55): fn_803F5134 matched: the frame count loop is for (n = 1; n <= 16; n++) {
 * if (off > total) { n--; break; } off += fsize; } (the unroller keeps n + 1 and steps it back on
 * each exit), the buffer base and the wk chain in locals, the frame setup in an inline
 * (SfdMpvInitFrmsN, i++ before fr++), and cpitch assigned inside the csize product, so mbh / 2 is
 * divided before mbw / 2 (the srawi/addze carry chain keeps source order). fn_803F6A70 (88 -> 64):
 * the d < 0 test sits in the else branch (the valid time code path jumps straight to the d > 0
 * test, which is why retail compares twice), and SfdMpvTcNext reads h, m and s into its locals
 * and adds the carries in place (s += n / fps; f = n % fps; m += s / 60; ...) in the declaration
 * order a climb over both callers found; fn_803F5858 (108 -> 27) is then register-only and both
 * have retail's callee-saved set. Left there: retail colours n right after odd (its second web is
 * numbered below the locals here; n in one statement gives the colouring but the wrong
 * association), and fn_803F6A70's x28 load ahead of the x1F0 update. fn_803F770C: code = 0 moved
 * up raises its degree by one only (colsim needs three). Probes: probes/CRI_sfd_mpv_w58c2*.py.
 * Wave 59 (54 of 55): fn_803F5858 and fn_803F6A70 matched under opt_lifetimes off (SfdMpvTcNext's
 * n one web, n %= fps, locals h, m, s, n, odd, fps; 6A70 reads tc3c.x28 into d). fn_803F3CF4
 * matched with loops (SfdMpvChkPrm's two table tests, SfdMpvInitFrms stepping fr, the pair loop
 * on an int counter). fn_803F5F78 matched (282 -> 0): retail tests d >= 0 (the source had d < 0)
 * and nw outside SfdMpvTcOut; its blocks are source-only inlines in retail's order (SfdMpvDecHdr,
 * SfdMpvChkOn, SfdMpvSetHdr, SfdMpvSetSeq, SfdMpvSetInfo) for retail's stack slots and colours;
 * time code pointers walked once, the SJ index read into a local before the p test, the delta
 * in t copied to d, the user data pair as one member written through one pointer. fn_803F770C
 * (97 -> 93): code's three missing neighbours must be coalesced temporaries (they never leave
 * the degree; dead stores and wrapped compares add none, measured): SfdMpvPtr on the backward
 * search's two results gives two. FIND1's loop value as SfdMpvResult(fn_803D7224(p)) gives the
 * third and retail's hn/code/len/sj, but moves pcode/more (80 rows, not kept); colsim then wants
 * FIND1's i numbered after the inline locals and its p/lim after the later webs, which no
 * declaration order gives (all 9! orders tried). Probes: probes/CRI_sfd_mpv_w59c2*.py.
 * Wave 60 (fn_803F770C 93 -> 2, still 54 of 55): the split loop as an index loop
 * (i < n1 + n2 - 3 on &tmp[i]: retail's addi n2,-3 + add n1, the pointer and the bound become
 * loop temporaries) and FIND1 written out with its split in SfdMpvSplitFind (the counter an
 * inline local, so it is numbered above the CSE temporaries as colsim wants; pos and code by
 * pointer fold back to the caller's). Every register is then retail's (0 of 121 values off) with
 * code = 0 ahead of the c1.len check, but its li lands in the check's block (the 2 rows). With
 * code = 0 after the check (retail's place) code and len swap (15 rows): code needs a 27th
 * permanent neighbour (12 physical + 14 coalesced temporaries now; sj goes by cost, then code by
 * degree 28). The one retail could have is the check's c1.len load, coalesced into r4 for the
 * head search, but the head block is always ordered lwz r3, mr r4, li code, li r5. No numbering
 * gives it (colsim pair swaps; tools/lifenum.py's search over declaration orders and dead
 * initialisers: 2 values off at best). Wraps on first webs add an mr (FIND1's pos is pos's first
 * web), wraps on compared or propagated values add no node. Probes: probes/CRI_sfd_mpv_W60C2*.py.
 * Wave 61 (55 of 55, the unit links): fn_803F770C's head block. GC/2.7 runs a value numbering
 * after colouring too (0x508C50 called at 0x433EED, "AFTER VALUE NUMBERING (POST COLORING)"), but
 * neither it nor the optimizer's unites the check's c1.len load with a second read of the length
 * through a const alias of si (the reload stays: 475 instructions). What gives retail's pass-0
 * input is the back end's copied zero (wave 57): its pcode common-subexpression pass (0x509260,
 * eligibility 0x509B00) replaces a li only when BOTH li's write compiler temporaries (later
 * lifetimes of reused variables, inline locals). Under opt_dead_assignments off, a dead
 * `code = 0;` before the check makes the head's `code = 0;` a later lifetime of code, and a dead
 * `err = 0;` just before it supplies the earlier temporary zero (no other variable's dead zero
 * works: they are first lifetimes; an inline's local zero also matches). Comment at the function.
 * Probes: probes/CRI_sfd_mpv_W61C2*.py.
 */
#include <CRI/c6.h>

/* A time code (0x20 bytes): frame rate index, drop-frame flag, hours, minutes, seconds,
 * frames, the temporal reference and two field counts. */
typedef struct SfdMpvTcv {
    s32 rate;
    s32 drop;
    s32 h;
    s32 m;
    s32 s;
    s32 f;
    s32 tref;
    s16 x1c;
    s16 x1e;
} SfdMpvTcv;

/* A time code record (0x2C bytes). */
typedef struct SfdMpvTc {
    s32 valid;
    SfdMpvTcv v;        /* 0x04 */
    s32 x24;
    s32 x28;
} SfdMpvTc;

typedef struct SfdMpvTcRef {
    s16 a;
    s16 b;
} SfdMpvTcRef;

/* Frames per drop-frame time code unit (lbl_8051872C, lbl_8051874C). */
typedef struct SfdMpvDf {
    s32 hour;
    s32 tenmin;
    s32 min0;
    s32 min;
    s32 sec0;
    s32 sec;
    s32 ten;
    s32 skip;
} SfdMpvDf;

/* The creation parameters (0x24 bytes). */
typedef struct SfdMpvPrm {
    s32 x00;
    s32 x04;
    s32 x08;
    s32 x0c;
    void *x10;
    s32 x14;
    s32 x18;
    s32 nbuf;           /* 0x1C */
    void *x20;
} SfdMpvPrm;

/* One frame's plane addresses and pitches. */
typedef struct SfdMpvPlane {
    u8 *x00;
    u8 *x04;
    u8 *x08;
    s16 x0c;
    s16 x0e;
} SfdMpvPlane;

typedef struct SfdMpvPlanes {
    SfdMpvPlane p[2];
    u8 *buf;            /* 0x20 */
    void *pic;          /* 0x24 */
    s32 x28;
    s32 x2c;
} SfdMpvPlanes;

typedef struct SfdMpvPair {
    u8 *p;
    s32 len;
} SfdMpvPair;

/* The user data buffer: one slot per frame entry after the first. */
typedef struct SfdMpvBuf {
    u8 *buf;
    s32 count;
    s32 size;
    SfdMpvPair pair[17];
} SfdMpvBuf;

typedef struct SfdMpvTime {
    s32 x00[8];
} SfdMpvTime;

typedef struct SfdMpvFrmInfo {
    s32 valid;
    s32 x04;
    s32 x08;
    SfdMpvTc tc;        /* 0x0C */
    /* The user data copy. Grouping data and len in one member does not change the layout; it
     * lets SfdMpvSetInfo keep one pointer to the pair, so len is stored through that pointer
     * (+0x200) as in retail instead of off info (wave 59). */
    struct {
        u8 data[0x200];
        s32 len;
    } x38;              /* 0x38 */
} SfdMpvFrmInfo;

typedef struct SfdMpvFrmHdr {
    u8 pad0[0xAD0];
    SfdMpvFrmInfo info; /* 0xAD0 */
} SfdMpvFrmHdr;

/* The picture record handed to the user. */
typedef struct SfdMpvOut {
    s32 x00;
    s32 x04;
    s32 x08;
    s32 x0c;
    s32 x10;
    s32 x14;
    s32 x18;
    s32 x1c;
    void *x20;
    s32 x24;
    s32 x28;
    s32 x2c;
    s32 x30;
    s32 x34;
    SfdMpvPair *x38;
    s32 x3c;
    s32 x40;
    s32 x44;
    s32 x48;
    s32 x4c;
    s64 x50;
    s32 x58;
    s32 x5c;
    s32 x60;
    s32 x64;
    s16 x68;
    s16 x6a;
    u8 b[0x0F];         /* 0x6C */
    u8 pad[0x80 - 0x7B];
} SfdMpvOut;

typedef struct SfdMpvUsr {
    s32 ref;
    s32 x04;
    SfdMpvOut out;      /* 0x08 */
} SfdMpvUsr;

/* The sequence header values kept in the handle (+0x90C). */
typedef struct SfdMpvSeq {
    s32 x00;
    s32 x04;
    s32 x08;
    s32 x0c;
    s32 x10;
    s32 x14;
    s32 x18;
    s32 x1c;
    s32 x20;
} SfdMpvSeq;

/* A 16-byte time stamp record (fn_803FB4C0). */
typedef struct SfdMpvPtsRec {
    s64 t;
    u32 pos;
    u32 len;
} SfdMpvPtsRec;

typedef struct SfdMpvRec {
    u8 *data;
    s32 len;
} SfdMpvRec;

typedef struct SfdMpvTm {
    u8 pad0[0x18 - 0x0];
    s32 (*fn)(void *hn, s32 type, s32 t, s32 arg); /* 0x18 */
    SfdMpvTcv tcv; /* 0x1C */
    SfdMpvTc tc3c; /* 0x3C */
    SfdMpvTc tc68; /* 0x68 */
    SfdMpvTc tc94; /* 0x94 */
    SfdMpvTc tcC0; /* 0xC0 */
    SfdMpvTc tcEC; /* 0xEC */
    SfdMpvTc tc118; /* 0x118 */
    u8 pad1[0x150 - 0x144];
    s64 x150; /* 0x150 */
    u8 pad2[0x164 - 0x158];
    s32 x164; /* 0x164 */
    u8 pad3[0x1F0 - 0x168];
    s32 x1F0; /* 0x1F0 */
    u8 pad4[0x27C - 0x1F4];
    s32 x27C; /* 0x27C */
    s32 x280; /* 0x280 */
    s32 x284; /* 0x284 */
    s32 x288; /* 0x288 */
    u8 pad5[0x4B0 - 0x28C];
    SfdMpvTcRef tbl[64]; /* 0x4B0 */
} SfdMpvTm;

typedef struct SfdMpvPic {
    s32 x00; /* 0x0 */
    s32 x04; /* 0x4 */
    s32 x08; /* 0x8 */
    s32 x0C; /* 0xC */
    s32 x10; /* 0x10 */
    s32 x14; /* 0x14 */
    s32 x18; /* 0x18 */
    s32 x1C; /* 0x1C */
    s32 x20; /* 0x20 */
    s32 x24; /* 0x24 */
    s32 x28; /* 0x28 */
    s32 x2C; /* 0x2C */
    s32 x30; /* 0x30 */
    s32 x34; /* 0x34 */
    s32 x38; /* 0x38 */
    s32 x3C; /* 0x3C */
    s32 x40; /* 0x40 */
    s32 x44; /* 0x44 */
    s32 x48; /* 0x48 */
    s32 x4C; /* 0x4C */
    s16 x50; /* 0x50 */
    s16 x52; /* 0x52 */
    u8 b[0x14]; /* 0x54 */
    s32 x68; /* 0x68 */
    u8 pad0[0x80 - 0x6C];
} SfdMpvPic;

typedef struct SfdMpvFrm {
    s32 x000; /* 0x0 */
    s32 x004; /* 0x4 */
    u8 *buf; /* 0x8 */
    SfdMpvTc tc; /* 0xC */
    s32 x038; /* 0x38 */
    s32 x03C; /* 0x3C */
    s32 x040; /* 0x40 */
    s32 x044; /* 0x44 */
    s32 x048; /* 0x48 */
    s32 x04C; /* 0x4C */
    s32 x050; /* 0x50 */
    SfdMpvPair *pair; /* 0x54 */
    s32 x058; /* 0x58 */
    SfdMpvPic pic; /* 0x5C */
    u8 pad0[0xE0 - 0xDC];
    s64 xE0; /* 0xE0 */
} SfdMpvFrm;

typedef struct SfdMpvWork {
    void *mpv; /* 0x0 */
    SfdMpvPrm prm; /* 0x4 */
    u8 *wk[2]; /* 0x28 */
    u8 *buf[16]; /* 0x30 */
    s32 x070; /* 0x70 */
    s32 x074; /* 0x74 */
    s32 x078; /* 0x78 */
    s32 x07C; /* 0x7C */
    s32 x080; /* 0x80 */
    s32 x084; /* 0x84 */
    s32 x088; /* 0x88 */
    SfdMpvPic pic; /* 0x8C */
    s32 x10C; /* 0x10C */
    s32 x110; /* 0x110 */
    s32 x114; /* 0x114 */
    s32 x118; /* 0x118 */
    s32 x11C; /* 0x11C */
    s32 x120; /* 0x120 */
    u8 pad0[0x128 - 0x124];
    SfdMpvPtsRec pts; /* 0x128 */
    s32 x138; /* 0x138 */
    s32 x13C; /* 0x13C */
    SfdMpvPlane rec[2]; /* 0x140 */
    SfdMpvFrm *x160; /* 0x160 */
    SfdMpvFrm *x164; /* 0x164 */
    SfdMpvFrm *x168; /* 0x168 */
    s32 x16C; /* 0x16C */
    s32 x170; /* 0x170 */
    s32 x174; /* 0x174 */
    s32 x178; /* 0x178 */
    u8 pad1[0x180 - 0x17C];
    SfdMpvFrm frm[16]; /* 0x180 */
    SfdMpvBuf bufs; /* 0x1000 */
    u8 pad2[0x1098 - 0x1094];
    s64 x1098; /* 0x1098 */
} SfdMpvWork;

typedef struct SfdMpvHn {
    const void **x000; /* 0x0 */
    u8 pad0[0x28 - 0x4];
    s32 x028; /* 0x28 */
    s32 x02C; /* 0x2C */
    u8 pad1[0x38 - 0x30];
    s32 x038; /* 0x38 */
    u8 pad2[0x48 - 0x3C];
    s32 x048; /* 0x48 */
    u8 pad3[0x58 - 0x4C];
    s32 x058; /* 0x58 */
    s32 x05C; /* 0x5C */
    u8 pad4[0x78 - 0x60];
    s32 x078; /* 0x78 */
    u8 pad5[0xF4 - 0x7C];
    s32 x0F4; /* 0xF4 */
    u8 pad6[0x90C - 0xF8];
    SfdMpvSeq seq; /* 0x90C */
    u8 pad7[0x950 - 0x930];
    s32 x950; /* 0x950 */
    u8 pad8[0x958 - 0x954];
    s32 x958; /* 0x958 */
    s32 x95C; /* 0x95C */
    s32 x960; /* 0x960 */
    s32 x964; /* 0x964 */
    s32 x968; /* 0x968 */
    s32 x96C; /* 0x96C */
    u8 pad9[0x978 - 0x970];
    s32 x978; /* 0x978 */
    s32 x97C; /* 0x97C */
    u8 pad10[0x9A0 - 0x980];
    s64 x9A0; /* 0x9A0 */
    s64 x9A8; /* 0x9A8 */
    s64 x9B0; /* 0x9B0 */
    u8 pad11[0xA04 - 0x9B8];
    s32 xA04; /* 0xA04 */
    s32 xA08; /* 0xA08 */
    u8 pad12[0xA14 - 0xA0C];
    s32 xA14; /* 0xA14 */
    s32 xA18; /* 0xA18 */
    s32 xA1C; /* 0xA1C */
    u8 pad13[0xA68 - 0xA20];
    s32 xA68; /* 0xA68 */
    u8 pad14[0xAA4 - 0xA6C];
    s32 xAA4; /* 0xAA4 */
    u8 pad15[0xAB4 - 0xAA8];
    s32 xAB4; /* 0xAB4 */
    s32 xAB8; /* 0xAB8 */
    u8 pad16[0xD30 - 0xABC];
    SfdMpvTm tm; /* 0xD30 */
    u8 pad17[0x16B0 - 0x12E0];
    SfdMpvUsr usr[16]; /* 0x16B0 */
    u8 pad18[0x1FC0 - 0x1F30];
    SfdMpvWork *work; /* 0x1FC0 */
    u8 pad19[0x1FC8 - 0x1FC4];
    s32 x1FC8; /* 0x1FC8 */
    s32 x1FCC; /* 0x1FCC */
    u8 pad20[0x1FD8 - 0x1FD0];
    s32 x1FD8; /* 0x1FD8 */
    u8 pad21[0x23A8 - 0x1FDC];
    SfdMpvWork mpvwork; /* 0x23A8 */
    u8 pad22[0x3550 - 0x3448];
    SfdMpvFrmHdr *frm; /* 0x3550 */
    u8 pad23[0x3558 - 0x3554];
    s32 x3558; /* 0x3558 */
    s32 x355C; /* 0x355C */
    SfdMpvTime time[8]; /* 0x3560 */
} SfdMpvHn;

extern const s32 lbl_80518708[9];
extern const SfdMpvDf lbl_8051872C;
extern const SfdMpvDf lbl_8051874C;
extern const s32 lbl_80518908[9];
u8 lbl_805CB664[0x12024];
/* The parameters the library keeps between handles: separate globals (GC/2.7 lays .bss out in
 * reverse order of definition), reached through one pooled base in fn_803F87EC (wave 53). */
SfdMpvPrm lbl_805CB640;
void *lbl_805CB638[2];
void *lbl_805CB5F8[16];
u8 *lbl_805CB5F4;
s32 lbl_805CB5F0;
s32 lbl_805CB5EC;
s32 lbl_805CB5E8;



s32 fn_803F1378(void *hn);
void fn_803F1338(void *lock);
void fn_803F1358(void *lock);
s32 fn_803FC0D8(void *hn, s32 id);
void fn_803FC178(void *hn, s32 id, s32 val);
void *memcpy(void *dst, const void *src, u32 n);
void *memset(void *dst, s32 c, u32 n);
s32 fn_803EF8B8(SfdMpvHn *hn, s32 i, SfdSjInfo *out);
s32 fn_803EF558(SfdMpvHn *hn, s32 i, s32 n);
void fn_803EF370(SfdMpvHn *hn, s32 i, s32 n);
s32 fn_803C9A7C(void *sj, s32 a, s32 b);
s32 fn_803FC728(SfdMpvHn *hn, SfdMpvOut *out);
void fn_803FD904(SfdMpvTc *tc, s32 a);
void fn_803FD868(SfdMpvTm *tm, s32 t);
s32 fn_803FD830(SfdMpvTm *tm, s32 t);
void fn_803FD398(SfdMpvHn *hn, s32 *a, s32 *b);
s32 fn_804021BC(s32 a, s32 b, s32 c, s32 d);
s32 fn_803FC458(SfdMpvHn *hn);
s64 fn_804023A0(s64 a, s64 b, s64 c);
s32 fn_803D7654(u8 *buf, s32 len, s32 n);
s32 fn_803D72D4(u8 *buf, s32 len, s32 n);
void fn_803D7CAC(void *mpv, s32 *a, s32 *b);
void fn_804022CC(void *p, s32 v, s32 n);
void fn_803FCE40(SfdMpvTcv *tc, s32 *a, s32 *b);
s64 fn_803FEA5C(void);
void fn_803FE8A8(SfdMpvTime *t, s64 dt);
void fn_803F9F50(SfdMpvHn *hn, s32 a, s32 type);
s32 fn_803F9BE0(void);
s32 fn_803D94D0(void *mpv, SfdMpvRec *rec, s32 *out);
s32 fn_803D9FD8(void *mpv);
void *fn_803DA2D8(void);
s32 fn_803D79C8(void *mpv, void (*fn)(void *obj, s32 code), void *obj);
s32 fn_803D9EF0(void *mpv, s32 id, s32 val);
void fn_803D9E60(void *mpv, s32 id, s32 *val);
s32 fn_803FC4F0(SfdMpvHn *hn, s32 a, s32 b);
u8 *fn_803D7038(u8 *buf, s32 len, u32 mask);
u32 fn_803D7224(u8 *p);
s32 fn_803D7B38(void *mpv, void *sj, SfdMpvPlanes *pl);
void fn_803DA090(void *mpv, s32 *a, s32 *b);
void fn_803DA39C(void);
s32 fn_803DA4D8(s32 n, void *work);
s32 fn_803F08F0(SfdMpvHn *hn);
s32 fn_803EF390(SfdMpvHn *hn, s32 i, void **sj);
void fn_803EF068(void *sj, s32 *a, s32 *b);
s64 fn_803EF03C(s64 t, u32 v);
s32 fn_803EF2A0(SfdMpvHn *hn, s32 i);
void fn_803EF2B0(SfdMpvHn *hn, s32 i, s32 v);
s32 fn_803EF280(SfdMpvHn *hn, s32 i);
void fn_803EF290(SfdMpvHn *hn, s32 i, s32 v);
s32 fn_803EF3E4(SfdMpvHn *hn, s32 i);
s32 fn_803EF488(SfdMpvHn *hn, s32 i);
s32 fn_803FDCE8(SfdMpvHn *hn, s32 i);
s32 fn_803D7DE8(void *mpv, s32 *st);
void fn_803EF4F4(SfdMpvHn *hn, s32 i, u8 **a, u8 **b);
void fn_803EF498(SfdMpvHn *hn, s32 i, u8 *a, u8 *b);
s32 fn_803EF168(SfdMpvHn *hn, s32 i);
u8 *fn_803D7124(u8 *end, s32 len, u32 mask);
s32 fn_803F0864(void *hn);
s32 fn_803F07B4(void *hn);
s32 fn_803EF478(SfdMpvHn *hn, s32 i);
s32 fn_803D7A90(void *mpv, void *sj);
void fn_803F9EDC(SfdMpvHn *hn, s32 a, s32 type);
s32 fn_803F05D0(SfdMpvHn *hn, s32 *a, s32 *b);
s32 fn_80402344(s32 a, s32 b, s32 c);
void fn_803F0734(SfdMpvHn *hn);
void fn_803D9D04(void *mpv, u8 *buf, s32 size);
s32 fn_803D9580(void *mpv, void *sj);
s32 fn_803D7E48(void *mpv, SfdMpvPic *pic);
void fn_803D9CE0(void *mpv, s32 a, s32 *len);
s32 fn_803FB4C0(SfdMpvHn *hn, s32 idx, u8 *pos, SfdMpvPtsRec *out);
s32 fn_803A8DA8(const void *a, const void *b, u32 n);
void fn_803D7D20(void *mpv, s32 *a, s32 *b, s32 *c);
void fn_803D35D4(void *dst, const void *src, s32 n);
extern const SfdTrnIf lbl_80518560;

/* An identity wrapper around a call's result: it gives the result one more interference
 * neighbour, which is what makes GC/2.7 colour the handle first in fn_803F3BA0 as retail does. */
static inline s32 SfdMpvResult(s32 x) {
    return x;
}

/* The same for a pointer (wave 59, fn_803F770C's backward search): not the original's code, the
 * value is unchanged. Its result is a temporary coalesced into a later web of the caller's pos,
 * so no instruction is added, but the node stays in the graph as an interference neighbour of
 * everything live there (fn_803F770C's code gets two of the three it needs). */
static inline u8 *SfdMpvPtr(u8 *p) {
    return p;
}

static inline void SfdMpvFrmInit(SfdMpvFrm *fr, u8 **buf) {
    fr->x000 = 0;
    fr->x004 = 0;
    fn_803FD904(&fr->tc, 0);
    fr->buf = *buf;
    fr->x038 = 0;
    fr->x03C = 1;
    fr->x040 = 0;
    fr->x044 = 0;
    fr->x048 = 0;
    fr->x04C = 0;
    fr->x050 = 0;
    fr->x058 = -1;
    fn_804022CC(&fr->pic, -1, 0x20);
}

static inline void SfdMpvFrmTime(SfdMpvHn *hn, SfdMpvFrm *fr) {
    fr->x03C = fr->tc.x28;
    fr->x038 = hn->tm.x164 + (fr->tc.x24 - hn->tm.tc118.x24);
    fr->x04C = fr->tc.x24;
    fr->x050 = fr->tc.x24 + hn->tm.x164;
    if (hn->tm.x284 < fr->x038) {
        hn->tm.x284 = fr->x038;
        hn->tm.x288 = fr->x03C;
    }
}

static inline void SfdMpvClrBuf(SfdMpvBuf *b) {
    b->buf = NULL;
    b->count = 0;
    b->size = 0;
    b->pair[0].p = NULL;
    b->pair[0].len = 0;
    b->pair[1].p = NULL;
    b->pair[1].len = 0;
    b->pair[2].p = NULL;
    b->pair[2].len = 0;
    b->pair[3].p = NULL;
    b->pair[3].len = 0;
    b->pair[4].p = NULL;
    b->pair[4].len = 0;
    b->pair[5].p = NULL;
    b->pair[5].len = 0;
    b->pair[6].p = NULL;
    b->pair[6].len = 0;
    b->pair[7].p = NULL;
    b->pair[7].len = 0;
    b->pair[8].p = NULL;
    b->pair[8].len = 0;
    b->pair[9].p = NULL;
    b->pair[9].len = 0;
    b->pair[10].p = NULL;
    b->pair[10].len = 0;
    b->pair[11].p = NULL;
    b->pair[11].len = 0;
    b->pair[12].p = NULL;
    b->pair[12].len = 0;
    b->pair[13].p = NULL;
    b->pair[13].len = 0;
    b->pair[14].p = NULL;
    b->pair[14].len = 0;
    b->pair[15].p = NULL;
    b->pair[15].len = 0;
    b->pair[16].p = NULL;
    b->pair[16].len = 0;
}

static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {
    SfdMpvBuf *b = &hn->work->bufs;
    s32 i;
    u8 *p;
    if (buf == NULL || count == 0 || size == 0) {
        SfdMpvClrBuf(b);
        return 0;
    }
    if (count < hn->x02C + 3) {
        return fn_803F1478(hn, 0xFF000F1D);
    }
    b->buf = buf;
    b->count = count;
    b->size = size;
    b->pair[0].p = buf;
    p = buf + size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = p;
        p += size;
        b->pair[i + 1].len = 0;
    }
    return 0;
}

/* fn_803F4084's copy of SfdMpvSetBuf for the buffer the library keeps between handles
 * (lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC). Retail adds the size to the buffer address in place,
 * after the last store of the old value (add r4,r4,r7): GC/2.7 does that only for an integer
 * variable, so the address is held as a u32 here (as a pointer, buf + size is a new value that the
 * first scheduling pass hoists above the stores, as in fn_803F83FC). The loads come in retail's
 * order (buffer, work, size, count); declared with size before count, both before i, and the
 * address last, the inline's locals take retail's registers (the address must be numbered above i;
 * as a parameter it is numbered below every local; wave 57, probes/CRI_sfd_mpv_w57c2p/q.py). */
static inline s32 SfdMpvSetLibBuf(SfdMpvHn *hn) {
    SfdMpvBuf *b;
    s32 size;
    s32 count;
    s32 i;
    u32 buf;
    buf = (u32)lbl_805CB5F4;
    b = &hn->work->bufs;
    size = lbl_805CB5EC;
    count = lbl_805CB5F0;
    if (buf == 0 || count == 0 || size == 0) {
        SfdMpvClrBuf(b);
        return 0;
    }
    if (count < hn->x02C + 3) {
        return fn_803F1478(hn, 0xFF000F1D);
    }
    b->buf = (u8 *)buf;
    b->count = count;
    b->size = size;
    b->pair[0].p = (u8 *)buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = (u8 *)buf;
        buf += size;
        b->pair[i + 1].len = 0;
    }
    return 0;
}

static inline s32 SfdMpvFrmLess(SfdMpvFrm *a, SfdMpvFrm *b) {
    if (b == NULL) {
        return 1;
    }
    if (a->x048 < b->x048) {
        return 1;
    }
    if (a->x048 > b->x048) {
        return 0;
    }
    if (a->pic.x34 < b->pic.x34) {
        return 1;
    }
    if (a->pic.x34 > b->pic.x34) {
        return 0;
    }
    if (a->pic.x30 < b->pic.x30) {
        return 1;
    }
    if (a->pic.x30 > b->pic.x30) {
        return 0;
    }
    if (a->pic.x68 < b->pic.x68) {
        return 1;
    }
    return 0;
}

static inline s32 SfdMpvSetPrm(SfdMpvHn *hn, s32 id, s32 val) {
    void *mpv;
    if (hn == NULL) {
        mpv = NULL;
    } else {
        if (fn_803F1378(hn) != 0) {
            return fn_803F1478(NULL, 0xFF000181);
        }
        mpv = hn->work->mpv;
    }
    if (id == 5) {
        val = 0;
    }
    if (fn_803D9EF0(mpv, id, val) != 0) {
        return fn_803F1478(hn, 0xFF000F12);
    }
    return 0;
}

/* Finds the next start code whose type bit is in mask in the two chunks of an SJ, also across the
 * chunk boundary (a macro: it sets the caller's code). */
#define SFD_MPV_SPLIT(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)                     \
    n1 = ((si).c1.len < 3) ? (si).c1.len : 3;                                                    \
    n2 = ((si).c2.len < 3) ? (si).c2.len : 3;                                                    \
    memcpy(tmp, (si).c1.data + (si).c1.len - n1, n1);                                            \
    memcpy(tmp + n1, (si).c2.data, n2);                                                          \
    for (i = 0; i < n1 + n2 - 3; i++) {                                                          \
        if ((t = fn_803D7224(&tmp[i])) & (mask)) {                                               \
            code = t;                                                                            \
            pos = (si).c1.data + (si).c1.len - n1 + i;                                           \
            goto found;                                                                          \
        }                                                                                        \
    }

#define SFD_MPV_FIND(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)                        \
    pos = fn_803D7038((si).c1.data, (si).c1.len, (mask));                                        \
    if (pos != NULL) {                                                                           \
        code = fn_803D7224(pos);                                                                 \
    } else if ((si).c2.len == 0) {                                                               \
        pos = NULL;                                                                              \
    } else {                                                                                     \
        SFD_MPV_SPLIT(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)                        \
        pos = fn_803D7038((si).c2.data, (si).c2.len, (mask));                                    \
        if (pos != NULL) {                                                                       \
            code = fn_803D7224(pos);                                                             \
        } else {                                                                                 \
            pos = NULL;                                                                          \
        }                                                                                        \
    }                                                                                            \
found:

/* fn_803F7368's copy of the split search: n1 by if/else (a later web of n1, so its load is
 * coalesced into it and it is numbered below n2) and lim = n1 + n2 - 3. */
#define SFD_MPV_SPLIT2(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)                    \
    if ((si).c1.len < 3) {                                                                       \
        n1 = (si).c1.len;                                                                        \
    } else {                                                                                     \
        n1 = 3;                                                                                  \
    }                                                                                            \
    n2 = ((si).c2.len < 3) ? (si).c2.len : 3;                                                    \
    memcpy(tmp, (si).c1.data + (si).c1.len - n1, n1);                                            \
    memcpy(tmp + n1, (si).c2.data, n2);                                                          \
    lim = n1 + n2 - 3;                                                                           \
    p = tmp;                                                                                     \
    for (i = 0; i < lim; p++, i++) {                                                             \
        if ((t = fn_803D7224(p)) & (mask)) {                                                     \
            code = t;                                                                            \
            pos = (si).c1.data + (si).c1.len - n1 + i;                                           \
            goto found;                                                                          \
        }                                                                                        \
    }

#define SFD_MPV_FIND2(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)                     \
    pos = fn_803D7038((si).c1.data, (si).c1.len, (mask));                                        \
    if (pos != NULL) {                                                                           \
        code = fn_803D7224(pos);                                                                 \
    } else if ((si).c2.len == 0) {                                                               \
        pos = NULL;                                                                              \
    } else {                                                                                     \
        SFD_MPV_SPLIT2(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)                    \
        pos = fn_803D7038((si).c2.data, (si).c2.len, (mask));                                    \
        if (pos != NULL) {                                                                       \
            code = fn_803D7224(pos);                                                             \
        } else {                                                                                 \
            pos = NULL;                                                                          \
        }                                                                                        \
    }                                                                                            \
found:

#define SFD_MPV_FINDB(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)                        \
    if ((si).c2.len != 0) {                                                                      \
        pos = SfdMpvPtr(fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask)));           \
        if (pos != NULL) {                                                                       \
            code = fn_803D7224(pos);                                                             \
            goto found;                                                                          \
        }                                                                                        \
        SFD_MPV_SPLIT(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)                        \
    }                                                                                            \
    pos = SfdMpvPtr(fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask)));               \
    if (pos != NULL) {                                                                           \
        code = fn_803D7224(pos);                                                                 \
    } else {                                                                                     \
        pos = NULL;                                                                              \
    }                                                                                            \
found:

/* The next frame's time code. Both callers compile it under opt_lifetimes off; the locals'
 * declaration order (h, m, s, n, odd, fps) is the order retail colours them in reverse, and the
 * frame number is kept in n (n %= fps) rather than a variable of its own (wave 59). */
static inline void SfdMpvTcNext(SfdMpvTc *tc, SfdMpvTcv *v) {
    s32 h;
    s32 m;
    s32 s;
    s32 n;
    s32 odd;
    s32 fps;
    s32 fld;
    fps = lbl_80518708[tc->v.rate];
    fld = tc->v.x1c + tc->v.x1e;
    n = tc->v.tref + 1;
    n = tc->v.f + n;
    n += fld / 2;
    odd = fld % 2;
    s = tc->v.s;
    m = tc->v.m;
    h = tc->v.h;
    s += n / fps;
    n %= fps;
    m += s / 60;
    s %= 60;
    h += m / 60;
    m %= 60;
    if (tc->v.drop != 0 && s == 0 && m % 10 != 0 && (n == 0 || n == 1)) {
        n = 2;
    }
    v->rate = tc->v.rate;
    v->drop = tc->v.drop;
    v->h = h;
    v->m = m;
    v->s = s;
    v->f = n;
    v->x1e = odd;
}

static inline SfdMpvFrmInfo *SfdMpvGetFrmInfo(SfdMpvHn *hn, SfdMpvWork *w) {
    if (hn->frm == NULL) {
        return NULL;
    }
    if (w->x088 > 0) {
        return NULL;
    }
    return &hn->frm->info;
}
SfdMpvFrm *fn_803F9064(SfdMpvHn *hn, u8 *pic);
SfdMpvFrm *fn_803F8FC0(SfdMpvHn *hn, s32 id);
s32 *fn_803F8F74(SfdMpvHn *hn, SfdMpvFrm *fr);
void fn_803F8F64(SfdMpvHn *hn);
s32 fn_803F8F58(SfdMpvHn *hn);
void fn_803F8F4C(SfdMpvHn *hn, s32 v);
s32 fn_803F8EB0(SfdMpvHn *hn);
SfdMpvFrm *fn_803F8E1C(SfdMpvHn *hn);
void fn_803F8E08(SfdMpvFrm *fr);
void fn_803F8DF4(SfdMpvFrm *fr);
void fn_803F8DE0(SfdMpvFrm *fr);
void fn_803F8DAC(SfdMpvFrm *fr);
void fn_803F8D80(SfdMpvFrm *fr);
SfdMpvFrm *fn_803F8C30(SfdMpvHn *hn);
s32 fn_803F8BD0(SfdMpvHn *hn);
SfdMpvFrm *fn_803F8974(SfdMpvHn *hn);
s32 fn_803F894C(SfdMpvHn *hn);
void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs);
void fn_803F8764(u8 *buf, s32 w, s32 h, SfdMpvPlane *pl);
s32 fn_803F86B8(SfdMpvHn *hn, s32 id, s32 val);
s32 fn_803F861C(SfdMpvHn *hn, s32 *val, u32 size);
void fn_803F85A0(SfdMpvHn *hn, s32 *val, s32 n);
s32 fn_803F83FC(SfdMpvHn *hn, u8 *buf, s32 count, s32 size);
s32 fn_803F8348(void);
s32 fn_803F82D4(void);
s32 fn_803F82B0(void);
s32 fn_803F8290(SfdMpvHn *hn);
s32 fn_803F7E74(SfdMpvHn *hn);
s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more);
s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q);
s32 fn_803F6DB8(SfdMpvHn *hn, s32 len, s32 code, s32 flag, s32 *more);
s32 fn_803F6A70(SfdMpvHn *hn, SfdSj *sj);
s32 fn_803F5F78(SfdMpvHn *hn, SfdChunk *ck, SfdSj *sj, s32 code, s32 *res);
void fn_803F5AA8(SfdMpvHn *hn, SfdMpvPic *pic, s32 reset);
void fn_803F5858(SfdMpvHn *hn, SfdMpvPic *pic, s64 t, s32 on);
void fn_803F567C(s64 t, s32 rate, s32 drop, s32 bias, SfdMpvTcv *tc);
s32 fn_803F5134(SfdMpvHn *hn, SfdMpvSeq *pic);
s32 fn_803F4D04(SfdMpvHn *hn, SfdChunk *ck);
s32 fn_803F47F4(SfdMpvHn *hn, void *sj);
s32 fn_803F4584(SfdMpvHn *hn, SfdMpvPic *pic, SfdMpvPlanes *pl, SfdMpvFrm **out);
s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask);
s32 fn_803F4084(SfdMpvHn *hn);
s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w);
void fn_803F3CB0(void *obj, s32 code);
s32 fn_803F3BA0(SfdMpvHn *hn);
s32 fn_803F3B98(void);
s32 fn_803F3B90(void);
s32 fn_803F3B80(SfdMpvHn *hn);
s32 fn_803F3B78(void);
s32 fn_803F3B50(SfdMpvHn *hn);
s32 fn_803F3B28(SfdMpvHn *hn);
s32 fn_803F3A58(SfdMpvHn *hn, SfdMpvOut **out, s32 *id);
void fn_803F37F4(SfdMpvHn *hn, SfdMpvFrm *fr, SfdMpvOut **out);
s32 fn_803F36D8(SfdMpvHn *hn, u8 *pic, s32 id);
s32 fn_803F3564(SfdMpvHn *hn);

SfdMpvFrm *fn_803F9064(SfdMpvHn *hn, u8 *pic) {
    s32 i;
    SfdMpvFrm *fr = hn->work->frm;
    SfdMpvUsr *u = hn->usr;
    for (i = 0; i < 16; i++, u++) {
        if ((u8 *)&u->out == pic) {
            return &fr[i];
        }
    }
    return NULL;
}

SfdMpvFrm *fn_803F8FC0(SfdMpvHn *hn, s32 id) {
    SfdMpvFrm *fr = hn->work->frm;
    s32 i;
    for (i = 0; i < 16; i++, fr++) {
        if (fr->x058 == id) {
            return fr;
        }
    }
    return NULL;
}

s32 *fn_803F8F74(SfdMpvHn *hn, SfdMpvFrm *fr) {
    s32 i;
    SfdMpvWork *w;
    SfdMpvFrm *p;
    i = 0;
    w = hn->work;
    for (p = w->frm; i < w->x178; i++, p++) {
        if (p == fr) {
            return &hn->usr[i].ref;
        }
    }
    return NULL;
}

void fn_803F8F64(SfdMpvHn *hn) {
    hn->work->x07C = 1;
}

s32 fn_803F8F58(SfdMpvHn *hn) {
    return hn->work->x07C;
}

void fn_803F8F4C(SfdMpvHn *hn, s32 v) {
    hn->work->x080 = v;
}

s32 fn_803F8EB0(SfdMpvHn *hn) {
    s32 lock[2];
    SfdMpvWork *w;
    SfdMpvFrm *fr;
    s32 n;
    s32 i;
    fn_803F1358(lock);
    w = hn->work;
    n = 0;
    fr = w->frm;
    for (i = 0; i < w->x178; i++, fr++) {
        if ((fr->x000 == 2 || fr->x000 == 4) && fr->x058 == -1) {
            n++;
        }
    }
    if (w->x07C == 1 && n == 0) {
        n = -1;
    }
    fn_803F1338(lock);
    return n;
}

SfdMpvFrm *fn_803F8E1C(SfdMpvHn *hn) {
    SfdMpvFrm *fr;
    s32 i;
    SfdMpvWork *w;
    s32 lock[2];
    s32 n;
    fn_803F1358(lock);
    w = hn->work;
    n = w->x178;
    fr = w->frm;
    for (i = 0; i < n; i++, fr++) {
        if (fr->x000 == 0 && fr->x004 == 0) {
            fr->x000 = 1;
            break;
        }
    }
    if (i == n) {
        fr = NULL;
    }
    fn_803F1338(lock);
    return fr;
}

void fn_803F8E08(SfdMpvFrm *fr) {
    if (fr == NULL) {
        return;
    }
    fr->x000 = 0;
}

void fn_803F8DF4(SfdMpvFrm *fr) {
    if (fr == NULL) {
        return;
    }
    fr->x000 = 2;
}

void fn_803F8DE0(SfdMpvFrm *fr) {
    if (fr == NULL) {
        return;
    }
    fr->x000 = 4;
}

void fn_803F8DAC(SfdMpvFrm *fr) {
    if (fr == NULL) {
        return;
    }
    if (fr->x000 == 4) {
        fr->x000 = 3;
    } else {
        fr->x000 = 0;
    }
    fr->x058 = -1;
}

void fn_803F8D80(SfdMpvFrm *fr) {
    if (fr == NULL) {
        return;
    }
    if (fr->x000 == 4) {
        fr->x000 = 2;
    } else {
        fr->x000 = 0;
    }
}

SfdMpvFrm *fn_803F8C30(SfdMpvHn *hn) {
    SfdMpvFrm *best;
    s32 i;
    s32 n;
    s32 lock[2];
    SfdMpvFrm *fr;
    SfdMpvWork *w;
    fn_803F1358(lock);
    w = hn->work;
    best = NULL;
    n = 0;
    fr = w->frm;
    for (i = 0; i < w->x178; i++, fr++) {
        if ((fr->x000 == 2 || fr->x000 == 4) && fr->x058 == -1) {
            n++;
            if (SfdMpvFrmLess(fr, best) != 0) {
                best = fr;
            }
        }
    }
    if (n == 1 && w->x07C == 0 && w->x080 == 0) {
        best = NULL;
    }
    fn_803F1338(lock);
    return best;
}

s32 fn_803F8BD0(SfdMpvHn *hn) {
    if (fn_803F1378(hn) != 0) {
        fn_803F1478(NULL, 0xFF000183);
        return 0;
    }
    return fn_803F8974(hn) != NULL;
}

SfdMpvFrm *fn_803F8974(SfdMpvHn *hn) {
    s32 n;
    s32 i;
    SfdMpvFrm *fr;
    SfdMpvWork *w;
    SfdMpvFrm *best;
    s32 lock[2];
    SfdMpvFrm *next;
    fn_803F1358(lock);
    if (hn->x048 != 4) {
        next = NULL;
    } else {
        w = hn->work;
        best = NULL;
        next = NULL;
        n = 0;
        fr = w->frm;
        for (i = 0; i < w->x178; i++, fr++) {
            if ((fr->x000 == 2 || fr->x000 == 4) && fr->x058 == -1) {
                n++;
                if (SfdMpvFrmLess(fr, best) != 0) {
                    next = best;
                    best = fr;
                } else if (SfdMpvFrmLess(fr, next) != 0) {
                    next = fr;
                }
            }
        }
        if (w->x07C == 0) {
            n--;
        }
        if (n <= 0) {
            next = NULL;
        } else if (n == 1) {
            next = NULL;
        }
        if (next != NULL && fn_803FC0D8(hn, 0xF) != 0 && fn_803FC4F0(hn, next->x038, next->x03C) == 0) {
            next = NULL;
        }
    }
    fn_803F1338(lock);
    return next;
}

s32 fn_803F894C(SfdMpvHn *hn) {
    s32 id = hn->x05C++;
    if (hn->x05C < 0) {
        hn->x05C = 0;
    }
    return id;
}

void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {
    s32 i;
    lbl_805CB640 = *prm;
    lbl_805CB640.x10 = NULL;
    lbl_805CB640.x20 = NULL;
    lbl_805CB638[0] = (void *)((wk[0] + 31) & ~31);
    lbl_805CB638[1] = (void *)((wk[1] + 31) & ~31);
    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            lbl_805CB5F8[i] = (void *)((bufs[i] + 31) & ~31);
        } else {
            lbl_805CB5F8[i] = NULL;
        }
    }
}

void fn_803F8764(u8 *buf, s32 w, s32 h, SfdMpvPlane *pl) {
    s32 mbw = (w + 15) / 16 * 16;
    s32 ypitch = (mbw + 31) / 32 * 32;
    s32 cpitch = (mbw / 2 + 31) / 32 * 32;
    s32 mbh = (h + 15) / 16 * 16;
    pl->x0e = ypitch;
    pl->x0c = cpitch;
    pl->x08 = buf;
    pl->x00 = pl->x08 + mbh * ypitch;
    pl->x04 = pl->x00 + mbh / 2 * cpitch;
}

s32 fn_803F86B8(SfdMpvHn *hn, s32 id, s32 val) {
    return SfdMpvSetPrm(hn, id, val);
}

s32 fn_803F861C(SfdMpvHn *hn, s32 *val, u32 size) {
    void *mpv = hn->work->mpv;
    s32 i;
    s32 n;
    if (mpv == NULL) {
        return 0;
    }
    n = (size / 4 > 16) ? 16 : size / 4;
    for (i = 0; i < n; i++) {
        fn_803D9E60(mpv, i, &val[i]);
    }
    return n;
}

void fn_803F85A0(SfdMpvHn *hn, s32 *val, s32 n) {
    void *mpv = hn->work->mpv;
    s32 i;
    if (mpv != NULL) {
        for (i = 0; i < n; i++) {
            fn_803D9EF0(mpv, i, val[i]);
        }
    }
}

s32 fn_803F83FC(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000185);
    }
    return SfdMpvSetBuf(hn, buf, count, size);
}

s32 fn_803F8348(void) {
    s32 err;
    if (fn_803F82D4() != 0) {
        for (;;) {
        }
    }
    if ((err = fn_803DA4D8(8, lbl_805CB664)) != 0) {
        return fn_803F1478(NULL, (err == 0xFF03FF05) ? 0xFF000F13 : 0xFF000F01);
    }
    memset(&lbl_805CB640, 0, sizeof(lbl_805CB640));
    memset(lbl_805CB638, 0, sizeof(lbl_805CB638));
    memset(lbl_805CB5F8, 0, sizeof(lbl_805CB5F8));
    lbl_805CB5E8 = 0;
    return 0;
}

/* The library's size checks, kept as retail has them: the sizes are read from variables, so the
 * compares of two constants stay in the code. */
s32 fn_803F82D4(void) {
    s32 a = 0x80;
    s32 size = 0x204;
    s32 n = 4;
    if (a != 0x80) {
        return fn_803F1478(NULL, 0xFF000F1A);
    }
    if (size > 0x204) {
        return fn_803F1478(NULL, 0xFF000F1A);
    }
    if (n != 4) {
        return fn_803F1478(NULL, 0xFF000F1E);
    }
    return 0;
}

s32 fn_803F82B0(void) {
    fn_803DA39C();
    return 0;
}

s32 fn_803F8290(SfdMpvHn *hn) {
    return fn_803F7E74(hn);
}

static inline s32 SfdMpvInFull(SfdMpvHn *hn) {
    void *mpv;
    SfdMpvWork *w = hn->work;
    s32 st;
    s32 k;
    s32 m;
    mpv = w->mpv;
    if (fn_803EF280(hn, hn->x1FC8) == 1) {
        return 1;
    }
    if (hn->x078 != 0 && hn->x0F4 == 0) {
        return 1;
    }
    fn_803D7DE8(mpv, &st);
    if (st == 0x3FFFF) {
        return 1;
    }
    if (fn_803EF3E4(hn, 1) >= w->x114) {
        return 1;
    }
    k = fn_803FDCE8(hn, 1) == 0;
    m = fn_803EF488(hn, k);
    if (fn_803EF3E4(hn, k) >= m) {
        return 1;
    }
    return 0;
}

static inline s32 SfdMpvOutFull(SfdMpvHn *hn) {
    s32 lim;
    s32 n;
    s32 m;
    if (fn_803F8F58(hn) != 0) {
        return 1;
    }
    lim = hn->xA68;
    m = hn->x02C;
    if (lim == -1) {
        lim = m;
    }
    if (m < lim) {
        lim = m;
    }
    n = fn_803F8EB0(hn);
    if (hn->x058 == 2) {
        n += hn->x968;
    }
    if (n >= lim) {
        if (SfdMpvInFull(hn) != 0) {
            return 1;
        }
    }
    return 0;
}

static inline s32 SfdMpvDone(SfdMpvHn *hn, s32 n) {
    if (fn_803F8F58(hn) != 0) {
        if (n == 0) {
            return 1;
        }
        if (hn->x058 == 1 && n == 1 && hn->x968 > hn->x96C) {
            return 1;
        }
    }
    return 0;
}

static inline void SfdMpvStartDec(SfdMpvHn *hn, SfdMpvRec *rp, s32 *op) {
    SfdMpvWork *w;
    void *mpv;
    w = hn->work;
    mpv = w->mpv;
    rp->data = (u8 *)fn_803FC0D8(hn, 0x5D);
    rp->len = fn_803FC0D8(hn, 0x5E);
    if (rp->data != NULL && (u32)rp->len != 0 && w->x078 == 0xC0 && fn_803D94D0(mpv, rp, op) == 0) {
        w->x074 = 2;
        w->x078 = 0xC8;
    }
}

static inline void SfdMpvChkOut(SfdMpvHn *hn) {
    s32 sjo;
    s32 sji;
    sjo = hn->x1FCC;
    sji = hn->x1FC8;
    if (fn_803EF2A0(hn, sjo) != 1 && fn_803EF2A0(hn, sji) == 1 && SfdMpvOutFull(hn) != 0) {
        fn_803EF2B0(hn, sjo, 1);
        if (hn->tm.tc118.x24 != 0x7FFFFFFF) {
            hn->tm.tc118.valid = 1;
        }
    }
}

s32 fn_803F7E74(SfdMpvHn *hn) {
    SfdMpvRec rec;
    s32 out;
    s32 err;
    s32 c;
    s32 b;
    s32 more;
    s32 a;
    s32 y;
    s32 x;
    void *sj;
    s32 n;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    if (fn_803EF280(hn, hn->x1FCC) == 1) {
        return 0;
    }
    if (fn_803FC0D8(hn, 0x1C) != 0 && fn_803F08F0(hn) != -1) {
        SfdMpvSetPrm(hn, 5, 0);
    }
    if (hn->x048 == 2) {
        SfdMpvStartDec(hn, &rec, &out);
    }
    do {
        if ((err = fn_803F770C(hn, &a, &b, &c)) != 0) {
            break;
        }
        if ((err = fn_803F6DB8(hn, a, b, c, &more)) != 0) {
            break;
        }
    } while (more != 0);
    fn_803EF390(hn, hn->x1FC8, &sj);
    if (sj != NULL) {
        fn_803EF068(sj, &x, &y);
        hn->x9A0 = fn_803EF03C(hn->x9A0, x);
    }
    SfdMpvChkOut(hn);
    n = fn_803F8EB0(hn);
    if (n == -1 || SfdMpvDone(hn, n) != 0) {
        fn_803EF290(hn, hn->x1FCC, 1);
        if (hn->x950 == 0) {
            fn_803FC178(hn, 5, 0);
        }
    }
    return err;
}

static inline s32 SfdMpvChkSpace(SfdMpvHn *hn) {
    s32 sj = hn->x1FC8;
    if (fn_803EF488(hn, sj) - fn_803EF168(hn, sj) < hn->x028) {
        return fn_803F1478(hn, 0xFF000F1C);
    }
    return 0;
}

static inline s32 SfdMpvOff(SfdSjInfo *si, u8 *p) {
    if (si->c1.data <= p && p < si->c1.data + si->c1.len) {
        return p - si->c1.data;
    }
    if (si->c2.data <= p && p < si->c2.data + si->c2.len) {
        return si->c1.len + (p - si->c2.data);
    }
    return 0;
}

/* fn_803F770C's first search across the chunk boundary (tmp holds the last n1 bytes of c1 and
 * the first n2 of c2), then in c2; the position and code go out through pos and code. Written as
 * a helper so that its counter is a local of an expanded inline: GC/2.7 then numbers it above the
 * caller's common subexpressions, which retail's colours need (as the macro's i it is a later web
 * of the caller's i, numbered below them). */
static inline void SfdMpvSplitFind(SfdSjInfo *si, u8 *tmp, s32 n1, s32 n2, u32 mask, u8 **pos, u32 *code) {
    s32 i;
    u32 t;
    for (i = 0; i < n1 + n2 - 3; i++) {
        if ((t = fn_803D7224(&tmp[i])) & mask) {
            *code = t;
            *pos = si->c1.data + si->c1.len - n1 + i;
            return;
        }
    }
    *pos = fn_803D7038(si->c2.data, si->c2.len, mask);
    if (*pos != NULL) {
        *code = fn_803D7224(*pos);
    } else {
        *pos = NULL;
    }
}

/* Matching since wave 61. Not the original's code in three places, each without effect on what the
 * function does, kept for the head block's schedule and code's register (wave 61 note at the top):
 * - `#pragma opt_dead_assignments off` round this one function keeps the two dead stores below;
 * - `code = 0;` before the c1.len check is dead (the check's path returns 0 without reading code,
 *   and code is set again after it): it is code's first lifetime, so the head search's
 *   `code = 0;` becomes a later one, which GC/2.7 numbers as a compiler temporary;
 * - `err = 0;` after the check is dead (err is not read again): a temporary's `li 0` right before
 *   code's. The back end's common-subexpression pass then turns code's li into `mr code,err`; in the
 *   first scheduling pass err's li frees that copy and goes first, and the copy precedes the copy of
 *   c1.len into r4 (equal class, source order), so the c1.len value is live where code is defined
 *   (the 27th neighbour retail's colours need). The allocator coalesces err's zero into code and
 *   deletes both copies; the second pass puts the li after lwz r3, as retail has it. */
#pragma opt_dead_assignments off
s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {
    s32 sj;
    SfdSjInfo si;
    u8 tmp1[8];
    u8 tmp2[8];
    u8 tmp3[8];
    u8 tmp4[8];
    u8 *q;
    u8 *r;
    s32 err;
    u32 code;
    u32 c;
    u32 t;
    u8 *pos;
    s32 n1;
    s32 n2;
    s32 lim;
    u8 *p;
    s32 i;
    u8 *end;
    sj = hn->x1FC8;
    *len = 0;
    *pcode = 0;
    *more = 0;
    if ((err = fn_803EF8B8(hn, sj, &si)) != 0) {
        return err;
    }
    code = 0;   /* dead (see above) */
    if (si.c1.len == 0) {
        return 0;
    }
    err = 0;    /* dead (see above) */
    code = 0;
    pos = fn_803D7038(si.c1.data, si.c1.len, 0xCE);
    if (pos != NULL) {
        code = fn_803D7224(pos);
    } else if (si.c2.len == 0) {
        pos = NULL;
    } else {
        n1 = (si.c1.len < 3) ? si.c1.len : 3;
        n2 = (si.c2.len < 3) ? si.c2.len : 3;
        memcpy(tmp1, si.c1.data + si.c1.len - n1, n1);
        memcpy(tmp1 + n1, si.c2.data, n2);
        SfdMpvSplitFind(&si, tmp1, n1, n2, 0xCE, &pos, &code);
    }
    if (pos != si.c1.data) {
        if (pos != NULL) {
            *len = SfdMpvOff(&si, pos);
        } else {
            n1 = si.c1.len + si.c2.len - 3;
            *len = (n1 < 0) ? 0 : n1;
        }
        if (*len > 0) {
            *more = 1;
        }
        return 0;
    }
    *pcode = code;
    *len = 4;
    if (code & 0x80) {
        return 0;
    }
    fn_803EF4F4(hn, sj, &q, &r);
    if (fn_803F7368(&si, code, q) != 0) {
        q = NULL;
        if (si.c2.len == 0) {
            end = si.c1.data + si.c1.len;
        } else {
            end = si.c2.data + si.c2.len;
        }
        if (r != end) {
            r = end;
            SFD_MPV_FINDB(si, 0xCC, tmp2, pos, c, t, n1, n2, lim, p, i, found2)
            q = pos;
            fn_803EF498(hn, sj, pos, r);
        }
    }
    if (q == NULL) {
        return SfdMpvChkSpace(hn);
    }
    switch (fn_803D7224(q)) {
    case 8:
        if (code & 0x40) {
            SFD_MPV_FIND(si, 8, tmp3, pos, c, t, n1, n2, lim, p, i, found3)
            if (pos == NULL || pos == q) {
                return SfdMpvChkSpace(hn);
            }
        }
        break;
    case 4:
        if (code & 0x48) {
            SFD_MPV_FIND(si, 4, tmp4, pos, c, t, n1, n2, lim, p, i, found4)
            if (pos == NULL || pos == q) {
                return SfdMpvChkSpace(hn);
            }
        }
        break;
    case 0x40:
    case 0x80:
        break;
    }
    *len = SfdMpvOff(&si, q);
    return 0;
}

#pragma opt_dead_assignments reset
s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {
    u8 buf[4];
    u8 tmp3[8];
    u8 tmp4[8];
    u32 c;
    u32 t;
    u8 *pos;
    u8 *pos2;
    s32 n1;
    s32 n2;
    s32 lim;
    u8 *p;
    s32 i;
    if (q == NULL) {
        return 1;
    }
    if (q == si->c1.data) {
        return 1;
    }
    if (q > si->c1.data && q - si->c1.data <= 3) {
        return 1;
    }
    if (q >= si->c1.data && q < si->c1.data + si->c1.len) {
        i = (q + 4) - (si->c1.data + si->c1.len);
        if (i > 0) {
            if (i > si->c2.len) {
                return 1;
            }
            memcpy(buf, q, 4 - i);
            memcpy(buf + 4 - i, si->c2.data, i);
        } else {
            memcpy(buf, q, 4);
        }
    } else if (q >= si->c2.data && q < si->c2.data + si->c2.len) {
        /* n1's first web: the case 8/4 splits' n1 webs come after it (SFD_MPV_SPLIT2). */
        n1 = (q + 4) - (si->c2.data + si->c2.len);
        if (n1 > 0) {
            return 1;
        }
        memcpy(buf, q, 4);
    } else {
        return 1;
    }
    switch (fn_803D7224(buf)) {
    case 8:
        if (code & 0x40) {
            SFD_MPV_FIND2(*si, 8, tmp3, pos, c, t, n1, n2, lim, p, i, found3)
            if (pos == NULL || pos == q) {
                return 1;
            }
        }
        break;
    case 4:
        if (code & 0x48) {
            SFD_MPV_FIND2(*si, 4, tmp4, pos2, c, t, n1, n2, lim, p, i, found4)
            if (pos2 == NULL || pos2 == q) {
                return 1;
            }
        }
        break;
    case 0x40:
    case 0x80:
        break;
    default:
        return 1;
    }
    return 0;
}

static inline void SfdMpvGetData(SfdMpvHn *hn, SfdChunk *ck) {
    SfdSjInfo si;
    if (fn_803EF8B8(hn, hn->x1FC8, &si) != 0) {
        ck->data = NULL;
        ck->len = 0;
    } else {
        *ck = si.c1;
    }
}

/* fn_803F6DB8's skip of a picture: mpv is read in a block local after the two time code walks
 * (numbered above them, coloured as retail's r25). */
static inline s32 SfdMpvSkipDec(SfdMpvHn *hn, SfdSj *sj) {
    SfdMpvTc *src;
    SfdMpvTc *dst;
    SfdMpvWork *w;
    s32 used;
    s32 res;
    s32 err;
    { SfdMpvTc *p = &hn->tm.tcC0; src = p++; }
    { SfdMpvTc *p = &hn->tm.tcEC; dst = p++; }
    w = hn->work;
    {
        void *mpv = w->mpv;
        if (src->x24 < hn->tm.tc118.x24) {
            *dst = *src;
        }
        used = fn_803C9A7C(sj, 0, 1);
        res = fn_803D7A90(mpv, sj);
        used = fn_803C9A7C(sj, 0, 1) - used;
        switch (res) {
        case 0:
            err = 0;
            break;
        case -2:
            if (used > 0) {
                err = 0;
            } else {
                err = fn_803F1478(hn, -2);
            }
            break;
        case -3:
            if (used > 0) {
                err = 0;
            } else {
                err = fn_803F1478(hn, -3);
            }
            break;
        default:
            err = fn_803F1478(hn, 0xFF000F07);
            break;
        }
        fn_803EF370(hn, hn->x1FC8, used);
        hn->x9A8 += used;
        if (err != 0) {
            return err;
        }
        if ((s8)w->pic.b[4] == 0) {
            w->x16C = 1;
        }
        fn_803F9EDC(hn, 1, w->pic.x18);
    }
    return 0;
}

static inline s32 SfdMpvIsEnd(SfdMpvHn *hn, s32 len, s32 code) {
    if (code == 0x80) {
        return 1;
    }
    if (len <= 4 && fn_803EF280(hn, hn->x1FC8) == 1) {
        return 1;
    }
    return 0;
}

static inline void SfdMpvSetEnd(SfdMpvHn *hn, s32 sj) {
    if (hn->x1FD8 < 0) {
        hn->x1FD8 = fn_803EF478(hn, sj) + 4;
    }
}

s32 fn_803F6DB8(SfdMpvHn *hn, s32 len, s32 code, s32 flag, s32 *more) {
    s32 err;
    SfdSj *sj;
    SfdSj *s;
    SfdMpvTc *tc;
    SfdMpvTc *p;
    SfdMpvWork *w;
    SfdChunk cd;
    SfdChunk ck;
    s32 res;
    s32 n;
    *more = 0;
    w = hn->work;
    n = hn->x1FC8;
    hn->x978 = 0;
    if (w->x078 != 0xCC || w->x170 == 0) {
        code &= 0xCC;
    }
    if ((err = fn_803EF390(hn, n, (void **)&sj)) != 0) {
        return 0;
    }
    if (sj == NULL) {
        return 0;
    }
    if (code & 0xC8) {
        fn_803F8F4C(hn, 1);
    }
    if (code == 0x80) {
        p = &hn->tm.tc94;
        tc = p++;
        SfdMpvSetEnd(hn, hn->x1FC8);
        if (tc->x24 < 0) {
            *tc = hn->tm.tc68;
        }
    }
    if (code == 0x80 && fn_803F0864(hn) != 0) {
        if (fn_803F6A70(hn, sj) == 0) {
            *more = 1;
        }
        goto end;
    }
    if (code == 0x80 && fn_803F07B4(hn) != 0) {
        s = sj;
        for (;;) {
            s->vt->getchunk(s, 1, 4, &ck);
            if (ck.len == 4 && (s32)fn_803D7224(ck.data) == 0x80) {
                s->vt->putchunk(s, 0, &ck);
                fn_803EF370(hn, hn->x1FC8, 4);
                hn->x9A8 += 4;
                continue;
            }
            s->vt->ungetchunk(s, 1, &ck);
            *more = 1;
            goto end;
        }
    }
    if (flag == 0 && SfdMpvIsEnd(hn, len, code) != 0) {
        fn_803F8F64(hn);
        goto end;
    }
    if (flag == 0 && len <= 4) {
        hn->x978 = 1;
        goto end;
    }
    if (code & 0x4C) {
        SfdMpvGetData(hn, &cd);
        if ((err = fn_803F5F78(hn, &cd, sj, code, &res)) != 0) {
            return err;
        }
        if (res == 0) {
            if (code & w->x078) {
                w->x078 = 0xCC;
            }
            w->x170 = 1;
        }
        if (code == 0x40 && res == -2) {
            w->x078 = 0xC0;
        }
        *more = 1;
        goto end;
    }
    if (code & 2) {
        SfdMpvGetData(hn, &cd);
        if (fn_803F4D04(hn, &cd) != 0) {
            s = sj; /* sj then a split web of s, numbered above the inline's w */
            err = SfdMpvSkipDec(hn, s);
            if (err == 0) {
                *more = 1;
            }
            goto end;
        }
        err = fn_803F47F4(hn, sj);
        goto end;
    }
    if (code != 0x80 && fn_803F42F4(hn, sj, 0xCC) > 0) {
        *more = 1;
    }
end:
    return err;
}

/* opt_lifetimes off (wave 59), as for fn_803F5858: SfdMpvTcNext's n is one register through
 * tref + 1, the frame sum and the remainder, and d is one variable for the tc3c.x28 load (the
 * fn_80402344 argument, so d is r4 on every path, as retail has it, and the load is made
 * before the x1F0 update). */
#pragma opt_lifetimes off
s32 fn_803F6A70(SfdMpvHn *hn, SfdSj *sj) {
    SfdMpvWork *w = hn->work;
    SfdMpvTc *tc;
    SfdMpvTc *base;
    SfdMpvTcv v;
    SfdChunk ck;
    s32 b;
    s32 a;
    s32 b2;
    s32 a2;
    s32 d;
    s32 r;
    if (fn_803FC0D8(hn, 6) == 0) {
        {
            SfdMpvTc *p = &hn->tm.tc68;
            SfdMpvTc *q = &hn->tm.tc3c;
            tc = p++;
            base = q++;
        }
        if (tc->valid == 0) {
            d = 0;
        } else {
            SfdMpvTcNext(tc, &v);
            v.tref = 0;
            fn_803FCE40(&v, &a, &b);
            d = a - base->x24;
        }
    } else {
        if (hn->x000[3] != &lbl_80518560) {
            a2 = 0;
            b2 = 44100;
        } else if (fn_803F05D0(hn, &a2, &b2) == 0) {
            d = -1;
            goto check;
        }
        d = hn->tm.tc3c.x28;
        hn->tm.x1F0 += a2;
        d = fn_80402344(hn->tm.x1F0, d, b2) - hn->tm.x164;
        if (d < 0) {
            d = 0;
        }
    check:
        if (d < 0) {
            r = -1;
            goto done;
        }
    }
    if (d > 0) {
        fn_803F0734(hn);
        w->x088++;
    }
    fn_803FD904(&hn->tm.tc3c, 0x7FFFFFFF);
    fn_803FD904(&hn->tm.tc68, -1);
    w->x078 = 0xC0;
    r = 0;
done:
    if (r == -1) {
        return -1;
    }
    for (;;) {
        sj->vt->getchunk(sj, 1, 4, &ck);
        if (ck.len == 4 && (s32)fn_803D7224(ck.data) == 0x80) {
            sj->vt->putchunk(sj, 0, &ck);
            fn_803EF370(hn, hn->x1FC8, 4);
            hn->x9A8 += 4;
            continue;
        }
        sj->vt->ungetchunk(sj, 1, &ck);
        return 0;
    }
}

#pragma opt_lifetimes reset
/* fn_803F5F78's helpers below (SfdMpvTcOut to SfdMpvDecHdr) are source-only inline functions
 * (wave 59). The code is fn_803F5F78's own, in retail's order; as inlines, their locals are
 * placed on the stack ahead of the caller's (nested inlines first) and are numbered above the
 * caller's locals, which gives retail's frame offsets and register colouring.
 * SfdMpvTcOut: not the original's code: tc is reached through a pointer walked once
 * ({ p = ...; tc = p++; }), which is the same address; add propagation does not fold a walked
 * pointer into hn, so retail's addi for &hn->tm.tc68 stays. The caller tests nw first. */
static inline s32 SfdMpvTcOut(SfdMpvHn *hn) {
    SfdMpvTc *tc;
    SfdMpvTcv v;
    s32 a;
    s32 c;
    s32 b;
    s32 k;
    { SfdMpvTc *p = &hn->tm.tc68; tc = p++; }
    if (tc->valid == 0) {
        return 0;
    }
    v = hn->tm.tcv;
    fn_803FCE40(&v, &a, &b);
    fn_803FCE40(&tc->v, &c, &b);
    k = b * fn_803FC0D8(hn, 0x35);
    if (a <= c) {
        return 1;
    }
    if (a >= c + k) {
        return 1;
    }
    return 0;
}

static inline void SfdMpvSetInfo(SfdMpvHn *hn, SfdChunk *ck, s32 st) {
    SfdMpvFrmInfo *info = SfdMpvGetFrmInfo(hn, hn->work);
    if (info != NULL && info->valid == 0) {
        /* h: one pointer to the data/len pair (see SfdMpvFrmInfo); the compare is written with
         * the constant first, which gives retail's operand order. */
        __typeof__(info->x38) *h = &info->x38;
        h->len = (0x200 > ck->len) ? ck->len : 0x200;
        fn_803D35D4(h->data, ck->data, h->len);
        if (st == 0x3FFFF) {
            info->x04 = 0;
            info->x08 = 0;
        } else {
            info->x04 = st * 50;
            info->x08 = 1;
        }
        info->tc = hn->tm.tc3c;
        info->valid = 1;
    }
}

static inline s32 SfdMpvSetSeq(SfdMpvHn *hn, SfdMpvSeq *sq, SfdMpvPic *pic, s32 st, s32 u) {
    sq->x00 = pic->x00;
    sq->x04 = pic->x04;
    sq->x08 = pic->x08;
    sq->x0c = pic->x0C;
    sq->x14 = pic->x10;
    sq->x10 = st;
    sq->x20 = u;
    return fn_803F5134(hn, sq);
}

static inline s32 SfdMpvSetHdr(SfdMpvHn *hn, SfdChunk *ck, SfdMpvPic *pic, void *mpv) {
    SfdMpvSeq *sq;
    SfdMpvWork *w2;
    s32 st;
    s32 u;
    s32 uv;
    s32 x;
    s32 m;
    sq = &hn->seq;
    w2 = hn->work;
    if (sq->x10 != 0) {
        return 0;
    }
    if (fn_803D7DE8(mpv, &st) != 0) {
        return fn_803F1478(hn, 0xFF000F16);
    }
    fn_803D7D20(mpv, &u, &uv, &x);
    if (fn_803FC0D8(hn, 0x3C) == 0) {
        w2->x114 = 0;
    } else {
        m = fn_803EF488(hn, 1);
        if (x == -1) {
            x = u;
        }
        w2->x114 = (x < m) ? x : m;
    }
    SfdMpvSetInfo(hn, ck, st);
    return SfdMpvSetSeq(hn, sq, pic, st, u);
}

/* Turns the time code output on. Retail sets it when d >= 0 (the delta is valid); the source
 * before wave 59 had d < 0. */
static inline void SfdMpvChkOn(SfdMpvHn *hn, SfdMpvPic *pic, s64 d, s32 nw) {
    s32 on;
    on = fn_803FC0D8(hn, 0x34);
    if (on == 0) {
        if (d >= 0 || pic->x30 == 0 || (s8)pic->b[3] != 0 || (nw != 0 && SfdMpvTcOut(hn) != 0)) {
            fn_803FC178(hn, 0x34, 1);
            on = 1;
        }
    }
    if (on == 1) {
        fn_803F5858(hn, pic, d, nw);
    }
}

static inline s32 SfdMpvDecHdr(SfdMpvHn *hn, void *mpv, SfdSj *sj, s32 *res) {
    s32 used;
    s32 err;
    used = fn_803C9A7C(sj, 0, 1);
    *res = fn_803D9580(mpv, sj);
    used = fn_803C9A7C(sj, 0, 1) - used;
    switch (*res) {
    case 0:
        err = 0;
        break;
    case -2:
        if (used > 0) {
            err = 0;
        } else {
            err = fn_803F1478(hn, -2);
        }
        break;
    case -3:
        if (used > 0) {
            err = 0;
        } else {
            err = fn_803F1478(hn, -3);
        }
        break;
    default:
        err = fn_803F1478(hn, 0xFF000F04);
        break;
    }
    fn_803EF370(hn, hn->x1FC8, used);
    hn->x9A8 += used;
    return err;
}

s32 fn_803F5F78(SfdMpvHn *hn, SfdChunk *ck, SfdSj *sj, s32 code, s32 *res) {
    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    SfdMpvPic *pic = &w->pic;
    s32 err;
    s32 seq;
    s32 (*fn)(void *obj, s32 w, s32 h);
    void *obj;
    s32 type;
    s32 last;
    void (*cb)(void *obj, u8 *data, s32 len);
    void *arg;
    u8 *p;
    s32 nw;
    SfdMpvWork *w2;
    s64 pts;
    s64 d;
    s64 e;
    s64 t;
    s32 id;
    SfdMpvPtsRec pk;
    s32 rt;
    s32 tref;
    s32 k;
    SfdMpvTc *tc;
    SfdMpvTc *mx;
    SfdMpvTcv v2;
    SfdMpvTcv v3;
    s32 b2;
    s32 a2;
    s32 b;
    s32 a;
    w->bufs.pair[0].len = 0;
    fn_803D9D04(mpv, w->bufs.pair[0].p, w->bufs.size);
    err = SfdMpvDecHdr(hn, mpv, sj, res);
    if (err != 0) {
        return err;
    }
    if (*res == -2) {
        return 0;
    }
    if ((*res = fn_803D7E48(mpv, pic)) != 0) {
        return fn_803F1478(hn, 0xFF000F05);
    }
    seq = code & 0x40;
    if (seq) {
        if (hn->seq.x00 > 0 && (hn->seq.x00 != pic->x00 || hn->seq.x04 != pic->x04)) {
            *res = -2;
            return 0;
        }
        fn = (s32 (*)(void *, s32, s32))fn_803FC0D8(hn, 0x5F);
        obj = (void *)fn_803FC0D8(hn, 0x5F);
        if (fn != NULL && fn(obj, pic->x00, pic->x04) != 0) {
            *res = -2;
            return 0;
        }
    }
    type = pic->x18;
    if (type == 1) {
        w->x174 = 0;
    } else if (hn->x038 == 3 && w->x164 != NULL) {
        last = w->x164->pic.x14;
        if (type == 2) {
            if (pic->x14 < last && last < 0x200) {
                w->x174 = 1;
            }
        } else if (type == 3) {
            if (pic->x14 >= last) {
                w->x174 = 1;
            }
        }
    }
    fn_803D9CE0(mpv, 0, &w->bufs.pair[0].len);
    if (w->x10C != pic->x30) {
        w->x10C = pic->x30;
        w->x110 = 1;
    } else {
        w->x110 = 0;
    }
    if (seq) {
        cb = (void (*)(void *, u8 *, s32))fn_803FC0D8(hn, 0x4D);
        arg = (void *)fn_803FC0D8(hn, 0x4E);
        if (cb != NULL && (p = fn_803D7038(ck->data, ck->len, 1)) != NULL) {
            cb(arg, ck->data, (p + 4) - ck->data);
        }
    }
    p = fn_803D7038(ck->data, ck->len, 4);
    nw = w->x110;
    w2 = hn->work;
    /* id: the SJ index read into a local before the p test, as retail loads it; t: the delta
     * computed apart from d and copied into it at the end (retail's copy of the result). */
    id = hn->x1FC8;
    d = -1;
    pts = -1;
    if (p != NULL) {
        fn_803FB4C0(hn, id, p, &pk);
        if (pk.t >= 0) {
            rt = lbl_80518908[pic->x10];
            tref = pic->x14;
            if (hn->tm.x150 < 0) {
                e = pk.t - (s64)tref * 90000000 / rt;
                hn->tm.x150 = (e > 0) ? e : 0;
            }
            t = pk.t - hn->tm.x150;
            t = (t > 0) ? t : 0;
            if (fn_803A8DA8(&w2->pts, &pk, 4) != 0) {
                w2->pts = pk;
                w2->x11C = 0;
                w2->x118 = tref;
                if (pic->x18 == 3) {
                    w2->x120 = 1;
                } else {
                    w2->x120 = 0;
                }
                pts = pk.t;
            } else {
                if (nw != 0) {
                    w2->x11C += w2->x120 + 1;
                    w2->x120 = 0;
                    w2->x118 = 0;
                }
                k = tref - w2->x118;
                w2->x120 = (w2->x120 > k) ? w2->x120 : k;
                t += (s64)(w2->x11C + k) * 90000000 / rt;
                t = (t > 0) ? t : 0;
            }
            d = t;
        }
    }
    w->x1098 = pts;
    if ((code & w->x078) == 0) {
        return 0;
    }
    fn_803F5AA8(hn, pic, w->x110);
    SfdMpvChkOn(hn, pic, d, w->x110);
    /* Not the original's code: tc and mx are reached through pointers walked once, the same
     * addresses; walked pointers are not folded into hn by add propagation, which keeps
     * retail's addi instructions and their registers. */
    { SfdMpvTc *p = &hn->tm.tc3c; tc = p++; }
    if (tc->valid == 0) {
        v2 = hn->tm.tcv;
        v2.tref = 0;
        fn_803FCE40(&v2, &a2, &b2);
        tc->v = v2;
        tc->x24 = a2;
        tc->x28 = b2;
        tc->valid = 1;
    }
    {
        SfdMpvTc *p;
        SfdMpvTc *q;
        q = &hn->tm.tc68;
        p = &hn->tm.tcC0;
        mx = q++;
        tc = p++;
    }
    v3 = hn->tm.tcv;
    fn_803FCE40(&v3, &a, &b);
    tc->v = v3;
    tc->x24 = a - hn->tm.tc3c.x24;
    tc->x28 = b;
    tc->valid = 1;
    if (mx->x24 <= tc->x24) {
        *mx = *tc;
    }
    return SfdMpvSetHdr(hn, ck, pic, mpv);
}

void fn_803F5AA8(SfdMpvHn *hn, SfdMpvPic *pic, s32 reset) {
    s32 b;
    s32 a;
    SfdMpvFrm *fr;
    SfdMpvTcRef *e;
    s32 v;
    s32 j;
    s32 k;
    s32 t;
    s32 i;
    SfdMpvWork *w = hn->work;
    SfdMpvTcRef *tbl = hn->tm.tbl;
    hn->tm.tcv.rate = pic->x10;
    hn->tm.tcv.drop = pic->x1C;
    hn->tm.tcv.h = pic->x20;
    hn->tm.tcv.m = pic->x24;
    hn->tm.tcv.s = pic->x28;
    hn->tm.tcv.f = pic->x2C;
    hn->tm.tcv.tref = pic->x14;
    hn->tm.tcv.x1c = (s8)pic->b[0];
    hn->tm.tcv.x1e = 0;
    if (reset != 0) {
        for (i = 0; i < 64; i++) {
            tbl[i].a = -1;
        }
        tbl[0].b = -1;
    } else if (pic->x18 == 1 || pic->x18 == 2) {
        t = pic->x14;
        if (t < w->x164->pic.x14) {
            t += 0x400;
        }
        for (i = w->x164->pic.x14 + 1; i < t; i++) {
            tbl[i % 64].a = -1;
        }
    }
    k = pic->x14 % 64;
    tbl[k].a = hn->tm.tcv.x1c;
    if (reset != 0) {
        tbl[k].b = 0;
    } else if (pic->x14 == 0 && tbl[0].b == -1) {
        tbl[0].b = 0;
    } else {
        for (i = 0; i < 64; i++) {
            j = (k - i + 63) % 64;
            if (tbl[j].a != -1) {
                tbl[k].b = tbl[j].a + tbl[j].b;
                break;
            }
        }
    }
    hn->tm.tcv.x1e = tbl[k].b;
    if (pic->x18 == 3 && tbl[k].a != 0) {
        v = tbl[k].a + tbl[k].b;
        (e = &tbl[w->x164->pic.x14 % 64])->b = v;
        w->x164->tc.v.x1e = e->b;
        fr = w->x164;
        fn_803FCE40(&fr->tc.v, &a, &b);
        fr->tc.x24 = a - hn->tm.tc3c.x24;
        fr->tc.x28 = b;
        fr->tc.valid = 1;
        if (hn->tm.tc68.x24 <= fr->tc.x24) {
            hn->tm.tc68 = fr->tc;
        }
        SfdMpvFrmTime(hn, w->x164);
    }
}

/* opt_lifetimes off (wave 59): one web per variable, so SfdMpvTcNext's n (tref + 1, the frame
 * sum, then the frame number left by n %= fps) is a single node numbered at its declaration,
 * coloured right after odd as in retail; with lifetimes split, its later webs were numbered
 * below the inline's locals (27 rows). */
#pragma opt_lifetimes off
void fn_803F5858(SfdMpvHn *hn, SfdMpvPic *pic, s64 t, s32 on) {
    SfdMpvTm *tm = &hn->tm;
    s32 rate = pic->x10;
    s32 drop = pic->x1C;
    s32 tref = pic->x14;
    s32 fps;
    s32 n;
    s32 sec;
    s32 h;
    s32 m;
    s32 s;
    s32 f;
    s32 fld;
    if (on != 0 && t >= 0) {
        fn_803F567C(t, rate, drop, tref, &tm->tcv);
        return;
    }
    if (tm->tc68.valid == 0) {
        if (hn->frm == NULL) {
            tm->tcv.rate = rate;
            tm->tcv.drop = 0;
            tm->tcv.h = 0;
            tm->tcv.m = 0;
            tm->tcv.s = 0;
            tm->tcv.f = 0;
            return;
        }
        return;
    }
    if (on != 0) {
        SfdMpvTcNext(&tm->tc68, &tm->tcv);
        tm->tbl[0].b = tm->tcv.x1e;
        tm->tbl[tref].b = tm->tcv.x1e;
    } else {
        tm->tcv.rate = tm->tc68.v.rate;
        tm->tcv.drop = tm->tc68.v.drop;
        tm->tcv.h = tm->tc68.v.h;
        tm->tcv.m = tm->tc68.v.m;
        tm->tcv.s = tm->tc68.v.s;
        tm->tcv.f = tm->tc68.v.f;
    }
}

#pragma opt_lifetimes reset
void fn_803F567C(s64 t, s32 rate, s32 drop, s32 bias, SfdMpvTcv *tc) {
    s32 n;
    s32 s;
    s32 h;
    s32 r;
    const SfdMpvDf *df;
    s32 m;
    s32 f;
    s32 m10;
    s32 fps = lbl_80518708[rate];
    s32 rt = lbl_80518908[rate];
    n = fn_804023A0(t, rt * 2, 90000000);
    tc->x1e = n & 1;
    n >>= 1;
    n -= bias;
    n = (n > 0) ? n : 0;
    tc->rate = rate;
    tc->drop = drop;
    if (drop != 0 && (rt == 29970 || rt == 59940)) {
        df = (rt == 29970) ? &lbl_8051872C : &lbl_8051874C;
        h = n / df->hour;
        r = n % df->hour;
        m10 = r / df->tenmin;
        r = r % df->tenmin;
        if (r < df->min0) {
            m = 0;
            s = r / df->sec;
            f = r % df->sec;
        } else {
            r -= df->min0;
            m = r / df->min + 1;
            r = r % df->min;
            if (r < df->sec0) {
                s = 0;
                f = r + df->skip;
            } else {
                r -= df->sec0;
                s = r / df->sec + 1;
                f = r % df->sec;
            }
        }
        m += df->ten * m10;
    } else {
        s = n / fps;
        f = n % fps;
        m = s / 60;
        s = s % 60;
        h = m / 60;
        m = m % 60;
    }
    tc->h = h;
    tc->m = m;
    tc->s = s;
    tc->f = f;
}

static inline void SfdMpvInitFrmsN(SfdMpvFrm *fr, u8 **buf, s32 n) {
    s32 i;
    for (i = 0; i < n; i++, fr++) {
        SfdMpvFrmInit(fr, &buf[i]);
    }
}

s32 fn_803F5134(SfdMpvHn *hn, SfdMpvSeq *pic) {
    SfdMpvWork *w = hn->work;
    SfdMpvFrm *fr;
    s32 ph;
    u8 *base;
    s32 fsize;
    s32 ypitch;
    s32 cpitch;
    s32 ysize;
    s32 csize;
    s32 nbuf;
    s32 i;
    s32 n;
    s32 psize;
    s32 total;
    s32 off;
    s32 m;
    s32 mbw;
    s32 mbh;
    s32 pw;
    nbuf = w->prm.nbuf;
    fr = w->frm;
    mbw = (pic->x00 + 15) / 16 * 16;
    mbh = (pic->x04 + 15) / 16 * 16;
    ypitch = (mbw + 31) / 32 * 32;
    ysize = mbh * ypitch;
    /* cpitch is assigned inside the csize product: retail divides mbh / 2
       before mbw / 2 (the srawi/addze carry chain keeps source order). */
    csize = mbh / 2 * (cpitch = (mbw / 2 + 31) / 32 * 32);
    pw = (w->prm.x08 + 15) / 16 * 16;
    ph = (w->prm.x0c + 15) / 16 * 16;
    psize = ph * ((pw + 31) / 32 * 32) + ph / 2 * ((pw / 2 + 31) / 32 * 32) * 2 + 0x20;
    fsize = ysize + csize * 2 + 0x20;
    if (fsize * 2 > psize * 2) {
        return fn_803F1478(hn, 0xFF000F17);
    }
    base = w->prm.x20;
    if (base == NULL) {
        n = nbuf;
    } else {
        total = nbuf * psize;
        off = fsize;
        for (n = 1; n <= 16; n++) {
            if (off > total) {
                n--;
                break;
            }
            off += fsize;
        }
        if (n < nbuf) {
            return fn_803F1478(hn, 0xFF000F17);
        }
        w->wk[1] = (w->wk[0] = w->prm.x10) + fsize;
        for (i = 0; i < n; i++) {
            w->buf[i] = base + i * fsize;
        }
    }
    w->rec[0].x0e = ypitch;
    w->rec[0].x0c = cpitch;
    w->rec[0].x08 = w->wk[0];
    w->rec[0].x00 = w->rec[0].x08 + ysize;
    w->rec[0].x04 = w->rec[0].x00 + csize;
    w->rec[1].x0e = ypitch;
    w->rec[1].x0c = cpitch;
    w->rec[1].x08 = w->wk[1];
    w->rec[1].x00 = w->rec[1].x08 + ysize;
    w->rec[1].x04 = w->rec[1].x00 + csize;
    if (hn->x038 == 3) {
        m = (n < 14) ? n : 14;
        w->x178 = m + 2;
        SfdMpvInitFrmsN(fr, w->wk, 2);
        SfdMpvInitFrmsN(&fr[2], w->buf, m);
        w->x160 = fn_803F8E1C(hn);
        w->x164 = fn_803F8E1C(hn);
    } else {
        m = (n < 16) ? n : 16;
        w->x178 = m;
        SfdMpvInitFrmsN(fr, w->buf, m);
    }
    return 0;
}

static inline s32 SfdMpvSkipTime(SfdMpvHn *hn) {
    SfdMpvTc *tc;
    SfdMpvTc *t2;
    SfdMpvTc *b = &hn->tm.tcC0;
    SfdMpvTc *c = &hn->tm.tc118;
    tc = b++;
    t2 = c++;
    if (hn->x3558 < 0) {
        return 0;
    }
    if (t2->valid != 0) {
        return 0;
    }
    if (fn_804021BC(hn->x3558, hn->x355C, tc->x24, tc->x28) != 0) {
        return 0;
    }
    return 1;
}

static inline s32 SfdMpvSkipType(SfdMpvHn *hn, s32 type) {
    s32 on;
    switch (type) {
    case 1:
        on = hn->xA14;
        break;
    case 2:
        on = hn->xA18;
        break;
    case 3:
        on = hn->xA1C;
        break;
    default:
        return 1;
    }
    if (on == 0) {
        return 1;
    }
    return 0;
}

static inline s32 SfdMpvSkipPic(SfdMpvHn *hn, s32 type, SfdChunk *ck) {
    s32 r;
    if (fn_803FC0D8(hn, 7) != 0) {
        return 0;
    }
    if (type == 3) {
        r = fn_803D7654(ck->data, ck->len, hn->seq.x08 * hn->seq.x0c);
        if (r != 0) {
            hn->x960++;
        }
    } else if (type == 2) {
        r = fn_803D72D4(ck->data, ck->len, hn->seq.x08 * hn->seq.x0c);
        if (r != 0) {
            hn->x964++;
        }
    } else {
        r = 0;
    }
    return r;
}

static inline s32 SfdMpvSkipState(SfdMpvHn *hn, s32 type) {
    SfdMpvWork *w = hn->work;
    s32 st = w->x074;
    s32 r = 0;
    switch (st) {
    case 2:
        if (type == 2 || type == 3) {
            r = 1;
        }
        break;
    case 3:
        if (type == 3) {
            r = 1;
        }
        break;
    case 4:
        r = 0;
        break;
    case 5:
    default:
        break;
    }
    return r;
}

static inline s32 SfdMpvSkipLate(SfdMpvHn *hn, s32 type) {
    SfdMpvWork *w = hn->work;
    s32 t;
    s32 arg;
    s32 a;
    s32 b;
    SfdMpvTm *tm = &hn->tm;
    if (tm->tc118.valid == 0) {
        t = 0;
    } else {
        t = tm->x164 + (tm->tcC0.x24 - tm->tc118.x24);
    }
    arg = tm->tcC0.x28;
    if (tm->fn != NULL) {
        return tm->fn(hn, type, t, arg);
    }
    if (type == 1) {
        fn_803FD868(tm, t);
    }
    if (type == 1 || type == 2) {
        t = fn_803FD830(tm, t);
    }
    if (fn_803FC458(hn) <= 1000 && w->x084 >= hn->xAA4) {
        return 0;
    }
    fn_803FD398(hn, &a, &b);
    if (a < 0) {
        return 0;
    }
    t -= arg * hn->xAB4 / hn->xAB8;
    if (fn_804021BC(a, b, t, arg) != 0) {
        return 0;
    }
    w->x084++;
    return 1;
}

static inline void SfdMpvSetState(SfdMpvHn *hn, SfdMpvWork *w, s32 skip) {
    SfdMpvWork *w2 = hn->work;
    void *mpv = w2->mpv;
    s32 st = w2->x074;
    s32 a;
    s32 b;
    if (w2->x110 != 0) {
        fn_803D7CAC(mpv, &a, &b);
        if (a == 1) {
            st = 5;
        } else {
            if (hn->tm.tc118.valid == 0 && fn_803FC0D8(hn, 0x49) == 1) {
                b = 1;
            }
            if (b == 1) {
                st = 2;
            }
        }
    }
    if (skip == 1) {
        if (w->pic.x18 == 1 || w->pic.x18 == 2) {
            st = 2;
        }
    } else if (st == 2) {
        st = 3;
    } else if (st == 3) {
        st = 5;
    }
    w2->x074 = st;
}

#pragma opt_propagation off
s32 fn_803F4D04(SfdMpvHn *hn, SfdChunk *ck) {
    SfdMpvWork *w = hn->work;
    s32 type;
    s32 skip;
    if (fn_803FC0D8(hn, 0x2F) == 1) {
        return 1;
    }
    if (fn_803FC0D8(hn, 0x27) == 1) {
        return 0;
    }
    if ((s8)w->pic.b[4] != 0) {
        return w->x16C;
    }
    type = w->pic.x18;
    if (SfdMpvSkipTime(hn) != 0) {
        skip = 1;
    } else if (SfdMpvSkipType(hn, type) != 0) {
        skip = 1;
    } else if (SfdMpvSkipPic(hn, type, ck) != 0) {
        skip = 1;
    } else if (SfdMpvSkipState(hn, type) != 0) {
        skip = 1;
    } else if (SfdMpvSkipLate(hn, type) != 0) {
        skip = 1;
    } else {
        skip = 0;
    }
    SfdMpvSetState(hn, w, skip);
    return skip;
}

#pragma opt_propagation reset
static inline void SfdMpvFrmSet(SfdMpvHn *hn, SfdMpvFrm *fr) {
    fr->tc = hn->tm.tcC0;
    SfdMpvFrmTime(hn, fr);
}

#pragma opt_dead_assignments off
#pragma opt_propagation off
s32 fn_803F47F4(SfdMpvHn *hn, void *sj) {
    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    SfdMpvPic *pic = &w->pic;
    SfdMpvPlanes pl;
    SfdMpvFrm *fr;
    s32 a;
    s32 b;
    SfdMpvPair *pair;
    SfdMpvTc *ti;
    SfdMpvTc *t3;
    SfdMpvTc *tc0;
    SfdMpvTcv tc;
    s32 tb;
    s32 ta;
    s64 t0;
    s32 used;
    s32 res;
    s32 err;
    if (fn_803F4584(hn, pic, &pl, &fr) != 0) {
        return 0;
    }
    if (hn->x038 == 3) {
        switch (w->pic.x18) {
        case 1:
        default:
            a = 0;
            b = 0;
            break;
        case 2:
            a = w->x160->x040;
            b = w->x160->x044;
            break;
        case 3:
            a = w->x160->x040 + w->x164->x040;
            b = w->x160->x044 + w->x164->x044;
            break;
        }
    } else {
        a = 0;
        b = 0;
    }
    pair = fr->pair;
    memcpy(pair->p, (void *)w->bufs.pair[0].p, w->bufs.pair[0].len);
    pair->len = w->bufs.pair[0].len;
    {
        SfdMpvTc *p1 = &hn->tm.tc3c;
        SfdMpvTc *p0 = &hn->tm.tc118;
        SfdMpvTc *p2 = &hn->tm.tcC0;
        t3 = p1++;
        ti = p0++;
        tc0 = p2++;
    }
    if (ti->valid == 0) {
        s32 f = 0;
        tc = tc0->v;
        switch (hn->work->x074) {
        case 2:
            f = 1;
            break;
        case 3:
            f = 1;
            break;
        case 4:
            used = 0;
            break;
        case 5:
        default:
            break;
        }
        if (f == 0 && hn->xA1C != 0) {
            tc.tref = 0;
        }
        fn_803FCE40(&tc, &ta, &tb);
        ti->v = tc;
        ti->x24 = ta - t3->x24;
        ti->x28 = tb;
        ti->valid = 1;
    }
    t0 = fn_803FEA5C();
    used = fn_803C9A7C(sj, 0, 1);
    res = fn_803D7B38(mpv, sj, &pl);
    used = fn_803C9A7C(sj, 0, 1) - used;
    fn_803FE8A8(&hn->time[pic->x18], fn_803FEA5C() - t0);
    hn->xA04 += pl.x28;
    hn->xA08 += pl.x2c;
    switch (res) {
    case 0:
        err = 0;
        break;
    case -2:
        if (used > 0) {
            err = 0;
        } else {
            err = fn_803F1478(hn, -2);
        }
        break;
    case -3:
        if (used > 0) {
            err = 0;
        } else {
            err = fn_803F1478(hn, -3);
        }
        break;
    default:
        err = fn_803F1478(hn, 0xFF000F06);
        break;
    }
    fn_803EF370(hn, hn->x1FC8, used);
    hn->x9A8 += used;
    if (err != 0) {
        fn_803F8E08(fr);
        return err;
    }
    if (used > 0) {
        fn_803F8F4C(hn, 0);
        SfdMpvFrmSet(hn, fr);
        fr->x048 = w->x088;
        fr->x040 = pl.x28 + a + w->x174;
        fr->x044 = pl.x2c + b;
        if (pic->x38 != 3 && w->x168 == NULL) {
            w->x168 = fr;
        } else {
            w->x168 = NULL;
        }
        w->x16C = 0;
        w->x170 = 0;
        if (w->x168 == NULL) {
            if (hn->x038 == 3 && (pic->x18 == 1 || pic->x18 == 2)) {
                fn_803F8DE0(fr);
            } else {
                fn_803F8DF4(fr);
            }
            fn_803DA090(mpv, &hn->x958, &hn->x95C);
            w->x084 = 0;
        }
        fn_803F9F50(hn, 1, pic->x18);
    } else if (w->x168 == NULL) {
        fn_803F8E08(fr);
    }
    return 0;
}

#pragma opt_dead_assignments reset
#pragma opt_propagation reset
#pragma opt_propagation off
s32 fn_803F4584(SfdMpvHn *hn, SfdMpvPic *pic, SfdMpvPlanes *pl, SfdMpvFrm **out) {
    s32 ypitch;
    s32 cpitch;
    s32 mbw;
    s32 ysize;
    s32 csize;
    s32 mbh;
    s32 h;
    SfdMpvWork *w = hn->work;
    if (w->x168 != NULL) {
        *out = w->x168;
    } else {
        *out = fn_803F8E1C(hn);
        if (*out == NULL) {
            hn->x97C = 1;
            return -1;
        }
    }
    (*out)->pic = *pic;
    (*out)->xE0 = w->x1098;
    if (hn->x038 == 3) {
        if ((pic->x18 == 1 || pic->x18 == 2) && w->x168 == NULL) {
            fn_803F8D80(w->x160);
            w->x160 = w->x164;
            w->x164 = *out;
        }
        h = pic->x04;
        mbw = (pic->x00 + 15) / 16 * 16;
        ypitch = (mbw + 31) / 32 * 32;
        cpitch = (mbw / 2 + 31) / 32 * 32;
        mbh = (h + 15) / 16 * 16;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        ysize = mbh * ypitch;
        pl->p[0].x08 = w->x160->buf;
        pl->p[0].x00 = pl->p[0].x08 + ysize;
        csize = mbh / 2 * cpitch;
        pl->p[0].x04 = pl->p[0].x00 + csize;
        pl->p[1].x0e = ypitch;
        pl->p[1].x0c = cpitch;
        pl->p[1].x08 = w->x164->buf;
        pl->p[1].x00 = pl->p[1].x08 + ysize;
        pl->p[1].x04 = pl->p[1].x00 + csize;
    } else {
        if (pic->x18 == 1 || pic->x18 == 2) {
            w->x138 ^= 1;
            w->x13C ^= 1;
            w->x164 = *out;
        }
        {
            SfdMpvPlane *r = w->rec;
            pl->p[0] = r[w->x138];
            pl->p[1] = r[w->x13C];
        }
    }
    pl->buf = (*out)->buf;
    pl->pic = &(*out)->pic;
    pl->x28 = 0;
    pl->x2c = 0;
    hn->x97C = 0;
    return 0;
}

#pragma opt_propagation reset
static inline u8 *SfdMpvAt(SfdSjInfo *si, s32 i, u8 *p) {
    if (i < si->c1.len) {
        return p;
    }
    return si->c2.data + (i - si->c1.len);
}

/* n1 first holds c1.len, so the split's if/else n1 is a later web of it: its load coalesces
 * into it and it is numbered below n2 (retail's r29/r31). The max goes through n1 and a copy
 * into skip, which opt_dead_assignments off keeps (retail's and r0 + mr r31,r0). */
#pragma opt_dead_assignments off
s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {
    u32 t;
    s32 nz;
    s32 skip;
    s32 i;
    s32 k;
    u8 *p;
    s32 lim;
    s32 n2;
    s32 n1;
    u8 *pos;
    u8 tmp[8];
    SfdSjInfo si;
    if (fn_803EF8B8(hn, hn->x1FC8, &si) != 0) {
        return 0;
    }
    n1 = si.c1.len;
    if (n1 == 0) {
        return 0;
    }
    pos = fn_803D7038(si.c1.data, n1, mask);
    if (pos != NULL) {
        fn_803D7224(pos);
    } else if (si.c2.len == 0) {
        pos = NULL;
    } else {
        if (si.c1.len < 3) {
            n1 = si.c1.len;
        } else {
            n1 = 3;
        }
        n2 = (si.c2.len < 3) ? si.c2.len : 3;
        memcpy(tmp, si.c1.data + si.c1.len - n1, n1);
        memcpy(tmp + n1, si.c2.data, n2);
        lim = n1 + n2 - 3;
        p = tmp;
        for (i = 0; i < lim; p++, i++) {
            t = fn_803D7224(p);
            if (t & mask) {
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found;
            }
        }
        pos = fn_803D7038(si.c2.data, si.c2.len, mask);
        if (pos != NULL) {
            fn_803D7224(pos);
        } else {
            pos = NULL;
        }
    }
found:
    if (pos == NULL) {
        n1 = si.c1.len + si.c2.len;
        n1 = n1 - 3;
        n1 = (n1 > 0) ? n1 : 0;
        skip = n1;
    } else if (si.c1.data <= pos && pos < si.c1.data + si.c1.len) {
        skip = pos - si.c1.data;
    } else if (si.c2.data <= pos && pos < si.c2.data + si.c2.len) {
        skip = si.c1.len + (pos - si.c2.data);
    } else {
        skip = 0;
    }
    fn_803EF558(hn, hn->x1FC8, skip);
    nz = 0;
    for (k = 0; k < ((skip < 3) ? skip : 3); k++) {
        if (*(s8 *)SfdMpvAt(&si, k, si.c1.data + k) != 0) {
            nz = 1;
            break;
        }
    }
    if (nz != 0) {
        hn->x9B0 += skip;
    }
    hn->x9A8 += skip;
    return skip;
}
#pragma opt_dead_assignments reset

s32 fn_803F4084(SfdMpvHn *hn) {
    SfdMpvWork *w;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {
        return 0;
    }
    hn->work = &hn->mpvwork;
    w = &hn->mpvwork;
    if ((err = fn_803F3CF4(hn, w)) != 0) {
        return err;
    }
    mpv = fn_803DA2D8();
    if (mpv == NULL) {
        return fn_803F1478(NULL, 0xFF000F0A);
    }
    if (fn_803D79C8(mpv, fn_803F3CB0, hn) != 0) {
        fn_803D9FD8(mpv);
        return fn_803F1478(NULL, 0xFF000F0B);
    }
    fn_803D9EF0(mpv, 1, fn_803FC0D8(hn, 0));
    fn_803D9EF0(mpv, 2, fn_803FC0D8(hn, 1));
    fn_803D9EF0(mpv, 6, hn->x038);
    w->mpv = mpv;
    if (fn_803F9BE0() != 0) {
        SfdMpvSetLibBuf(hn);
    }
    return 0;
}

static inline s32 SfdMpvChkPrm(SfdMpvPrm *prm) {
    s32 i;
    if (prm->nbuf <= 0 || prm->nbuf > 16) {
        return -1;
    }
    if (prm->x10 == NULL || prm->x20 == NULL) {
        /* A loop (unrolled by the compiler): its pointer keeps &lbl_805CB638 in a register for
         * both loads, where two plain tests fold the first load into the pooled base. */
        for (i = 0; i < 2; i++) {
            if (lbl_805CB638[i] == NULL) {
                return -1;
            }
        }
        for (i = 0; i < prm->nbuf; i++) {
            if (lbl_805CB5F8[i] == NULL) {
                return -1;
            }
        }
    }
    return 0;
}

static inline void SfdMpvInitFrms(SfdMpvFrm *fr, u8 **buf) {
    s32 i;
    for (i = 0; i < 16; i++, fr++) {
        SfdMpvFrmInit(fr, &buf[i]);
    }
}

s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {
    int i;
    if (SfdMpvChkPrm(&lbl_805CB640) != 0) {
        return fn_803F1478(NULL, 0xFF000F15);
    }
    w->prm = lbl_805CB640;
    memcpy(w->wk, lbl_805CB638, sizeof(w->wk));
    memcpy(w->buf, lbl_805CB5F8, sizeof(w->buf));
    w->mpv = NULL;
    w->x070 = 0;
    w->x074 = 5;
    w->x078 = 0xC0;
    w->x138 = 0;
    w->x13C = 1;
    w->x07C = 0;
    w->x080 = 0;
    w->x160 = NULL;
    w->x164 = NULL;
    w->x168 = NULL;
    w->x16C = 0;
    w->x170 = 0;
    w->x174 = 0;
    SfdMpvInitFrms(w->frm, w->buf);
    w->x084 = 0;
    w->x088 = 0;
    fn_804022CC(&w->pic, -1, 0x20);
    w->x10C = -1;
    w->x110 = 0;
    w->x114 = 0x7FFFFFFF;
    w->x118 = 0;
    w->x11C = 0;
    w->x120 = 0;
    w->pts.t = -1;
    w->pts.pos = 0;
    w->pts.len = -1;
    SfdMpvClrBuf(&w->bufs);
    /* Fully unrolled by GC/2.7 into eight address registers, each used twice: retail's tail, which
     * needs no callee-saved register for it. The counter is an int: with s32 (long) the unrolled
     * loop keeps its entry test, because GC/2.7 does not fold a comparison of long values. */
    for (i = 0; i < 16; i++) {
        w->frm[i].pair = w->bufs.pair + i + 1;
    }
    return 0;
}

void fn_803F3CB0(void *obj, s32 code) {
    switch (code) {
    case 0:
    case -2:
    case -3:
        break;
    default:
        fn_803F1478(obj, code);
        break;
    }
}

s32 fn_803F3BA0(SfdMpvHn *hn) {
    SfdMpvWork *w = hn->work;
    void *mpv;
    mpv = w->mpv;
    if (mpv == NULL) {
        return 0;
    }
    lbl_805CB640 = w->prm;
    memcpy(lbl_805CB638, w->wk, sizeof(lbl_805CB638));
    memcpy(lbl_805CB5F8, w->buf, sizeof(lbl_805CB5F8));
    lbl_805CB5F4 = w->bufs.buf;
    lbl_805CB5F0 = w->bufs.count;
    lbl_805CB5EC = w->bufs.size;
    if (SfdMpvResult(fn_803D9FD8(mpv)) != 0) {
        return fn_803F1478(hn, 0xFF000F0C);
    }
    w->mpv = NULL;
    return 0;
}

s32 fn_803F3B98(void) {
    return 0;
}

s32 fn_803F3B90(void) {
    return 0;
}

/* Retail reads the work pointer and compares it with NULL, then returns 0 whatever it holds: the
 * branch's body left nothing after allocation, so only the compare stays (no other function in
 * the game has a compare before its blr). Written with a flag that nothing reads at
 * optimization level 1 (wave 57): level 2 and up propagate r's zero into the return block, after
 * the compare. At level 1 the flag's dead zero takes the issue slot next to the parameter copy in
 * the first scheduling pass, so r's li follows the load, shares r3 with hn and is scheduled
 * between the load and the compare; the allocator deletes both dead flag stores, which empties
 * the branch's block, and the branch to the next block is dropped. */
#pragma optimization_level 1
s32 fn_803F3B80(SfdMpvHn *hn) {
    s32 missing = 0;
    SfdMpvWork *w = hn->work;
    s32 r = 0;
    if (w == NULL) {
        missing = 1;
    }
    return r;
}
#pragma optimization_level reset

s32 fn_803F3B78(void) {
    return 0;
}

s32 fn_803F3B50(SfdMpvHn *hn) {
    return fn_803F1478(hn, 0xFF000F0D);
}

s32 fn_803F3B28(SfdMpvHn *hn) {
    return fn_803F1478(hn, 0xFF000F0D);
}

s32 fn_803F3A58(SfdMpvHn *hn, SfdMpvOut **out, s32 *id) {
    SfdMpvFrm *fr = fn_803F8C30(hn);
    s32 n;
    if (fr == NULL) {
        *out = NULL;
        return 0;
    }
    fn_803F37F4(hn, fr, out);
    hn->tm.x27C = (*out)->x14;
    hn->tm.x280 = (*out)->x18;
    if (fn_803FC728(hn, *out) == 0) {
        *out = NULL;
        return 0;
    }
    if (hn->x058 == 2) {
        n = fn_803F894C(hn);
        fr->x058 = n;
        *id = n;
    }
    return 0;
}

void fn_803F37F4(SfdMpvHn *hn, SfdMpvFrm *fr, SfdMpvOut **out) {
    SfdMpvWork *w = hn->work;
    s32 *ref = fn_803F8F74(hn, fr);
    *out = (SfdMpvOut *)(ref + 2);
    *ref = 1;
    w->x070 = (s32)fr;
    (*out)->x00 = fr->pic.x00;
    (*out)->x04 = fr->pic.x04;
    (*out)->x08 = fr->pic.x08;
    (*out)->x0c = fr->pic.x0C;
    (*out)->x10 = fr->pic.x18;
    (*out)->x14 = fr->x038;
    (*out)->x18 = fr->x03C;
    (*out)->x1c = hn->x038;
    (*out)->x20 = fr->buf;
    (*out)->x24 = fr->x040;
    (*out)->x28 = fr->x044;
    (*out)->x2c = fr->x048;
    (*out)->x30 = fr->x04C;
    (*out)->x34 = fr->x050;
    (*out)->x38 = fr->pair;
    (*out)->x3c = fr->pic.x40;
    (*out)->x40 = fr->pic.x44;
    if (fr->pic.x40 == 0) {
        (*out)->x48 = 2;
    } else {
        (*out)->x48 = 1;
    }
    (*out)->x50 = fr->xE0;
    (*out)->x58 = fr->pic.x38;
    (*out)->x5c = fr->pic.x3C;
    (*out)->x60 = fr->pic.x48;
    (*out)->x64 = fr->pic.x4C;
    (*out)->x68 = fr->pic.x50;
    (*out)->x6a = fr->pic.x52;
    (*out)->b[0] = fr->pic.b[1];
    (*out)->b[1] = fr->pic.b[2];
    (*out)->b[2] = fr->pic.b[3];
    (*out)->b[3] = fr->pic.b[5];
    (*out)->b[4] = fr->pic.b[6];
    (*out)->b[5] = fr->pic.b[7];
    (*out)->b[6] = fr->pic.b[8];
    (*out)->b[7] = fr->pic.b[9];
    (*out)->b[8] = fr->pic.b[10];
    (*out)->b[9] = fr->pic.b[11];
    (*out)->b[10] = fr->pic.b[12];
    (*out)->b[11] = fr->pic.b[13];
    (*out)->b[12] = fr->pic.b[14];
    (*out)->b[13] = fr->pic.b[15];
    (*out)->b[14] = fr->pic.b[16];
}

s32 fn_803F36D8(SfdMpvHn *hn, u8 *pic, s32 id) {
    s32 err;
    s32 lock[2];
    SfdMpvWork *w;
    SfdMpvFrm *fr;
    s32 *ref;
    fn_803F1358(lock);
    w = hn->work;
    if (hn->x058 == 2) {
        fr = fn_803F8FC0(hn, id);
        if (fr == NULL) {
            err = fn_803F1478(hn, 0xFF000F1F);
            goto end;
        }
        ref = fn_803F8F74(hn, fr);
    } else {
        ref = (s32 *)(pic - 8);
        if (((s32 *)pic)[-2] != 1) {
            err = fn_803F1478(hn, 0xFF000F0E);
            goto end;
        }
        fr = fn_803F9064(hn, pic);
        if ((SfdMpvFrm *)w->x070 != fr) {
            err = fn_803F1478(hn, 0xFF000F0F);
            goto end;
        }
    }
    *ref = 0;
    fn_803F8DAC(fr);
    err = 0;
end:
    fn_803F1338(lock);
    return err;
}

/* The frame's time code and data record. p must be an inline local read before the copy: the
 * address is then numbered above the caller's info and computed ahead of the copy (wave 53). */
static inline void SfdMpvTakeFrm(SfdMpvHn *hn, SfdMpvFrmInfo *info, SfdMpvRec *rec) {
    u8 *p = info->x38.data;
    hn->tm.tc3c = info->tc;
    rec->data = p;
    rec->len = info->x38.len;
}

#pragma opt_propagation off
s32 fn_803F3564(SfdMpvHn *hn) {
    SfdMpvWork *w = hn->work;
    s32 ok = 0;
    SfdMpvFrmInfo *info;
    SfdMpvRec rec;
    s32 out;
    s32 err;
    void *mpv;
    if (hn->frm == NULL) {
        info = NULL;
    } else if (w->x088 > 0) {
        info = NULL;
    } else {
        info = &hn->frm->info;
    }
    if (info == NULL) {
        err = 0;
    } else if (info->valid == 0) {
        err = 0;
    } else {
        mpv = w->mpv;
        SfdMpvTakeFrm(hn, info, &rec);
        if (fn_803D94D0(mpv, &rec, &out) != 0) {
            err = fn_803F1478(hn, 0xFF000F1B);
        } else {
            ok = 1;
            err = 0;
        }
    }
    if (err != 0) {
        return err;
    }
    w->x074 = 2;
    if (ok == 0 || fn_803FC0D8(hn, 0x30) == 0) {
        w->x078 = 0xC0;
    } else {
        w->x078 = 0xC8;
    }
    return 0;
}

#pragma opt_propagation reset

const SfdTrnIf lbl_805186D0 = {
    {
        fn_803F8348, fn_803F82B0, fn_803F8290, fn_803F4084, fn_803F3BA0, fn_803F3B98, fn_803F3B90,
        fn_803F3B80, fn_803F3B78, fn_803F3B50, fn_803F3B28, fn_803F3A58, fn_803F36D8, fn_803F3564,
    },
};
