/* RenderWare matrices (RwMatrix*), 0x8047E100..0x8047FA28: the default multiply, orthonormalising,
 * the error measures, the module's close and open (engine plugin 0x402), the tolerances,
 * optimising, RwMatrixMultiply, rotation, RwMatrixInvert, RwMatrixScale, RwMatrixTranslate,
 * RwMatrixTransform, RwMatrixDestroy and RwMatrixCreate.
 *
 * One source file: its .rodata is the default tolerances (0x8051C2C0), its .data the message
 * "Invalid combination type" (0x8056DF50), its .bss the matrix free list (0x805E2A58), its .sdata
 * the free list's parameters (0x805EDE98), its .sbss the module's RwModuleInfo (0x805F1560) and its
 * .sdata2 the pool 0.0f, 1.0f, pi/180 (0x805FB2A0..0x805FB2B0). The default multiply at
 * 0x8047E100 is the function the module open stores, not an rwSList one.
 * fn_8047EBB8 (RwMatrixMultiply) is hand-written paired-single assembly in the original
 * (psq_l/ps_madds blocks behind a bare frame) and is kept as an asm function (wave 46). fn_8047E298 (the orthonormalise worker) and fn_8047E990 (RwMatrixOptimize) were written in
 * wave 42.
 * fn_8047E750 and fn_8047E7A8 (the error measures) match since wave 43 through inline vector
 * helpers (R5Dot, also for the squared lengths): written out in place their products and sums
 * take other float registers (probes/RenderWare_RwMatrix_W43.py, _W43b.py).
 * fn_8047E298 (the orthonormalise worker) matches since wave 47: each absolute dot product is
 * written `if (x >= 0.0f) { x = x; } else { x = -x; }` under `#pragma opt_lifetimes off` (the
 * self-copy keeps the empty arm's `b`, retail's `bne`/`b` pair; with lifetimes split the copies
 * take other float registers).
 * fn_8047ECD4 (RwMatrixRotateOneMinusCosineSine) and fn_8047F0B0 (RwMatrixInvert) match since wave
 * 54 (probes/RenderWare_RwMatrix_W54R3.py, _W54R3c.py); see their comments.
 * fn_8047E990 (RwMatrixOptimize) matches since wave 58 and the file links (main.dol OK; its
 * .bss -4, .data -7, .rodata -4 and .sdata2 -4 are alignment padding). The measures, out of line
 * above, are inlined automatically. Wave 55 (R3, probes/RenderWare_RwMatrix_W55R3*.py): GC/2.7
 * shares an axis load across the `check` test only between expansions of inline functions that
 * take the matrix (the measures and the identity-error inline), never with the caller's own reads
 * or reads through a `const RwV3d *`; retail's mix (up/at shared, the right axis reloaded) is the
 * identity inline reading the right axis through `&matrix->right`. Retail's `li r5,0 ... mr r0,r5`
 * (the && value starting as a copy of the flag's zero) is the copied zero of an inline's locals:
 * the flag and the && value are locals of R5IsIdentity. Wave 57 (R5, probes/
 * RenderWare_RwMatrix_W57R5*.py): R5Dot defined after fn_8047E298 and the squared lengths written
 * R5Dot(v, v) give retail's @N names for the pool (0.0f @77, 1.0f @129) and the tolerances (@144).
 * Wave 58 (R5, probes/RenderWare_RwMatrix_W58R5.py): autowant/colsim on the trace gave the order
 * constraints retail's float registers need; R5IdentityError's comment lists the four source
 * changes that meet them (25 rows -> 0). The message is @274 here against
 * retail's @251 (306 before): the identity inline still costs about 23 names more than retail's
 * source did (R5IsIdentity alone costs 11 over a caller-side test, which loses the copied zero).
 *
 * Written from the retail code; the fn_ symbols are kept because game code calls them by address.
 * C.
 * Flags: GC/2.7 -O4,p, no stmw/lmw, automatic inlining, -lang=c, writable pooled strings
 * (cflags_rw_r5). Measured per file against the other RenderWare flag sets: GC 2.0-2.7 give the
 * same code, GC 1.3.2, -O4,s, stmw/lmw and -inline noauto match fewer functions, and the
 * read-only string sets (cflags_rw_r3/r6/c) would move strings out of .data/.sdata.
 * Wave 46: fn_8047E298's three absolute values were tried as ternaries, `if (x < 0)`, `if (!(x >=
 * 0))`, an inline R5Abs, a goto, a do/while(0) and an empty `;` arm, every combination (401
 * variants, probes/RenderWare_RwMatrix_W46a1.py): none keeps retail's `bne`/`b` pair with its
 * registers (best: the same 9 rows; three if-forms give 283 instructions but an mfcr test).
 */
