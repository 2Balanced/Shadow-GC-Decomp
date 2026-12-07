/* Dolphin SDK AXFX: the standard reverb.
 *
 * Three buses (left, right, surround), each with two comb lines feeding two all-pass lines, a
 * one-pole low-pass for damping and an optional pre-delay line. The per-frame filter is
 * hand-written assembly in the original; everything after it in the file is compiled with the
 * peephole pass off, which the compiler does by itself after an asm function.
 *
 * Linked in wave 53 (last paragraph). Before that, ReverbSTDCreate (0x80387898) differs in register choice only. Retail keeps the work
 * area pointer in r31 and everything else one register lower; this source gets the pointer in
 * the lowest saved register instead. Every other function and all data match. Measured without
 * effect (wave 40): nine spellings of DLcreate's size (no local, dl->length, separate
 * statement, a max_length copy, size and length as two parameters), result variables for the
 * DLcreate calls, a copy of rv for part of the function, and short-lived extra values. Two extra
 * values that live across the calls do move rv to r31, and a void * parameter cast at each use
 * does too (46 rows left, the addressing changes), so retail's graph has more call-crossing
 * values than this source's.
 *
 * Wave 41: copy propagation off for ReverbSTDCreate gives more rows, not fewer. (The filter is
 * hand-written assembly in the original and stays an asm function, as the Dolphin SDK's are kept.)
 *
 * Wave 42 (probes/dolphin_axfx_reverb_std_W42*.py, about 45 shapes): every compiler from GC/1.0 to
 * 2.7 gives the same 108 rows, so no compiler choice explains it. Retail's order is the work
 * pointer first, then the hoisted constants, the counters and the pointers, and DLcreate's length
 * above its size: the parameters ahead of the locals, where GC/2.7 puts them last. The work
 * pointer does take r31 when its uses are written through a no-op cast, ((AXFX_REVSTD_WORK *)rv)
 * (a void * parameter as well); the low-pass reset and the pre-delay block need it, the comb and
 * all-pass loops and the damping do not, and it costs an extra copy of the pointer that its
 * strength-reduced pointers start from and one more saved register (42 rows). A typed local made
 * from a void * parameter, the parameter declared register, DLcreate as a static (auto-inlined)
 * function or with a copy of its length, and the pre-delay block in an inline or static helper
 * change nothing.
 *
 * Wave 43 (probes/dolphin_axfx_reverb_std_W43.py): the all-pass loop counted by a counter of its
 * own (j) gives the comb counter retail's register (k r24 above i r23) and takes the function from
 * 108 to 95 rows, with i declared first (the other declaration orders give more); what is left is
 * the work pointer (r23 for retail's r31, the hoisted constant, the line pointers and the counters
 * one register higher) and DLcreate's length/size order. Without effect or worse: a const copy of
 * the work pointer declared first or last (111, 121 rows, eight instructions more), the parameter
 * itself const, `i * 2 + k` for the index, a counter of its own for the pre-delay loop, and
 * `#pragma opt_lifetimes off` (98), `opt_dead_assignments off` (131) and `opt_loop_invariants off`
 * (137). No compiler from GC/1.0 to 3.0a5.2 does better than GC/1.2.5n here.
 *
 * Wave 47 (GC/1.2.5n allocator trace): everything is pushed in two passes; the work pointer has 27
 * neighbours left at the start of the second, so it is pushed first and coloured last of the
 * long-lived values (r23). A replay with two more neighbours for it (any two values that are still
 * unpushed then, for example two coalesced copies live while it is) gives retail's r31 and every
 * other register except two swaps that follow index order: the comb counter against i (k
 * declared first) and DLcreate's length against its size. Type changes of DLcreate's and
 * DLsetdelay's parameters, a result local, `== FALSE`, casts on memset/__AXFXAlloc/ReverbSTDFree
 * and a named delay-line pointer add no neighbour.
 *
 * Wave 49 (tools/colsim.py on the 1.2.5n trace; want: build/t/std_want.txt in the s2 worktree,
 * probes/dolphin_axfx_reverb_std_W49.py): retail = this graph with THREE independent changes.
 * (1) Two more neighbours for the work pointer (any two coalesced values; a pair in the pre-delay
 * block alone is enough, so they need not touch the loops). (2) i colour after k and j: declaring
 * i after k (`u8 k; u8 j; u8 i;`, also j-k-i, k-i-j, j-i-k) gives exactly that in the replay with
 * (1) applied, so keep it in mind once (1) is found (alone it is 101 rows). (3) A line's length
 * coloured before its size: push order must be pre-delay counter, size, then length and the
 * pre-delay pointer, i.e. size numbered between the declared locals and the inline's parameters.
 * Today the inline's parameters (dl, length) are numbered with the expansion's temporaries and its
 * local `size` with its result, after them; every spelling of size tried (no local, `length << 2`,
 * `* 4`, `sizeof(f32) *`, cast, u32, register, split declaration, assigned then scaled, size and
 * length as parameters in either order) keeps that numbering, and a second inline local (`s32
 * length = max_length`, the +2 moved inside) grows the frame by 16 bytes (retail's 168). Nothing
 * found adds the two neighbours: a local for the allocation result (block or function scope,
 * f32 * or void *, cast), DLsetdelay scaling or copying its parameters, a named copy of the line
 * pointer, a result variable or cast on `return TRUE`, `(u32)` sizes, `int` DLsetdelay, and copy
 * propagation off (297 instructions). Flags checked: -inline on/all/auto,level=8/deferred,
 * -O4,s, -O3, -fp_contract off and no -align give nothing better (deferred: 305 instructions).
 * Neither a coalesced copy of any one or two existing values nor a global K change fixes (2)/(3). *
 * Wave 51 (colsim on the 1.2.5n trace with the wave 49 want, --greedy 6 --neighbours --costs):
 * still 14 of 21 saved-register values wrong. The best chain renumbers the outer counter i (v35)
 * past the temporaries (~94), a comb-loop value (v48) to ~64 and the pre-delay counter (v36) to ~49,
 * and stops with rv and the outer i swapped (r23 for r31); neighbours and costs add nothing. Source
 * forms for a late outer counter: a block-scoped counter for the comb section (105 rows), block
 * counters for both sections (108) and one counter shared by the comb and all-pass loops (108);
 * probes/dolphin_axfx_reverb_std_W51.py. tools/autowant.py stops on GC/1.2.5n units
 * (alloctrace.ADDRS has no 1.2.5n entry), so the want map is still wave 49's.
 *
 * Wave 52 (agent S1, probes/dolphin_axfx_reverb_std_W52S1*.py; tools/autowant.py now runs on
 * 1.2.5n): 108 -> 3 rows, 1 of 76 colours wrong. (1) The two neighbours of the work pointer are
 * PreDelaySize(rv), an inline whose result is passed to __AXFXAlloc and memset in the pre-delay
 * block (each expanded result is a coalesced copy live with rv): rv takes r31 (21 rows; an inline
 * wrapper of __AXFXAlloc or memset there does the same for one of them, a Fail() wrapper nothing).
 * (2) k-j-i declaration order then gives the counters (12 rows). (3) DLcreate takes the table
 * length and adds the 2 itself, `(length + 2)` written at each use (no size local), so the +2
 * value is a back-end temporary numbered after the size (`length += 2;` gives the same graph):
 * the comb line's length and size now match. Left: the all-pass line's length takes r21 for r20.
 * colsim: the all-pass +2 web (v103) must be numbered below the comb's (v71) or the comb's above
 * 103; no neighbour or cost change does it. Without effect (3 rows): every u8 declaration order
 * with this DLcreate, the comb counter shared by the all-pass loop, `2 + length`, u32/int
 * length, AXFXAlloc/Clear wrappers inside DLcreate, `!dl->inputs`, an int return, a cast in
 * powf's argument or DLsetdelay's; worse: the +2 in a declared local of the caller (18), an
 * inline Add2() (24), a second DLcreate local (42), and opt_lifetimes/propagation/common_subs/
 * loop_invariants/dead_assignments/strength_reduction off (27 to 146).
 *
 * Wave 53 (agent S1, probes/dolphin_axfx_reverb_std_W53S1.py): 3 -> 0 rows. The +2 moved to the
 * argument, as the result of an inline that reads the table entry through a const pointer
 * (LineLength(&lens[k])), and DLcreate uses its length as is. The argument by value
 * (`lens[k] + 2`) puts each line's length below its size (18 rows); an inline result taking the
 * entry by value (`Lpad(lens[k])`) gives every register but grows the frame by 8 (24 rows); the
 * pointer form keeps retail's 168-byte frame. A size local in DLcreate swaps length and size
 * (12 rows), size and length as two parameters (12/36).
 */
