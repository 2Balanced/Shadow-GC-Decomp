/* RenderWare core: the vector module (0x8048222C-0x80482984).
 * RwV3dNormalize, RwV3dLength, _rwSqrt and _rwInvSqrt (table lookups), RwV2dLength, then
 * RwV3dTransformPoint (0x80482458), RwV3dTransformPoints (0x804824A4) and RwV3dTransformVector
 * (0x80482504), which retail has as hand-written paired-single assembly (psq_l/ps_madds0/ps_madds1/
 * psq_st, no compiler prologue): they are kept as asm functions (wave 46). Then the module close
 * and open, which build the two mantissa tables of 0x800 entries for odd and even exponents with
 * the C library's inline sqrtf. The file owns the module globals (.sbss) and its constant pool
 * (.sdata2 0x805FB2B0-0x805FB2D0). The two table builders are static functions defined first: the
 * module open inlines them, and their own copies (dead-stripped in retail) put 1.0f at the head of
 * the pool, as in retail.
 * Boundary: the plugin registry ends at 0x8048222C; the resource heap after 0x80482984 has no data
 * and is its own file. C, cflags_rw_core (configure.py).
 * Matching (wave 46). What closed _rwVectorOpen (fn_804825EC):
 * - the table pointer is `volatile u32 *`: retail stores each entry before it reloads the volatile
 *   spin, where a plain pointer lets GC/2.7 hoist the reload above the store;
 * - the loops are in an inline function of their own (SqrtTableFill, InvSqrtTableFill) that takes
 *   spin and root by pointer: GC/2.7 lays the frame out by inline depth (the builders' spin/root
 *   above, the fill's loop locals below, each expansion's locals ascending in declaration order),
 *   which is retail's frame; with the loops in the builders every local is one ascending group;
 * - the inverse table's first loop divides a local `one` that also initialises spin, so the 1.0f
 *   is loaded once, as in retail; its second loop divides the literal and loads it again. */
#include "Game/rw/r6.h"

extern s32 lbl_805EDCC8[]; /* __float_nan */

f32 fn_80482340(f32 value);
f32 fn_80482394(f32 value);

static RwModuleInfo vectorModule;

#define RWVECTORGLOBAL(var) (RWGLOBALAT(RwSqrtTables, vectorModule.globalsOffset).var)