#include "Game/rw/r5.h"

void *fn_8047FC04(s32 entrySize, s32 entriesPerBlock, s32 alignment, s32 preallocBlocks, void *inPlace,
                  u32 hint);   /* RwFreeListCreateAndPreallocateSpace */
RwBool fn_8047FCDC(void *freeList); /* RwFreeListDestroy */
RwMatrix *fn_8047E100(RwMatrix *dst, const RwMatrix *a, const RwMatrix *b);
RwMatrix *fn_8047EBB8(RwMatrix *dst, const RwMatrix *a, const RwMatrix *b); /* RwMatrixMultiply (asm, below) */
f32 fn_80482394(f32 x); /* inverse square root */
double sin(double x);
double cos(double x);

/* The matrix free list: matrices per block, blocks to preallocate, and the list itself. */
s32 lbl_805EDE98 = 256;
s32 lbl_805EDE9C = 1;
R5FreeList lbl_805E2A58;

/* The matrix module's bookkeeping. */
R5ModuleInfo lbl_805F1560;

#define R5MATRIXGLOBAL ((R5MatrixGlobals *)((u8 *)lbl_805F15B4 + lbl_805F1560.globalsOffset))

/* The matrix module's own multiply (C), which the module open installs: dst = a x b, flags
 * untouched. */
RwMatrix *fn_8047E100(RwMatrix *dst, const RwMatrix *a, const RwMatrix *b) {
    dst->right.x = a->right.x * b->right.x + a->right.y * b->up.x + a->right.z * b->at.x;
    dst->right.y = a->right.x * b->right.y + a->right.y * b->up.y + a->right.z * b->at.y;
    dst->right.z = a->right.x * b->right.z + a->right.y * b->up.z + a->right.z * b->at.z;
    dst->up.x = a->up.x * b->right.x + a->up.y * b->up.x + a->up.z * b->at.x;
    dst->up.y = a->up.x * b->right.y + a->up.y * b->up.y + a->up.z * b->at.y;
    dst->up.z = a->up.x * b->right.z + a->up.y * b->up.z + a->up.z * b->at.z;
    dst->at.x = a->at.x * b->right.x + a->at.y * b->up.x + a->at.z * b->at.x;
    dst->at.y = a->at.x * b->right.y + a->at.y * b->up.y + a->at.z * b->at.y;
    dst->at.z = a->at.x * b->right.z + a->at.y * b->up.z + a->at.z * b->at.z;
    dst->pos.x = b->pos.x + (a->pos.x * b->right.x + a->pos.y * b->up.x + a->pos.z * b->at.x);
    dst->pos.y = b->pos.y + (a->pos.x * b->right.y + a->pos.y * b->up.y + a->pos.z * b->at.y);
    dst->pos.z = b->pos.z + (a->pos.x * b->right.z + a->pos.y * b->up.z + a->pos.z * b->at.z);
    return dst;
}

/* Orthonormalises a matrix (RwMatrixOrthoNormalize's worker): the three axes are normalised, the
 * pair closest to orthogonal is kept, and the other axes are rebuilt from cross products. */