#include <dolphin/os.h>

#pragma fp_contract off

/* Placeholder symbols are kept: nothing in the binary names these functions. The names are the
 * public AXFX API they correspond to. */
#define powf fn_803B1F00
#define ReverbSTDCreate fn_80387898
#define HandleReverb fn_80387D14
#define ReverbSTDFree fn_803880C8
#define AXFXReverbStdInit fn_803881EC
#define AXFXReverbStdShutdown fn_80388258
#define AXFXReverbStdCallback fn_803882A4

typedef struct AXFX_BUFFERUPDATE {
    s32 *left;
    s32 *right;
    s32 *surround;
} AXFX_BUFFERUPDATE;

typedef void *(*AXFXAllocHook)(u32 size);
typedef void (*AXFXFreeHook)(void *block);
extern AXFXAllocHook __AXFXAlloc;
extern AXFXFreeHook __AXFXFree;

void *memset(void *dst, int value, unsigned long n);
f32 powf(f32 x, f32 y);

typedef struct AXFX_REVSTD_DELAYLINE {
    s32 inPoint;     /* 0x00 */
    s32 outPoint;    /* 0x04 */
    s32 length;      /* 0x08 */
    f32 *inputs;     /* 0x0C */
    f32 lastOutput;  /* 0x10 */
} AXFX_REVSTD_DELAYLINE;