/* The C library's inline sqrtf: two Newton steps on the reciprocal square root estimate. */
static inline f32 Sqrt(f32 x) {
    if (x > 0.0f) {
        f64 guess = __frsqrte((f64)x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        guess = 0.5 * guess * (3.0 - guess * guess * x);
        return (f32)(x * guess);
    } else if (x < 0.0) {
        return *(f32 *)lbl_805EDCC8;
    }
    return x;
}

/* Fills both halves of a table from the running mantissa in spin: 0x800 entries for odd exponents
 * after the 0x800 for even ones, each the root's bits less the exponent bias of its half. */
static inline void SqrtTableFill(u32 *table, volatile RwSplitBits *spin, volatile RwSplitBits *root) {
    volatile u32 *entry = table + 0x800;
    s32 i;

    for (i = 0; i < 0x800; i++) {
        volatile u32 bits;
        root->nReal = Sqrt(spin->nReal);
        bits = root->nUInt - 0x1FC00000;
        *entry++ = bits;
        spin->nUInt += 0x1000;
    }
    entry = table;
    for (i = 0; i < 0x800; i++) {
        volatile RwSplitBits root2;
        volatile u32 bits;
        root2.nReal = Sqrt(spin->nReal);
        bits = root2.nUInt - 0x20000000;
        *entry++ = bits;
        spin->nUInt += 0x1000;
    }
}

static inline void InvSqrtTableFill(u32 *table, volatile RwSplitBits *spin, volatile RwSplitBits *root,
                                    f32 one) {
    volatile u32 *entry = table + 0x800;
    s32 i;

    for (i = 0; i < 0x800; i++) {
        volatile u32 bits;
        root->nReal = one / Sqrt(spin->nReal);
        bits = root->nUInt - 0x20000000;
        *entry++ = bits;
        spin->nUInt += 0x1000;
    }
    entry = table;
    for (i = 0; i < 0x800; i++) {
        volatile RwSplitBits root2;
        volatile u32 bits;
        root2.nReal = 1.0f / Sqrt(spin->nReal);
        bits = root2.nUInt - 0x1FC00000;
        *entry++ = bits;
        spin->nUInt += 0x1000;
    }
}

static RwBool SqrtTableCreate(void) {
    u32 *table = (u32 *)RwEngineInstance->memoryFuncs.rwmalloc(0x4000, 0x40401);

    if (!table) {
        RWERROR((0x80000013, 0x4000));
        return FALSE;
    } else {
        volatile RwSplitBits spin;
        volatile RwSplitBits root;

        spin.nReal = 1.0f;
        SqrtTableFill(table, &spin, &root);
        RWVECTORGLOBAL(sqrtTab) = table;
    }
    return TRUE;
}

static RwBool InvSqrtTableCreate(void) {
    u32 *table = (u32 *)RwEngineInstance->memoryFuncs.rwmalloc(0x4000, 0x40401);

    if (!table) {
        RWERROR((0x80000013, 0x4000));
        return FALSE;
    } else {
        volatile RwSplitBits spin;
        volatile RwSplitBits root;
        f32 one = 1.0f;

        spin.nReal = one;
        InvSqrtTableFill(table, &spin, &root, one);
        RWVECTORGLOBAL(invSqrtTab) = table;
    }
    return TRUE;
}

/* RwV3dNormalize. */
f32 fn_8048222C(RwV3d *out, const RwV3d *in) {
    f32 length2 = in->x * in->x + in->y * in->y + in->z * in->z;
    f32 length = fn_80482340(length2);
    f32 recip = fn_80482394(length2);

    out->x = in->x * recip;
    out->y = in->y * recip;
    out->z = in->z * recip;
    if (length <= 0.0f) {
        RWERROR((0x19));
    }
    return length;
}

/* RwV3dLength. */
f32 fn_80482300(const RwV3d *in) {
    return fn_80482340(in->x * in->x + in->y * in->y + in->z * in->z);
}

/* _rwSqrt: mantissa table lookup. */
f32 fn_80482340(f32 value) {
    volatile RwSplitBits bits;

    bits.nReal = value;
    if (bits.nUInt != 0) {
        bits.nUInt += 0x800;
        bits.nUInt = ((bits.nUInt >> 1) & 0x3FC00000) +
                     RWVECTORGLOBAL(sqrtTab)[(bits.nUInt >> 12) & 0xFFF];
    }
    return bits.nReal;
}

/* _rwInvSqrt. */
f32 fn_80482394(f32 value) {
    volatile RwSplitBits bits;

    bits.nReal = value;
    if (bits.nUInt != 0) {
        bits.nUInt += 0x800;
        bits.nUInt = ((~bits.nUInt >> 1) & 0x3FC00000) +
                     RWVECTORGLOBAL(invSqrtTab)[(bits.nUInt >> 12) & 0xFFF];
    }
    return bits.nReal;
}

/* RwV2dLength. */
f32 fn_804823F0(const RwV2d *in) {
    volatile RwSplitBits bits;

    bits.nReal = in->x * in->x + in->y * in->y;
    if (bits.nUInt != 0) {
        bits.nUInt += 0x800;
        bits.nUInt = ((bits.nUInt >> 1) & 0x3FC00000) +
                     RWVECTORGLOBAL(sqrtTab)[(bits.nUInt >> 12) & 0xFFF];
    }
    return bits.nReal;
}

/* RwV3dTransformPoint, RwV3dTransformPoints and RwV3dTransformVector: hand-written paired-single
 * assembly in the original. None has a compiler prologue or frame; they load the matrix with
 * psq_l (half the rows through the single-element form), multiply with ps_muls0/ps_madds0/
 * ps_madds1, walk the arrays with psq_lu/psq_stu and keep twelve FPRs live, which GC/2.7 does not
 * generate from C. */
asm RwV3d *fn_80482458(register RwV3d *pointOut, register const RwV3d *pointIn,
                       register const RwMatrix *matrix) {
    nofralloc
    psq_l f8, 0(pointIn), 0, 0
    psq_l f0, 0(matrix), 0, 0
    psq_l f6, 48(matrix), 0, 0
    psq_l f1, 8(matrix), 1, 0
    psq_l f7, 56(matrix), 1, 0
    ps_madds0 f10, f0, f8, f6
    psq_l f2, 16(matrix), 0, 0
    ps_madds0 f11, f1, f8, f7
    psq_l f3, 24(matrix), 1, 0
    ps_madds1 f10, f2, f8, f10
    psq_l f9, 8(pointIn), 1, 0
    psq_l f4, 32(matrix), 0, 0
    ps_madds1 f11, f3, f8, f11
    ps_madds0 f10, f4, f9, f10
    psq_l f5, 40(matrix), 1, 0
    ps_madds0 f11, f5, f9, f11
    psq_st f10, 0(pointOut), 0, 0
    psq_st f11, 8(pointOut), 1, 0
    blr
}

asm RwV3d *fn_804824A4(register RwV3d *pointsOut, register const RwV3d *pointsIn,
                       register s32 numPoints, register const RwMatrix *matrix) {
    nofralloc
    mtctr numPoints
    psq_l f0, 0(matrix), 0, 0
    psq_l f1, 8(matrix), 1, 0
    subi r5, pointsOut, 4
    psq_l f6, 48(matrix), 0, 0
    psq_l f7, 56(matrix), 1, 0
    psq_l f8, 0(pointsIn), 0, 0
    psq_lu f9, 8(pointsIn), 1, 0
    psq_l f2, 16(matrix), 0, 0
    psq_l f3, 24(matrix), 1, 0
    psq_l f4, 32(matrix), 0, 0
    psq_l f5, 40(matrix), 1, 0
loop:
    ps_madds0 f10, f0, f8, f6
    ps_madds0 f11, f1, f8, f7
    ps_madds1 f10, f2, f8, f10
    ps_madds1 f11, f3, f8, f11
    psq_lu f8, 4(pointsIn), 0, 0
    ps_madds0 f10, f4, f9, f10
    ps_madds0 f11, f5, f9, f11
    psq_lu f9, 8(pointsIn), 1, 0
    psq_stu f10, 4(r5), 0, 0
    psq_stu f11, 8(r5), 1, 0
    bdnz loop
    blr
}

asm RwV3d *fn_80482504(register RwV3d *vectorOut, register const RwV3d *vectorIn,
                       register const RwMatrix *matrix) {
    nofralloc
    psq_l f6, 0(vectorIn), 0, 0
    psq_l f0, 0(matrix), 0, 0
    psq_l f1, 8(matrix), 1, 0
    ps_muls0 f10, f0, f6
    psq_l f2, 16(matrix), 0, 0
    ps_muls0 f11, f1, f6
    psq_l f3, 24(matrix), 1, 0
    psq_l f7, 8(vectorIn), 1, 0
    ps_madds1 f10, f2, f6, f10
    psq_l f4, 32(matrix), 0, 0
    ps_madds1 f11, f3, f6, f11
    psq_l f5, 40(matrix), 1, 0
    ps_madds0 f10, f4, f7, f10
    ps_madds0 f11, f5, f7, f11
    psq_st f10, 0(vectorOut), 0, 0
    psq_st f11, 8(vectorOut), 1, 0
    blr
}

/* _rwVectorClose. */
void *fn_80482548(void *instance) {
    if (RWVECTORGLOBAL(invSqrtTab)) {
        RwEngineInstance->memoryFuncs.rwfree(RWVECTORGLOBAL(invSqrtTab));
        RWVECTORGLOBAL(invSqrtTab) = NULL;
    }
    if (RWVECTORGLOBAL(sqrtTab)) {
        RwEngineInstance->memoryFuncs.rwfree(RWVECTORGLOBAL(sqrtTab));
        RWVECTORGLOBAL(sqrtTab) = NULL;
    }
    vectorModule.numInstances--;
    return instance;
}

/* _rwVectorOpen. */
void *fn_804825EC(void *instance, s32 offset) {
    vectorModule.globalsOffset = offset;
    if (!SqrtTableCreate()) {
        return NULL;
    }
    if (!InvSqrtTableCreate()) {
        return NULL;
    }
    vectorModule.numInstances++;
    return instance;
}