#pragma auto_inline off
#pragma opt_lifetimes off
RwMatrix *fn_8047E298(RwMatrix *dst, const RwMatrix *src) {
    RwV3d right;
    RwV3d up;
    RwV3d at;
    RwV3d pos;
    RwV3d *a;
    RwV3d *b;
    RwV3d *c;
    f32 rightScale;
    f32 upScale;
    f32 atScale;

    right = src->right;
    up = src->up;
    at = src->at;
    pos = src->pos;
    {
        RwV3d sq;

        sq.x = right.x * right.x;
        sq.y = right.y * right.y;
        sq.z = right.z * right.z;
        rightScale = fn_80482394(sq.x + sq.y + sq.z);
    }
    right.x *= rightScale;
    right.y *= rightScale;
    right.z *= rightScale;
    {
        RwV3d sq;

        sq.x = up.x * up.x;
        sq.y = up.y * up.y;
        sq.z = up.z * up.z;
        upScale = fn_80482394(sq.x + sq.y + sq.z);
    }
    up.x *= upScale;
    up.y *= upScale;
    up.z *= upScale;
    {
        RwV3d sq;

        sq.x = at.x * at.x;
        sq.y = at.y * at.y;
        sq.z = at.z * at.z;
        atScale = fn_80482394(sq.x + sq.y + sq.z);
    }
    at.x *= atScale;
    at.y *= atScale;
    at.z *= atScale;
    if (rightScale > 0.0f) {
        if (upScale > 0.0f) {
            if (atScale > 0.0f) {
                f32 upAt;
                f32 atRight;
                f32 rightUp;

                upAt = up.x * at.x + up.y * at.y + up.z * at.z;
                if (upAt >= 0.0f) {
                    upAt = upAt;
                } else {
                    upAt = -upAt;
                }
                atRight = at.x * right.x + at.y * right.y + at.z * right.z;
                if (atRight >= 0.0f) {
                    atRight = atRight;
                } else {
                    atRight = -atRight;
                }
                rightUp = right.x * up.x + right.y * up.y + right.z * up.z;
                if (rightUp >= 0.0f) {
                    rightUp = rightUp;
                } else {
                    rightUp = -rightUp;
                }
                if (upAt < atRight) {
                    if (upAt < rightUp) {
                        a = &up;
                        b = &at;
                        c = &right;
                    } else {
                        a = &right;
                        b = &up;
                        c = &at;
                    }
                } else if (atRight < rightUp) {
                    a = &at;
                    b = &right;
                    c = &up;
                } else {
                    a = &right;
                    b = &up;
                    c = &at;
                }
            } else {
                a = &right;
                b = &up;
                c = &at;
            }
        } else {
            a = &at;
            b = &right;
            c = &up;
        }
    } else {
        a = &up;
        b = &at;
        c = &right;
    }
    c->x = a->y * b->z - a->z * b->y;
    c->y = a->z * b->x - a->x * b->z;
    c->z = a->x * b->y - a->y * b->x;
    {
        f32 scale = fn_80482394(c->x * c->x + c->y * c->y + c->z * c->z);

        c->x *= scale;
        c->y *= scale;
        c->z *= scale;
    }
    b->x = c->y * a->z - c->z * a->y;
    b->y = c->z * a->x - c->x * a->z;
    b->z = c->x * a->y - c->y * a->x;
    {
        f32 scale = fn_80482394(b->x * b->x + b->y * b->y + b->z * b->z);

        b->x *= scale;
        b->y *= scale;
        b->z *= scale;
    }
    dst->right = right;
    dst->up = up;
    dst->at = at;
    dst->pos = pos;
    dst->flags = (dst->flags | 3) & ~0x20000;
    return dst;
}
#pragma opt_lifetimes reset
#pragma auto_inline reset

/* RwV3dDotProduct. The vector helpers are inline functions: written in place, the products and
 * sums get other float registers (wave 43, probes/RenderWare_RwMatrix_W43*.py). Defined here,
 * after the orthonormalise worker, and used for the squared lengths too (no separate length
 * helper): that gives retail's @N names for the pool and the tolerances (wave 57, R5). */
static inline f32 R5Dot(const RwV3d *a, const RwV3d *b) {
    return a->x * b->x + a->y * b->y + a->z * b->z;
}

/* The determinant of the rotation part. */
f32 fn_8047E704(const RwMatrix *matrix) {
    RwV3d cross;

    cross.x = matrix->up.y * matrix->at.z - matrix->up.z * matrix->at.y;
    cross.y = matrix->up.z * matrix->at.x - matrix->up.x * matrix->at.z;
    cross.z = matrix->up.x * matrix->at.y - matrix->up.y * matrix->at.x;
    return cross.x * matrix->right.x + cross.y * matrix->right.y + cross.z * matrix->right.z;
}

/* How far the axes are from orthogonal: the sum of their squared dot products. */
f32 fn_8047E750(const RwMatrix *matrix) {
    f32 upAt = R5Dot(&matrix->up, &matrix->at);
    f32 atRight = R5Dot(&matrix->at, &matrix->right);
    f32 rightUp = R5Dot(&matrix->right, &matrix->up);

    return upAt * upAt + atRight * atRight + rightUp * rightUp;
}