typedef struct AXFX_REVSTD_WORK {
    AXFX_REVSTD_DELAYLINE AP[6]; /* 0x000: all-pass lines, two per bus */
    AXFX_REVSTD_DELAYLINE C[6];  /* 0x078: comb lines, two per bus */
    f32 allPassCoeff;            /* 0x0F0 */
    f32 combCoef[6];             /* 0x0F4 */
    f32 lpLastout[3];            /* 0x10C */
    f32 level;                   /* 0x118 */
    f32 damping;                 /* 0x11C */
    s32 preDelayTime;            /* 0x120: samples */
    f32 *preDelayLine[3];        /* 0x124 */
    f32 *preDelayPtr[3];         /* 0x130 */
} AXFX_REVSTD_WORK;

typedef struct AXFX_REVERBSTD {
    AXFX_REVSTD_WORK rv; /* 0x000 */
    u8 tempDisableFX;    /* 0x13C */
    f32 coloration;      /* 0x140 */
    f32 mix;             /* 0x144 */
    f32 time;            /* 0x148 */
    f32 damping;         /* 0x14C */
    f32 preDelay;        /* 0x150 */
} AXFX_REVERBSTD;

void ReverbSTDFree(AXFX_REVSTD_WORK *rv);

/* Line lengths in samples: the two combs, then the two all-passes. */
static s32 lens[4] = { 1789, 1999, 433, 149 };

static inline s32 PreDelaySize(AXFX_REVSTD_WORK *rv) {
    return rv->preDelayTime * sizeof(f32);
}

static inline void DLsetdelay(AXFX_REVSTD_DELAYLINE *dl, s32 lag) {
    dl->outPoint = dl->inPoint - lag * sizeof(f32);
    while (dl->outPoint < 0) {
        dl->outPoint += dl->length;
    }
}

/* A line holds two samples more than its table length. */
static inline s32 LineLength(const s32 *len) {
    return *len + 2;
}

static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {
    dl->length = length * sizeof(f32);
    dl->inputs = __AXFXAlloc(length * sizeof(f32));
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, length * sizeof(f32));
    dl->lastOutput = 0.0f;
    DLsetdelay(dl, length >> 1);
    dl->inPoint = 0;
    dl->outPoint = 0;
    return TRUE;
}