/* How far the axes are from unit length. The errors are declared last axis first: expanded in
 * fn_8047E990 the right axis' error is then numbered above the up axis' and takes retail's f30
 * (wave 58; the out-of-line copy is the same either way). */
f32 fn_8047E7A8(const RwMatrix *matrix) {
    f32 atError;
    f32 upError;
    f32 rightError;

    rightError = R5Dot(&matrix->right, &matrix->right) - 1.0f;
    upError = R5Dot(&matrix->up, &matrix->up) - 1.0f;
    atError = R5Dot(&matrix->at, &matrix->at) - 1.0f;
    return rightError * rightError + upError * upError + atError * atError;
}

/* Closes the matrix module. */
void *fn_8047E828(void *instance) {
    if (R5MATRIXGLOBAL->freeList != 0) {
        fn_8047FCDC(R5MATRIXGLOBAL->freeList);
        R5MATRIXGLOBAL->freeList = 0;
    }
    lbl_805F1560.numInstances--;
    return instance;
}

RwBool fn_8047E960(const RwV3d *tolerance);

/* Opens the matrix module: the free list of matrices, the default optimizations and tolerances. */
void *fn_8047E88C(void *instance, s32 offset) {
    lbl_805F1560.globalsOffset = offset;
    R5MATRIXGLOBAL->freeList = fn_8047FC04(sizeof(RwMatrix), lbl_805EDE98, 4, lbl_805EDE9C, &lbl_805E2A58, 0x4000D);
    if (R5MATRIXGLOBAL->freeList == 0) {
        instance = 0;
    } else {
        RwV3d tolerance = {0.01f, 0.01f, 0.01f};

        R5MATRIXGLOBAL->optimizations = 0x20000;
        R5MATRIXGLOBAL->multiply = fn_8047E100;
        fn_8047E960(&tolerance);
        lbl_805F1560.numInstances++;
    }
    return instance;
}

/* RwMatrixSetTolerance. */
RwBool fn_8047E960(const RwV3d *tolerance) {
    R5MATRIXGLOBAL->tolerance = *tolerance;
    return 1;
}

/* How far the matrix is from the identity: the squared distances of the axes from the unit axes
 * plus the position's squared length. The right axis is read through a pointer (retail reloads
 * it after the measures, but keeps their up and at loads). Wave 58 (R5, probes/
 * RenderWare_RwMatrix_W58R5*.py), each part measured with alloctrace/colsim against retail:
 * - the diagonal's distances from 1 of the right and up axes are taken first (retail creates
 *   up.y - 1 before the right axis' y square); the at axis' stays in its own sum (taken first
 *   it is scheduled early);
 * - x, y and z are reused for the axes: their later webs are numbered by the order in which the
 *   variables are first assigned (y on the right axis, then x and z on the up axis), which puts
 *   the position's y above its x and its z lowest, as retail colours them; so the right axis'
 *   z is read through the pointer;
 * - the locals are declared z, y, x and the errors last axis first: an expansion's locals are
 *   numbered in declaration order, and retail colours the later ones first;
 * - the right axis' error starts the sum (error = error + ...): written as one expression the
 *   sum is put into the caller's comparison and the tolerance is loaded before it (retail loads
 *   it after the sum); `+=` would add the other errors up first. */
static inline f32 R5IdentityError(const RwMatrix *matrix) {
    const RwV3d *right = &matrix->right;
    f32 z;
    f32 y;
    f32 x;
    f32 dx = right->x - 1.0f;
    f32 dy = matrix->up.y - 1.0f;
    f32 posError;
    f32 atError;
    f32 upError;
    f32 error;

    y = right->y;
    {
        f32 sqy = y * y;
        f32 sqz = right->z * right->z;

        error = dx * dx + sqy + sqz;
    }
    x = matrix->up.x;
    z = matrix->up.z;
    {
        f32 sqx = x * x;
        f32 sqz = z * z;

        upError = sqx + dy * dy + sqz;
    }
    x = matrix->at.x;
    y = matrix->at.y;
    z = matrix->at.z;
    {
        f32 sqx = x * x;
        f32 sqy = y * y;

        atError = sqx + sqy + (z - 1.0f) * (z - 1.0f);
    }
    x = matrix->pos.x;
    y = matrix->pos.y;
    z = matrix->pos.z;
    {
        f32 sqx = x * x;
        f32 sqy = y * y;
        f32 sqz = z * z;

        posError = sqx + sqy + sqz;
    }
    error = error + upError + atError + posError;
    return error;
}