int ReverbSTDCreate(AXFX_REVSTD_WORK *rv, f32 coloration, f32 time, f32 mix, f32 damping,
                    f32 preDelay) {
    u8 k;
    u8 j;
    u8 i;

    if (coloration < 0.0f || coloration > 1.0f || time < 0.01f || time > 10.0f || mix < 0.0f ||
        mix > 1.0f || damping < 0.0f || damping > 1.0f || preDelay < 0.0f || preDelay > 0.1f) {
        return FALSE;
    }

    memset(rv, 0, sizeof(AXFX_REVSTD_WORK));

    for (i = 0; i < 3; i++) {
        for (k = 0; k < 2; k++) {
            if (!DLcreate(&rv->C[k + i * 2], LineLength(&lens[k]))) {
                ReverbSTDFree(rv);
                return FALSE;
            }
            DLsetdelay(&rv->C[k + i * 2], lens[k]);
            rv->combCoef[k + i * 2] = powf(10.0f, (lens[k] * -3) / (32000.0f * time));
        }
        for (j = 0; j < 2; j++) {
            if (!DLcreate(&rv->AP[j + i * 2], LineLength(&lens[j + 2]))) {
                ReverbSTDFree(rv);
                return FALSE;
            }
            DLsetdelay(&rv->AP[j + i * 2], lens[j + 2]);
        }
        rv->lpLastout[i] = 0.0f;
    }

    rv->allPassCoeff = coloration;
    rv->level = mix;
    rv->damping = damping;
    if (rv->damping < 0.05f) {
        rv->damping = 0.05f;
    }
    rv->damping = 1.0f - (0.05f + 0.8f * rv->damping);

    if (preDelay != 0.0f) {
        rv->preDelayTime = 32000.0f * preDelay;
        for (i = 0; i < 3; i++) {
            rv->preDelayLine[i] = __AXFXAlloc(PreDelaySize(rv));
            if (rv->preDelayLine[i] == NULL) {
                ReverbSTDFree(rv);
                return FALSE;
            }
            memset(rv->preDelayLine[i], 0, PreDelaySize(rv));
            rv->preDelayPtr[i] = rv->preDelayLine[i];
        }
    } else {
        rv->preDelayTime = 0;
        for (i = 0; i < 3; i++) {
            rv->preDelayPtr[i] = NULL;
            rv->preDelayLine[i] = NULL;
        }
    }
    return TRUE;
}

static const f32 value0_3 = 0.3f;
static const f32 value0_6 = 0.6f;
static const double i2fMagic = 4503601774854144.0;

/* One frame of all three buses, in place. Hand-written assembly in the original: no compiler
 * prologue (the frame and the stmw/stfd saves are laid out by hand) and the constants are loaded
 * through r31 with lis/@l pairs after it has been saved. */
asm void HandleReverb(register s32 *samples, register AXFX_REVSTD_WORK *rv) {
    nofralloc
    stwu r1, -0x90(r1)
    stmw r17, 0x8(r1)
    stfd f14, 0x58(r1)
    stfd f15, 0x60(r1)
    stfd f16, 0x68(r1)
    stfd f17, 0x70(r1)
    stfd f18, 0x78(r1)
    stfd f19, 0x80(r1)
    stfd f20, 0x88(r1)
    lis r31, value0_3@ha
    lfs f6, value0_3@l(r31)
    lis r31, value0_6@ha
    lfs f9, value0_6@l(r31)
    lis r31, i2fMagic@ha
    lfd f5, i2fMagic@l(r31)
    lfs f2, 0xf0(r4)
    lfs f11, 0x11c(r4)
    lfs f8, 0x118(r4)
    fmuls f3, f8, f9
    fsubs f4, f9, f3
    lis r30, 0x4330
    stw r30, 0x50(r1)
    li r5, 0x0
L_80387D70:
    slwi r31, r5, 3
    add r31, r31, r4
    lfs f19, 0xf4(r31)
    lfs f20, 0xf8(r31)
    slwi r31, r5, 2
    add r31, r31, r4
    lfs f7, 0x10c(r31)
    lwz r27, 0x124(r31)
    lwz r28, 0x130(r31)
    lwz r31, 0x120(r4)
    subi r22, r31, 0x1
    slwi r22, r22, 2
    add r22, r22, r27
    cmpwi cr7, r31, 0x0
    mulli r31, r5, 0x28
    addi r29, r4, 0x78
    add r29, r29, r31
    addi r30, r4, 0x0
    add r30, r30, r31
    lwz r21, 0x0(r29)
    lwz r20, 0x4(r29)
    lwz r19, 0x14(r29)
    lwz r18, 0x18(r29)
    lfs f15, 0x10(r29)
    lfs f16, 0x24(r29)
    lwz r26, 0x8(r29)
    lwz r25, 0x1c(r29)
    lwz r7, 0xc(r29)
    lwz r8, 0x20(r29)
    lwz r12, 0x0(r30)
    lwz r11, 0x4(r30)
    lwz r10, 0x14(r30)
    lwz r9, 0x18(r30)
    lfs f17, 0x10(r30)
    lfs f18, 0x24(r30)
    lwz r24, 0x8(r30)
    lwz r23, 0x1c(r30)
    lwz r17, 0xc(r30)
    lwz r6, 0x20(r30)
    lwz r30, 0x0(r3)
    xoris r30, r30, 0x8000
    stw r30, 0x54(r1)
    lfd f12, 0x50(r1)
    fsubs f12, f12, f5
    li r31, 0x9f
    mtctr r31
L_80387E28:
    fmr f13, f12
    beq cr7, L_80387E48
    lfs f13, 0x0(r28)
    addi r28, r28, 0x4
    cmpw r28, r22
    stfs f12, -0x4(r28)
    bne+ L_80387E48
    mr r28, r27
L_80387E48:
    fmadds f8, f19, f15, f13
    lwzu r29, 0x4(r3)
    fmadds f9, f20, f16, f13
    stfsx f8, r7, r21
    addi r21, r21, 0x4
    stfsx f9, r8, r19
    lfsx f14, r7, r20
    addi r20, r20, 0x4
    lfsx f16, r8, r18
    cmpw r21, r26
    cmpw cr1, r20, r26
    addi r19, r19, 0x4
    addi r18, r18, 0x4
    fmr f15, f14
    cmpw cr5, r19, r25
    fadds f14, f14, f16
    cmpw cr6, r18, r25
    bne+ L_80387E94
    li r21, 0x0
L_80387E94:
    xoris r29, r29, 0x8000
    fmadds f9, f2, f17, f14
    bne+ cr1, L_80387EA4
    li r20, 0x0
L_80387EA4:
    stw r29, 0x54(r1)
    bne+ cr5, L_80387EB0
    li r19, 0x0
L_80387EB0:
    stfsx f9, r17, r12
    fnmsubs f14, f2, f9, f17
    addi r12, r12, 0x4
    bne+ cr6, L_80387EC4
    li r18, 0x0
L_80387EC4:
    lfsx f17, r17, r11
    cmpw cr5, r12, r24
    addi r11, r11, 0x4
    cmpw cr6, r11, r24
    bne+ cr5, L_80387EDC
    li r12, 0x0
L_80387EDC:
    bne+ cr6, L_80387EE4
    li r11, 0x0
L_80387EE4:
    fmuls f14, f14, f6
    lfd f10, 0x50(r1)
    fmadds f14, f11, f7, f14
    fmadds f9, f2, f18, f14
    fmr f7, f14
    stfsx f9, r6, r10
    fnmsubs f14, f2, f9, f18
    fmuls f8, f4, f12
    lfsx f18, r6, r9
    addi r10, r10, 0x4
    addi r9, r9, 0x4
    fmadds f14, f3, f14, f8
    cmpw cr5, r10, r23
    cmpw cr6, r9, r23
    fctiwz f14, f14
    bne+ cr5, L_80387F28
    li r10, 0x0
L_80387F28:
    bne+ cr6, L_80387F30
    li r9, 0x0
L_80387F30:
    li r31, -0x4
    fsubs f12, f10, f5
    stfiwx f14, r3, r31
    bdnz L_80387E28
    fmr f13, f12
    beq cr7, L_80387F60
    lfs f13, 0x0(r28)
    addi r28, r28, 0x4
    cmpw r28, r22
    stfs f12, -0x4(r28)
    bne+ L_80387F60
    mr r28, r27
L_80387F60:
    fmadds f8, f19, f15, f13
    fmadds f9, f20, f16, f13
    stfsx f8, r7, r21
    addi r21, r21, 0x4
    stfsx f9, r8, r19
    lfsx f14, r7, r20
    addi r20, r20, 0x4
    lfsx f16, r8, r18
    cmpw r21, r26
    cmpw cr1, r20, r26
    addi r19, r19, 0x4
    addi r18, r18, 0x4
    fmr f15, f14
    cmpw cr5, r19, r25
    fadds f14, f14, f16
    cmpw cr6, r18, r25
    bne+ L_80387FA8
    li r21, 0x0
L_80387FA8:
    fmadds f9, f2, f17, f14
    bne+ cr1, L_80387FB4
    li r20, 0x0
L_80387FB4:
    bne+ cr5, L_80387FBC
    li r19, 0x0
L_80387FBC:
    stfsx f9, r17, r12
    fnmsubs f14, f2, f9, f17
    addi r12, r12, 0x4
    bne+ cr6, L_80387FD0
    li r18, 0x0
L_80387FD0:
    lfsx f17, r17, r11
    cmpw cr5, r12, r24
    addi r11, r11, 0x4
    cmpw cr6, r11, r24
    bne+ cr5, L_80387FE8
    li r12, 0x0
L_80387FE8:
    bne+ cr6, L_80387FF0
    li r11, 0x0
L_80387FF0:
    fmuls f14, f14, f6
    fmadds f14, f11, f7, f14
    mulli r31, r5, 0x28
    fmadds f9, f2, f18, f14
    fmr f7, f14
    addi r29, r4, 0x78
    add r29, r29, r31
    stfsx f9, r6, r10
    fnmsubs f14, f2, f9, f18
    fmuls f8, f4, f12
    lfsx f18, r6, r9
    addi r10, r10, 0x4
    addi r9, r9, 0x4
    fmadds f14, f3, f14, f8
    cmpw cr5, r10, r23
    cmpw cr6, r9, r23
    fctiwz f14, f14
    bne+ cr5, L_8038803C
    li r10, 0x0
L_8038803C:
    bne+ cr6, L_80388044
    li r9, 0x0
L_80388044:
    addi r30, r4, 0x0
    add r30, r30, r31
    stfiwx f14, r0, r3
    stw r21, 0x0(r29)
    stw r20, 0x4(r29)
    stw r19, 0x14(r29)
    stw r18, 0x18(r29)
    addi r3, r3, 0x4
    stfs f15, 0x10(r29)
    stfs f16, 0x24(r29)
    slwi r31, r5, 2
    add r31, r31, r4
    addi r5, r5, 0x1
    stw r12, 0x0(r30)
    stw r11, 0x4(r30)
    stw r10, 0x14(r30)
    stw r9, 0x18(r30)
    cmpwi r5, 0x3
    stfs f17, 0x10(r30)
    stfs f18, 0x24(r30)
    stfs f7, 0x10c(r31)
    stw r28, 0x130(r31)
    bne L_80387D70
    lfd f14, 0x58(r1)
    lfd f15, 0x60(r1)
    lfd f16, 0x68(r1)
    lfd f17, 0x70(r1)
    lfd f18, 0x78(r1)
    lfd f19, 0x80(r1)
    lfd f20, 0x88(r1)
    lmw r17, 0x8(r1)
    addi r1, r1, 0x90
    blr
}