/* The identity flag: tested only when the axes are normal and orthogonal. */
static inline RwBool R5IsIdentity(const RwMatrix *matrix, const RwV3d *tolerance, RwBool isNormal, RwBool isOrthogonal) {
    RwBool isIdentity = 0;
    RwBool check = isNormal && isOrthogonal;

    if (check) {
        if (tolerance->z >= R5IdentityError(matrix)) {
            isIdentity = 1;
        }
    }
    return isIdentity;
}

/* RwMatrixOptimize: sets the flags that say the axes are normal, orthogonal and the identity,
 * as far as the tolerances (the module's when none are given) allow. */
RwMatrix *fn_8047E990(RwMatrix *matrix, const RwV3d *tolerance) {
    RwBool isIdentity;
    RwBool isNormal;
    RwBool isOrthogonal;
    RwBool check;
    u32 flags;

    if (tolerance == 0) {
        tolerance = &R5MATRIXGLOBAL->tolerance;
    }
    isNormal = tolerance->x >= fn_8047E7A8(matrix);
    isOrthogonal = tolerance->y >= fn_8047E750(matrix);
    isIdentity = R5IsIdentity(matrix, tolerance, isNormal, isOrthogonal);
    flags = matrix->flags;
    flags = isNormal ? (flags | 1) : (flags & ~1);
    flags = isOrthogonal ? (flags | 2) : (flags & ~2);
    flags = isIdentity ? (flags | 0x20000) : (flags & ~0x20000);
    matrix->flags = flags;
    return matrix;
}

void fn_8047EBA0(u32 *object) {
    object[3] &= 0xFFFDFFFC;
}

/* RwMatrixMultiply: hand-written paired-single assembly in the original. It builds its own bare
 * frame (stwu, then f30/f31 saved as both doubles and paired singles, stfd plus psq_st), which no
 * compiler prologue does, and multiplies with interleaved psq_l/ps_muls0/ps_madds0/ps_madds1
 * blocks; the flags word is the AND of the two inputs'. */
asm RwMatrix *fn_8047EBB8(RwMatrix *dst, const RwMatrix *a, const RwMatrix *b) {
    nofralloc
    stwu r1, -48(r1)
    stfd f31, 32(r1)
    psq_st f31, 40(r1), 0, 0
    stfd f30, 16(r1)
    psq_st f30, 24(r1), 0, 0
    psq_l f8, 0(r5), 0, 0
    psq_l f0, 0(r4), 0, 0
    psq_l f2, 16(r4), 0, 0
    ps_muls0 f12, f8, f0
    psq_l f9, 16(r5), 0, 0
    ps_muls0 f13, f8, f2
    psq_l f4, 32(r4), 0, 0
    psq_l f6, 48(r4), 0, 0
    ps_muls0 f30, f8, f4
    psq_l f11, 48(r5), 0, 0
    ps_madds1 f12, f9, f0, f12
    psq_l f10, 32(r5), 0, 0
    ps_madds1 f13, f9, f2, f13
    ps_madds0 f31, f8, f6, f11
    psq_l f1, 8(r4), 1, 0
    ps_madds1 f30, f9, f4, f30
    psq_l f3, 24(r4), 1, 0
    ps_madds0 f12, f10, f1, f12
    psq_l f5, 40(r4), 1, 0
    ps_madds1 f31, f9, f6, f31
    psq_l f7, 56(r4), 1, 0
    ps_madds0 f13, f10, f3, f13
    psq_l f8, 8(r5), 1, 0
    psq_st f12, 0(r3), 0, 0
    ps_madds0 f30, f10, f5, f30
    ps_madds0 f31, f10, f7, f31
    psq_l f11, 56(r5), 1, 0
    psq_st f13, 16(r3), 0, 0
    ps_muls0 f12, f8, f0
    psq_l f9, 24(r5), 1, 0
    psq_st f30, 32(r3), 0, 0
    ps_muls0 f13, f8, f2
    psq_l f10, 40(r5), 1, 0
    ps_madds1 f12, f9, f0, f12
    lwz r0, 12(r4)
    lwz r4, 12(r5)
    ps_madds0 f11, f8, f6, f11
    ps_muls0 f30, f8, f4
    psq_st f31, 48(r3), 0, 0
    ps_madds1 f13, f9, f2, f13
    and r4, r0, r4
    ps_madds1 f11, f9, f6, f11
    stw r4, 12(r3)
    ps_madds0 f12, f10, f1, f12
    ps_madds1 f8, f9, f4, f30
    ps_madds0 f13, f10, f3, f13
    psq_st f12, 8(r3), 1, 0
    ps_madds0 f11, f10, f7, f11
    ps_madds0 f8, f10, f5, f8
    psq_st f13, 24(r3), 1, 0
    psq_st f8, 40(r3), 1, 0
    psq_st f11, 56(r3), 1, 0
    psq_l f31, 40(r1), 0, 0
    lfd f31, 32(r1)
    psq_l f30, 24(r1), 0, 0
    lfd f30, 16(r1)
    addi r1, r1, 48
    blr
}

/* RwMatrixOrthoNormalize. */
RwMatrix *fn_8047ECB4(RwMatrix *dst, const RwMatrix *src) {
    return fn_8047E298(dst, src);
}

#define R5MATRIXFREELIST (*(void **)((u8 *)lbl_805F15B4 + lbl_805F1560.globalsOffset))

/* Builds the rotation about the unit `axis` by the angle whose sine and 1 - cosine are given, and
 * replaces the matrix by it or combines it before (1) or after (2) the matrix. Matches since wave
 * 54 with the axis read through the pointer in every expression (copies of x, y and z in locals
 * moved the axis into volatile registers where retail keeps z in f31), each vector formed and
 * scaled whole before the next, and the rotation's elements stored in matrix order with the
 * position and flags last (probes/RenderWare_RwMatrix_W54R3c.py, variant ax_rw_rw). */
RwMatrix *fn_8047ECD4(RwMatrix *matrix, const RwV3d *axis, f32 oneMinusCos, f32 sinA, s32 combineOp) {

    RwMatrix rotation;
    RwMatrix result;
    RwV3d leading;
    RwV3d crossed;
    RwV3d sine;

    leading.x = 1.0f - axis->x * axis->x;
    leading.y = 1.0f - axis->y * axis->y;
    leading.z = 1.0f - axis->z * axis->z;
    leading.x *= oneMinusCos;
    leading.y *= oneMinusCos;
    leading.z *= oneMinusCos;
    crossed.x = axis->y * axis->z;
    crossed.y = axis->z * axis->x;
    crossed.z = axis->x * axis->y;
    crossed.x *= oneMinusCos;
    crossed.y *= oneMinusCos;
    crossed.z *= oneMinusCos;
    sine.x = axis->x * sinA;
    sine.y = axis->y * sinA;
    sine.z = axis->z * sinA;
    rotation.right.x = 1.0f - leading.x;
    rotation.right.y = crossed.z + sine.z;
    rotation.right.z = crossed.y - sine.y;
    rotation.up.x = crossed.z - sine.z;
    rotation.up.y = 1.0f - leading.y;
    rotation.up.z = crossed.x + sine.x;
    rotation.at.x = crossed.y + sine.y;
    rotation.at.y = crossed.x - sine.x;
    rotation.at.z = 1.0f - leading.z;
    rotation.pos.x = 0.0f;
    rotation.pos.y = 0.0f;
    rotation.pos.z = 0.0f;
    rotation.flags = 3;
    switch (combineOp) {
    case 0:
        *matrix = rotation;
        break;
    case 1:
        fn_8047EBB8(&result, &rotation, matrix);
        *matrix = result;
        break;
    case 2:
        fn_8047EBB8(&result, matrix, &rotation);
        *matrix = result;
        break;
    default:
        R5ERROR(1, (0x80000003, "Invalid combination type"));
        matrix = 0;
        break;
    }
    return matrix;
}