void ReverbSTDFree(AXFX_REVSTD_WORK *rv) {
    u8 i;

    for (i = 0; i < 6; i++) {
        if (rv->AP[i].inputs != NULL) {
            __AXFXFree(rv->AP[i].inputs);
            rv->AP[i].inputs = NULL;
        }
    }
    for (i = 0; i < 6; i++) {
        if (rv->C[i].inputs != NULL) {
            __AXFXFree(rv->C[i].inputs);
            rv->C[i].inputs = NULL;
        }
    }
    if (rv->preDelayTime != 0) {
        for (i = 0; i < 3; i++) {
            if (rv->preDelayLine[i] != NULL) {
                __AXFXFree(rv->preDelayLine[i]);
                rv->preDelayLine[i] = NULL;
            }
        }
    }
}

int AXFXReverbStdInit(AXFX_REVERBSTD *reverb) {
    int result;
    BOOL enabled;

    enabled = OSDisableInterrupts();
    reverb->tempDisableFX = FALSE;
    result = ReverbSTDCreate(&reverb->rv, reverb->coloration, reverb->time, reverb->mix,
                             reverb->damping, reverb->preDelay);
    OSRestoreInterrupts(enabled);
    return result;
}

int AXFXReverbStdShutdown(AXFX_REVERBSTD *reverb) {
    BOOL enabled = OSDisableInterrupts();

    ReverbSTDFree(&reverb->rv);
    OSRestoreInterrupts(enabled);
    return TRUE;
}

void AXFXReverbStdCallback(AXFX_BUFFERUPDATE *bufferUpdate, AXFX_REVERBSTD *reverb) {
    if (!reverb->tempDisableFX) {
        HandleReverb(bufferUpdate->left, &reverb->rv);
    }
}