/* RwMatrixRotate: the rotation about `axis` by `angle` degrees. */
RwMatrix *fn_8047EFC8(RwMatrix *matrix, const RwV3d *axis, f32 angle, s32 combineOp) {

    f32 sinA;
    f32 radians = (3.1415927f / 180.0f) * angle;
    f32 recip = fn_80482394(axis->x * axis->x + axis->y * axis->y + axis->z * axis->z);
    RwV3d unit;
    f32 cosA;

    unit.x = axis->x * recip;
    unit.y = axis->y * recip;
    unit.z = axis->z * recip;
    sinA = (f32)sin(radians);
    cosA = (f32)cos(radians);
    fn_8047ECD4(matrix, &unit, 1.0f - cosA, sinA, combineOp);
    return matrix;
}


/* RwMatrixInvert: a copy for an identity matrix, the transpose for an orthonormal one, else the
 * adjoint over the determinant. Four cofactors are written as negated differences, -(a*b - c*d):
 * retail computes c*d alone and fuses a*b into an fnmsubs (wave 54), and the identity test masks
 * the optimisation flags before the matrix's (`and` after the `rlwinm`). */
RwMatrix *fn_8047F0B0(RwMatrix *dst, const RwMatrix *src) {
    if (src->flags & (R5MATRIXGLOBAL->optimizations & 0x20000)) {
        *dst = *src;
    } else if ((src->flags & 3) == 3) {
        dst->right.x = src->right.x;
        dst->right.y = src->up.x;
        dst->right.z = src->at.x;
        dst->up.x = src->right.y;
        dst->up.y = src->up.y;
        dst->up.z = src->at.y;
        dst->at.x = src->right.z;
        dst->at.y = src->up.z;
        dst->at.z = src->at.z;
        dst->pos.x = -(src->pos.x * src->right.x + src->pos.y * src->right.y + src->pos.z * src->right.z);
        dst->pos.y = -(src->pos.x * src->up.x + src->pos.y * src->up.y + src->pos.z * src->up.z);
        dst->pos.z = -(src->pos.x * src->at.x + src->pos.y * src->at.y + src->pos.z * src->at.z);
        dst->flags = 3;
    } else {
        f32 det;
        f32 recip;

        dst->right.x = src->up.y * src->at.z - src->up.z * src->at.y;
        dst->right.y = -(src->right.y * src->at.z - src->right.z * src->at.y);
        dst->right.z = src->right.y * src->up.z - src->right.z * src->up.y;
        det = dst->right.x * src->right.x + dst->right.y * src->up.x + dst->right.z * src->at.x;
        if (*(s32 *)&det != 0) {
            recip = 1.0f / det;
        } else {
            recip = 1.0f;
        }
        dst->right.x *= recip;
        dst->right.y *= recip;
        dst->right.z *= recip;
        dst->up.x = recip * -(src->up.x * src->at.z - src->up.z * src->at.x);
        dst->up.y = recip * (src->right.x * src->at.z - src->right.z * src->at.x);
        dst->up.z = recip * -(src->right.x * src->up.z - src->right.z * src->up.x);
        dst->at.x = recip * (src->up.x * src->at.y - src->up.y * src->at.x);
        dst->at.y = recip * -(src->right.x * src->at.y - src->right.y * src->at.x);
        dst->at.z = recip * (src->right.x * src->up.y - src->right.y * src->up.x);
        dst->pos.x = -(src->pos.x * dst->right.x + src->pos.y * dst->up.x + src->pos.z * dst->at.x);
        dst->pos.y = -(src->pos.x * dst->right.y + src->pos.y * dst->up.y + src->pos.z * dst->at.y);
        dst->pos.z = -(src->pos.x * dst->right.z + src->pos.y * dst->up.z + src->pos.z * dst->at.z);
        dst->flags = 0;
    }
    return dst;
}

#define SETIDENTITY(m)                do {                                  (m)->at.z = 1.0f;                 (m)->up.y = 1.0f;                 (m)->right.x = 1.0f;              (m)->up.x = 0.0f;                 (m)->right.z = 0.0f;              (m)->right.y = 0.0f;              (m)->at.y = 0.0f;                 (m)->at.x = 0.0f;                 (m)->up.z = 0.0f;                 (m)->pos.z = 0.0f;                (m)->pos.y = 0.0f;                (m)->pos.x = 0.0f;                (m)->flags |= 0x20003;        } while (0)

/* RwMatrixScale: replaces the matrix by a scale, or scales its axes before (1) or after (2) it. */
RwMatrix *fn_8047F398(RwMatrix *matrix, const RwV3d *scale, s32 combineOp) {
    switch (combineOp) {
    case 0:
        SETIDENTITY(matrix);
        matrix->right.x = scale->x;
        matrix->up.y = scale->y;
        matrix->at.z = scale->z;
        break;
    case 1:
        matrix->right.x *= scale->x;
        matrix->right.y *= scale->x;
        matrix->right.z *= scale->x;
        matrix->up.x *= scale->y;
        matrix->up.y *= scale->y;
        matrix->up.z *= scale->y;
        matrix->at.x *= scale->z;
        matrix->at.y *= scale->z;
        matrix->at.z *= scale->z;
        break;
    case 2:
        matrix->right.x *= scale->x;
        matrix->right.y *= scale->y;
        matrix->right.z *= scale->z;
        matrix->up.x *= scale->x;
        matrix->up.y *= scale->y;
        matrix->up.z *= scale->z;
        matrix->at.x *= scale->x;
        matrix->at.y *= scale->y;
        matrix->at.z *= scale->z;
        matrix->pos.x *= scale->x;
        matrix->pos.y *= scale->y;
        matrix->pos.z *= scale->z;
        break;
    default:
        R5ERROR(1, (0x80000003, "Invalid combination type"));
        matrix = 0;
        break;
    }
    matrix->flags &= ~0x20003;
    return matrix;
}

/* RwMatrixTranslate: replaces the matrix by a translation, or translates it in its own frame (1) or
 * the parent's (2). */
RwMatrix *fn_8047F59C(RwMatrix *matrix, const RwV3d *translation, s32 combineOp) {
    switch (combineOp) {
    case 0:
        SETIDENTITY(matrix);
        matrix->pos.x = translation->x;
        matrix->pos.y = translation->y;
        matrix->pos.z = translation->z;
        break;
    case 1:
        matrix->pos.x += translation->x * matrix->right.x + translation->y * matrix->up.x +
                         translation->z * matrix->at.x;
        matrix->pos.y += translation->x * matrix->right.y + translation->y * matrix->up.y +
                         translation->z * matrix->at.y;
        matrix->pos.z += translation->x * matrix->right.z + translation->y * matrix->up.z +
                         translation->z * matrix->at.z;
        break;
    case 2:
        matrix->pos.x += translation->x;
        matrix->pos.y += translation->y;
        matrix->pos.z += translation->z;
        break;
    default:
        R5ERROR(1, (0x80000003, "Invalid combination type"));
        matrix = 0;
        break;
    }
    matrix->flags &= ~0x20000;
    return matrix;
}

/* RwMatrixTransform: replaces the matrix by `transform`, or multiplies it before (1) or after (2). */
RwMatrix *fn_8047F72C(RwMatrix *matrix, const RwMatrix *transform, s32 combineOp) {
    switch (combineOp) {
    case 0:
        *matrix = *transform;
        break;
    case 1: {
        RwMatrix result;

        fn_8047EBB8(&result, transform, matrix);
        *matrix = result;
        break;
    }
    case 2: {
        RwMatrix result;

        fn_8047EBB8(&result, matrix, transform);
        *matrix = result;
        break;
    }
    default:
        R5ERROR(1, (0x80000003, "Invalid combination type"));
        matrix = 0;
        break;
    }
    return matrix;
}

/* RwMatrixDestroy. */
RwBool fn_8047F958(RwMatrix *matrix) {
    RWSRCGLOBAL(memoryFree)(R5MATRIXFREELIST, matrix);
    return 1;
}

/* RwMatrixCreate: a new identity matrix. */
RwMatrix *fn_8047F994(void) {
    RwMatrix *matrix = (RwMatrix *)RWSRCGLOBAL(memoryAlloc)(R5MATRIXFREELIST, 0x3000D);

    if (matrix != 0) {
        matrix->flags = 3;
        matrix->at.z = 1.0f;
        matrix->up.y = 1.0f;
        matrix->right.x = 1.0f;
        matrix->up.x = 0.0f;
        matrix->right.z = 0.0f;
        matrix->right.y = 0.0f;
        matrix->at.y = 0.0f;
        matrix->at.x = 0.0f;
        matrix->up.z = 0.0f;
        matrix->pos.z = 0.0f;
        matrix->pos.y = 0.0f;
        matrix->pos.x = 0.0f;
        matrix->flags |= 0x20003;
    }
    return matrix;
}
