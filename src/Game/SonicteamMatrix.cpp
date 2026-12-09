/* The game's 3x4 matrix routines (Mtx34f, Game/MathTypes.h): building translation, scale and
 * rotation matrices, products, transforms, inverses and the look-at matrix, and the identity matrix
 * other units read (lbl_805E0720). Other units call them by their fn_ names, so they keep them; the
 * library's own class and function names are unknown and everything here is named from what the
 * code does. The functions that build a matrix return it by value (the twelve-value constructor
 * below); written with an output pointer instead, GC/2.7 schedules their epilogues differently.
 * Definitions are in reverse address order (deferred inlining emits functions last-defined first).
 *
 * Matching since wave 60 (all 28 functions; the unit links). fn_8040BCD4 (the in-place inverse)
 * had retail's 137 instructions in retail's order since wave 44 and differed only in float register
 * numbers (87 rows until wave 55, 62 in waves 56-58, 35 in wave 59, 0 since wave 60: see those
 * notes; the wave 60 note says what closed it). Its structure, which the earlier spellings missed
 * (they either shared the middle cofactor's products with the determinant, as fn_8040BEF8 does,
 * or reloaded every value after the test):
 * - the determinant is read through the inline's pointer to const and the twelve results through
 *   a second pointer to const, an alias of m. The optimizer does not unite loads through two
 *   pointer variables, so it shares no product across the test; the code generator's own value
 *   numbering, which follows a block into its single-predecessor successor, then removes the
 *   second set of loads and the two cofactors whose instructions repeat exactly (m00's and
 *   m20's), but not the middle one's, whose products the determinant had fused the other way
 *   round. Read through m itself the values are reloaded after the test; with one alias for
 *   both, the products are shared.
 * - the twelve results are formed in address order: named locals until wave 58; since wave 59
 *   the arguments of a setter whose parameters come last first (as SetValues' arguments they are
 *   evaluated right to left: 141 instructions, f21 saved too).
 * Left until wave 59: retail has the row-0 loads in f9-f11 above the six cofactor loads (f3-f8) and the third
 * cofactor in f2; GC/2.7 has m01, m00, the cofactor and m02 in f2-f5 below them, whatever the
 * declaration order of the twelve results (300 orders, tools/shapesearch.py), the spelling of the
 * determinant (row 0 or the cofactors in locals, a reference parameter, written in place through
 * an alias of its own) or the alias (pointer, const pointer, reference, declared at four places);
 * probes/Game_SonicteamMatrix_W44*.py. Wave 43: the optimizer pragmas around the function do not
 * help (probes/Game_SonicteamMatrix_W43.py).
 * Wave 47 (tools/alloctrace.py --cls 3, probes/Game_SonicteamMatrix_W47.py): the six cofactor
 * entries are the optimizer's common subexpressions of the determinant (v65-v70, created third
 * term first, then the first), and their colouring order already gives retail's f3-f8; the row-0
 * loads are back-end temporaries created later (m02 v72, m00 v75, m01 v78), so they are coloured
 * first and take f2/f3/f5. Retail needs them numbered below the cofactors, m00 > m01 > m02. Row 0
 * in locals is copy-propagated away (or, with propagation off, changes the code); row 0 read
 * through the results' alias c makes it a common subexpression of the results too (m01 v62, m02
 * v63, m00 v51: 90 rows, m00 then lives in f31); the determinant evaluated twice, the twelve
 * term orders of an inline DetY(row, cofactors) and the W44c spellings on the current source stay
 * at 87 rows or more. */
/* Wave 49 (agent g3): colsim --cls 3 with retail's ten volatile registers (cofactor loads f3-f8,
 * row 0 f9-f11, the third cofactor f2) finds no single change and its greedy renumbering gets 2
 * of 10 right; the residue needs the row-0 loads created before the cofactors, which no spelling
 * tried gives. */
/* Wave 51 (agent M8, probes/Game_SonicteamMatrix_W51M8.py): row 0 passed to an inline determinant
 * as float parameters (first or last) adds three instructions (102 rows); through a second
 * alias it leaves the 87 rows. */
/* Wave 53 (agent G3, probes/Game_SonicteamMatrix_W53G3.py, _W53G3b.py): row 0 as locals of the
 * determinant inline (any order) is forwarded away (87 rows); row 0 as locals shared by the
 * determinant and the results keeps them live as declared locals but reloads or reorders (89 rows
 * through a const alias, 139-143 through m). */
/* Wave 54 (agent G2, probes/Game_SonicteamMatrix_W54G2.py): row 0 as caller locals declared
 * without initialisers (every declaration order) and assigned before the determinant: written out
 * in the caller the determinant loses the inline's sharing (154 instructions, 147 rows); left in
 * its inline with the results reading the locals, 140 instructions and 92 rows or more. */
/* Wave 50 (S1): not an order residue: fn_8040BCD4 has retail's 137 instructions in retail's order
 * (fndiff); the 87 rows are float register numbers only (see above). */
/* Wave 56 (agent G2, probes/Game_SonicteamMatrix_W56G2.py): the determinant block (the first 20
 * instructions after the prologue) now has retail's registers, and the function is at 62 rows,
 * all float register numbers in the block after the test. How:
 * - row 0 is read through the results' alias c (DeterminantRow0(c, m)), so its three entries are
 *   the optimizer's common subexpressions of the determinant and the results and are numbered
 *   below the cofactor entries (W47's 90-row shape).
 * - the optimizer numbers those common subexpressions by the statement that first REUSES them:
 *   a later statement gives lower numbers, and inside one statement they are numbered left to
 *   right (traced over 20 statement orders). Retail needs m00 > m01 > m02, but every result that
 *   reads m00 reads m01 or m02 to its right. So r21 comes first and reads m01 through a second
 *   alias d (m00 is then first reused there, alone), r22 second (m01 first reused there) and m02
 *   later (with r21 reading m01 through c: 88 rows). Spelling r21 as (m01 * m20 - m00 * m21)
 *   instead orders them too but gives an fmsubs where retail has fnmsubs.
 * - the other ten statement orders and the declaration order of the twelve results come from a
 *   search (1500 random orders and hill climbing on both; 62 is the floor found, 64 with the
 *   declarations in address order).
 * Left (colsim with retail's registers: 37 of 80 nodes wrong, no single change; greedy 7 changes
 * leave 20): retail gives inv f28 and m03/m13/m23 f27/f26/f25 after three products take
 * f31-f29, and short-lived results land in saved registers (r01 f29, r02 f31, r03 f27). Tried
 * without gain: 1/det written in each result (66), the results as fields of a local Mtx34f or a
 * float[12] (no change), m03/m13/m23 read through d in one statement (65-92), and a random search
 * over aliases per element and statement (60, with nine aliases). */
/* Wave 57 (agent G2, probes/Game_SonicteamMatrix_W57G2.py): flipped to Matching in a worktree,
 * main.dol differs only inside fn_8040BCD4 (0x8040BD70-0x8040BE98): the linker drops the weak
 * __as__ copy (Game/DevilDoomCtrlUnitBit, linked, defines it first) with its exception records, and
 * the .sdata2 zero word is padding, so the unit links the moment this function matches.
 * `#pragma optimization_level` 1/2/3 around it: 211 rows (244 instructions), 70 and 69; the
 * declaration and statement orders searched again under level 2 or 3 reach 57 rows (l3best), but
 * autowant then finds the instructions out of retail's order; not kept. The plain in-place
 * inverse (the nine rotation entries in locals, the translation column read after the test,
 * the results stored in address order or through SetValues) is 138 instructions, 77 rows: the
 * optimizer shares the middle cofactor's two products with the result r10 (fsubs, fneg) where
 * retail fuses them; with the rotation locals read first and the determinant read through m,
 * 150 instructions (n_*, n4_*). */
/* Wave 58 (agent G1, probes/Game_SonicteamMatrix_W58G1.py): the gap between the exception-record
 * names of fn_8040BAC4 and this function counts the @N numbers this function takes: retail 68
 * (@322 -> @390), this source 45 (@326 -> @371); the next gap (fn_8040BEF8, 58) is equal. A named
 * result costs about two numbers fewer than the same expression passed as an argument, so retail's
 * 68 is what the twelve results as SetValues' arguments give (fn_8040BEF8 passes them to its
 * constructor the same way). Evaluated right to left, though, the translation entries then define
 * the products they share with the third column's entries (141 instructions, f21 saved, 136 rows).
 * A setter with its parameters in reverse order (row, column or rotation-then-translation order,
 * reversed) gives retail's instructions in retail's order at 68 numbers and 87-89 rows (float
 * registers), but no game setter takes its values that way; the results as fields of a local
 * Mtx34f or float[12] keep the order at 78 numbers (89 rows); the cofactors in locals with inv in
 * the arguments take 45 (62 with only the translation cofactors in locals), 89 rows. m03/m13/m23
 * read into locals after inv reach 36 rows (hill climb over both orders) but take 42 numbers,
 * further from retail, so that shape is not kept. The game's only other 3x4 inverses in the asm
 * are fn_8040BEF8 and RenderWare's fn_8047F0B0. */
/* Wave 59 (agent G1, probes/Game_SonicteamMatrix_W59G1.py): the results are now the arguments of
 * SetValuesReversed (a source-only helper taking them last first), with m03/m13/m23 in locals
 * after inv and the alias d read once in each of r21, r11 and r20: 35 rows (fuzzy 96.31% ->
 * 98.58%), 65 @N numbers (retail 68, the wave 58 source 45). Without the translation locals the
 * same shape takes retail's 68 and 63 rows. How it was found: every shape with retail's
 * instruction order has the same float interference graph (1185 edges, labelled by value), and
 * colouring it in retail's order needs a specific creation order of the values, which a model of
 * the allocator (tools/colsim.py) scores per order:
 * - an argument whose expression reads only values computed earlier is forwarded to its store
 *   and created there, after every argument; one that first computes a shared value or reads
 *   memory directly stays in the inline's parameter (numbered with the inline's locals). A read
 *   through d is such a direct read, and the code generator's value numbering still merges it with
 *   the same load through c, so the instructions do not change. r00 is forwarded whatever it
 *   reads: its store is the first, so no store lies between.
 * - the cofactor chains must be created in address order (one created early puts 14-64 values in
 *   other registers).
 * Left (13 values): retail needs the row-0 entries numbered m02 < m01 < m00 above every shared
 * product, but the optimizer numbers a common subexpression by the statement that first reuses it
 * (later statements lower), and m00 is first reused in r11, after r03 reuses r02's products; r00
 * forwarded (retail keeps it in a parameter: C01 and r00 swap f0/f24); r03 must be a declared local
 * (or a value made right after its chain), not a parameter (r03 and the product m01*m10 swap
 * f23/f27). With those three the model gives retail's registers. Tried without gain: r03 in a
 * local before the call (45 rows; r01/r02 then forwarded, and a read through d in r02 breaks the
 * order), const float & parameters (31 rows but 54 @N numbers; r00 then stays in its parameter),
 * the determinant through c only (shares C00/C20 in the optimizer, 47 rows at best), reads through
 * d in r03, r12 or r22 and an early rotation argument (instruction order lost), reads through m
 * instead of d (reloads, 143-157 instructions). */
/* Wave 60 (agent G1, probes/Game_SonicteamMatrix_W60G1.py): fn_8040BCD4 matches (35 rows -> 0) and
 * the unit links. Three changes to the wave 59 shape, each traced (tools/alloctrace.py) and scored
 * with tools/colsim.py on the function's float interference graph before it was built:
 * - row 0 read into locals a00, a01, a02 after inv, in that order (before or after the translation
 *   locals, or before the test: the same). The locals are copy-propagated away as before, but each
 *   row-0 entry is now first reused at its local's assignment: m00, then m01, then m02, after the
 *   determinant and before every shared product, which numbers them m02 < m01 < m00 above the
 *   products, as retail's registers need (the wave 59 note's first point). Other orders of the
 *   three locals: 17-28 rows.
 * - `#pragma opt_dead_assignments off` round the function: r00, r01 and r20 are then numbered next
 *   to the declared locals (r00 was forwarded: the second point), and r03, assigned to a declared
 *   local inside its argument (`(r03 = inv * ...)`, declared last), keeps that local's node, the
 *   lowest number (the third point). Without the pragma: 19 rows (the row-0 order is right, r00 is
 *   forwarded and r03 stays in the inline's parameter). Under the pragma, r03 computed in its local
 *   before the call changes which arguments are forwarded (9 rows); a plain argument leaves r03 in
 *   the parameter (5 rows); `(r03 = ..., r03)` changes the code (138 instructions).
 * - d is read in r21 and r11 only (a read in r20 as well: 0 rows but 67 numbers; r21 or r11 alone:
 *   4-5 rows; neither: 9).
 * Instead of the row-0 locals, dead reads of row 0 under the same pragma (`u = c00; u = c01;
 * u = c02;`, deleted before the interference graph is built), with the r03 assignment, also give 0
 * rows but 69 numbers; the locals give retail's 68. The @N numbers: this function's gap is retail's
 * 68 (wave 59: 65); every group from fn_8040B6F8 on is one number below retail's (wave 59:
 * fn_8040B80C-fn_8040BAC4 +4, fn_8040BCD4/fn_8040BEF8 +1), the -1 coming from the stretch
 * fn_8040B33C -> fn_8040B6F8 (48 numbers, retail 49; no respelling of one of its functions that keeps
 * the code adds exactly one); see UnkMatrix_80325384 for the five numbers the weak __as__ copy
 * took. */
#define lbl_805E0720 lbl_805E0720_declared
#include "Game/MathTypes.h"
#undef lbl_805E0720
#include "Game/Fn8040CopyVector3.h"
#include "Game/Quaternion.h"
#include <dolphin/types.h>

/* The game's matrix as constructed from twelve values (struct name invented): the identity and
 * zero matrices are built this way when the game starts. */
struct UnkMatrixValues_805E0720 : public Mtx34f {
    UnkMatrixValues_805E0720(float m00, float m01, float m02, float m03, float m10, float m11, float m12,
                             float m13, float m20, float m21, float m22, float m23) {
        values[0][0] = m00;
        values[0][1] = m01;
        values[0][2] = m02;
        values[0][3] = m03;
        values[1][0] = m10;
        values[1][1] = m11;
        values[1][2] = m12;
        values[1][3] = m13;
        values[2][0] = m20;
        values[2][1] = m21;
        values[2][2] = m22;
        values[2][3] = m23;
    }
    UnkMatrixValues_805E0720(const UnkMatrixValues_805E0720 &other);
};

/* A matrix assigned through fn_8040C148 (as in Game/DevilDoomCtrlUnitBit.cpp; struct name
 * inferred). Its assignment is only declared here: the one copy is DevilDoomCtrlUnitBit's
 * (0x80325384). Wave 60: defined here as well (inline, kept out of line by GC/2.7), the weak copy
 * the linker drops added 48 bytes of .text and an exception record to this unit and five @N
 * numbers after fn_8040B6F8, where retail's names are one apart from this source's throughout. */
struct UnkMatrix_80325384 : public Mtx34f {
    UnkMatrix_80325384 &operator=(const Mtx34f &matrix);
};

void fn_80031568(float *s, float *c, float angle);

extern "C" {
float fn_8040CA84(const UnkQuatf_801B1DD4 *q);
void fn_8040CE74(Vec3f *v);
float fn_8040CF90(const Vec3f *a, const Vec3f *b);
void fn_8040CFB8(Vec3f *out, const Vec3f *a, const Vec3f *b);

void fn_8040B07C(Mtx34f *m, const Vec3f *scale);
UnkMatrixValues_805E0720 fn_8040B0C0(float radians);
UnkMatrixValues_805E0720 fn_8040B138(float radians);
UnkMatrixValues_805E0720 fn_8040B1B0(float radians);
UnkMatrixValues_805E0720 fn_8040B228(const UnkQuatf_801B1DD4 *q);
UnkMatrixValues_805E0720 fn_8040B33C(const Vec3f *eye, const Vec3f *up, const Vec3f *target);
void fn_8040B4D0(Mtx34f *out, const Mtx34f *m);
void fn_8040B52C(Mtx34f *m, float x, float y, float z);
Vec3f fn_8040B618(const Mtx34f *m, const Vec3f *v);
Vec3f fn_8040B67C(const Mtx34f *m, const Vec3f *v);
void fn_8040B790(Mtx34f *m, const Vec3f *scale);
void fn_8040B8C0(Mtx34f *m, const UnkQuatf_801B1DD4 *q);
UnkMatrixValues_805E0720 fn_8040B8FC(const Mtx34f *a, const Mtx34f *b);
void fn_8040BAC4(Mtx34f *m, const Mtx34f *other);
void fn_8040BCD4(Mtx34f *m);
UnkMatrixValues_805E0720 fn_8040BEF8(const Mtx34f *m);
float fn_8040C168(const Mtx34f *m, int row, int column);
float *fn_8040C17C(Mtx34f *m, int row, int column);
}

extern const UnkMatrixValues_805E0720 lbl_805E0720(1.0f, 0.0f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f, 0.0f, 0.0f, 0.0f,
                                                   1.0f, 0.0f);
extern const UnkMatrixValues_805E0720 lbl_805E0750(0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f,
                                                   0.0f, 0.0f);

#define M(m, r, c) ((m)->values[r][c])

/* Vector difference and cross product (fn_8040CD74, fn_8040CFB8), called as returning their result by
 * value. */
typedef Vec3f (*Vec3fBinaryFn)(const Vec3f *a, const Vec3f *b);

#define V(v) (reinterpret_cast<Vec3f *>(&(v)))

/* Sets all twelve values (name inferred; the game's matrix class sets itself this way). */
inline void SetValues(Mtx34f *m, float m00, float m01, float m02, float m03, float m10, float m11, float m12,
                      float m13, float m20, float m21, float m22, float m23) {
    M(m, 0, 0) = m00;
    M(m, 0, 1) = m01;
    M(m, 0, 2) = m02;
    M(m, 0, 3) = m03;
    M(m, 1, 0) = m10;
    M(m, 1, 1) = m11;
    M(m, 1, 2) = m12;
    M(m, 1, 3) = m13;
    M(m, 2, 0) = m20;
    M(m, 2, 1) = m21;
    M(m, 2, 2) = m22;
    M(m, 2, 3) = m23;
}

// FNS

float *fn_8040C17C(Mtx34f *m, int row, int column) {
    return &(&M(m, 0, 0))[column + row * 4];
}

float fn_8040C168(const Mtx34f *m, int row, int column) {
    return (&M(m, 0, 0))[column + row * 4];
}

void fn_8040C148(Mtx34f *m, const Mtx34f *from) {
    for (int i = 0; i < 12; i++) {
        (&M(m, 0, 0))[i] = (&M(from, 0, 0))[i];
    }
}

#define m00 M(m, 0, 0)
#define m01 M(m, 0, 1)
#define m02 M(m, 0, 2)
#define m03 M(m, 0, 3)
#define m10 M(m, 1, 0)
#define m11 M(m, 1, 1)
#define m12 M(m, 1, 2)
#define m13 M(m, 1, 3)
#define m20 M(m, 2, 0)
#define m21 M(m, 2, 1)
#define m22 M(m, 2, 2)
#define m23 M(m, 2, 3)
/* The determinant of the rotation part (name inferred). */
inline float Determinant(const Mtx34f *m) {
    return m00 * (m11 * m22 - m12 * m21) + m01 * (m12 * m20 - m10 * m22) + m02 * (m10 * m21 - m11 * m20);
}

UnkMatrixValues_805E0720 fn_8040BEF8(const Mtx34f *m) {
    float det = Determinant(m);
    if (det == 0.0f) {
        return *static_cast<const UnkMatrixValues_805E0720 *>(m);
    }
    float inv = 1.0f / det;
    return UnkMatrixValues_805E0720(
        inv * (m11 * m22 - m12 * m21), inv * -(m01 * m22 - m02 * m21), inv * (m01 * m12 - m02 * m11),
        inv * -(m01 * m12 * m23 + m02 * m13 * m21 + m03 * m11 * m22 - m03 * m12 * m21 - m02 * m11 * m23 - m01 * m13 * m22),
        inv * -(m10 * m22 - m12 * m20), inv * (m00 * m22 - m02 * m20), inv * -(m00 * m12 - m02 * m10),
        inv * (m00 * m12 * m23 + m02 * m13 * m20 + m03 * m10 * m22 - m03 * m12 * m20 - m02 * m10 * m23 - m00 * m13 * m22),
        inv * (m10 * m21 - m11 * m20), inv * -(m00 * m21 - m01 * m20), inv * (m00 * m11 - m01 * m10),
        inv * -(m00 * m11 * m23 + m01 * m13 * m20 + m03 * m10 * m21 - m03 * m11 * m20 - m01 * m10 * m23 - m00 * m13 * m21));
}

/* The determinant with row 0 read through its own pointer (name inferred): fn_8040BCD4 passes the
 * alias it reads its results through (wave 56 note at the top of the file). */
inline float DeterminantRow0(const Mtx34f *r, const Mtx34f *m) {
    return M(r, 0, 0) * (M(m, 1, 1) * M(m, 2, 2) - M(m, 1, 2) * M(m, 2, 1)) + M(r, 0, 1) * (M(m, 1, 2) * M(m, 2, 0) - M(m, 1, 0) * M(m, 2, 2)) + M(r, 0, 2) * (M(m, 1, 0) * M(m, 2, 1) - M(m, 1, 1) * M(m, 2, 0));
}

/* Sets all twelve values, last first (source-only helper, wave 59; plain name). GC/2.7 evaluates an
 * inline's arguments right to left, so with the parameters in reverse order the results are formed
 * in address order, which gives retail's instructions in retail's order; passed as arguments the
 * results take retail's @N count (68). No game setter is known to take its values this way (wave 58
 * note at the top of the file). */
inline void SetValuesReversed(Mtx34f *m, float r23, float r22, float r21, float r20, float r13, float r12,
                              float r11, float r10, float r03, float r02, float r01, float r00) {
    M(m, 0, 0) = r00;
    M(m, 0, 1) = r01;
    M(m, 0, 2) = r02;
    M(m, 0, 3) = r03;
    M(m, 1, 0) = r10;
    M(m, 1, 1) = r11;
    M(m, 1, 2) = r12;
    M(m, 1, 3) = r13;
    M(m, 2, 0) = r20;
    M(m, 2, 1) = r21;
    M(m, 2, 2) = r22;
    M(m, 2, 3) = r23;
}

/* Matching since wave 60 (wave 60 note at the top of the file). Row 0 is read into locals as the
 * translation column is; not the original's code in three places, each equal in effect and kept only
 * for the register numbers it steers:
 * - `#pragma opt_dead_assignments off` round this one function: it keeps r00, r01 and r20 in
 *   variables of their own (r00 was forwarded to its store) and keeps r03's local (below);
 * - the second alias d, read once in each of r21 and r11: that load keeps the argument out of the
 *   optimizer's forwarding, so its value stays in the inline's parameter (the code generator still
 *   merges it with the same load through c, so the instructions do not change);
 * - r03 assigned to a declared local inside its argument: the value then keeps the local's node
 *   (numbered below every other value), where a plain argument stays in the inline's parameter. */
#pragma opt_dead_assignments off
void fn_8040BCD4(Mtx34f *m) {
    const Mtx34f *c = m;
    const Mtx34f *d = m;
    float det = DeterminantRow0(c, m);
    if (det == 0.0f) {
        return;
    }
    float inv = 1.0f / det;
    float a00 = M(c, 0, 0);
    float a01 = M(c, 0, 1);
    float a02 = M(c, 0, 2);
    float a03 = M(c, 0, 3);
    float a13 = M(c, 1, 3);
    float a23 = M(c, 2, 3);
    float r03;
    SetValuesReversed(m,
        inv * -(a00 * M(c, 1, 1) * a23 + a01 * a13 * M(c, 2, 0) + a03 * M(c, 1, 0) * M(c, 2, 1) - a03 * M(c, 1, 1) * M(c, 2, 0) - a01 * M(c, 1, 0) * a23 - a00 * a13 * M(c, 2, 1)),
        inv * (a00 * M(c, 1, 1) - a01 * M(c, 1, 0)),
        inv * -(a00 * M(c, 2, 1) - M(d, 0, 1) * M(c, 2, 0)),
        inv * (M(c, 1, 0) * M(c, 2, 1) - M(c, 1, 1) * M(c, 2, 0)),
        inv * (a00 * M(c, 1, 2) * a23 + a02 * a13 * M(c, 2, 0) + a03 * M(c, 1, 0) * M(c, 2, 2) - a03 * M(c, 1, 2) * M(c, 2, 0) - a02 * M(c, 1, 0) * a23 - a00 * a13 * M(c, 2, 2)),
        inv * -(a00 * M(c, 1, 2) - a02 * M(c, 1, 0)),
        inv * (a00 * M(c, 2, 2) - M(d, 0, 2) * M(c, 2, 0)),
        inv * -(M(c, 1, 0) * M(c, 2, 2) - M(c, 1, 2) * M(c, 2, 0)),
        (r03 = inv * -(a01 * M(c, 1, 2) * a23 + a02 * a13 * M(c, 2, 1) + a03 * M(c, 1, 1) * M(c, 2, 2) - a03 * M(c, 1, 2) * M(c, 2, 1) - a02 * M(c, 1, 1) * a23 - a01 * a13 * M(c, 2, 2))),
        inv * (a01 * M(c, 1, 2) - a02 * M(c, 1, 1)),
        inv * -(a01 * M(c, 2, 2) - a02 * M(c, 2, 1)),
        inv * (M(c, 1, 1) * M(c, 2, 2) - M(c, 1, 2) * M(c, 2, 1)));
}
#pragma opt_dead_assignments reset
#undef m00
#undef m01
#undef m02
#undef m03
#undef m10
#undef m11
#undef m12
#undef m13
#undef m20
#undef m21
#undef m22
#undef m23

UnkMatrixValues_805E0720::UnkMatrixValues_805E0720(const UnkMatrixValues_805E0720 &other) {
    for (int i = 0; i < 12; i++) {
        (&values[0][0])[i] = (&other.values[0][0])[i];
    }
}

void fn_8040BAC4(Mtx34f *m, const Mtx34f *other) {
    UnkMatrixValues_805E0720 t(*static_cast<const UnkMatrixValues_805E0720 *>(m));
    M(m, 0, 0) = t.values[0][0] * M(other, 0, 0) + t.values[0][1] * M(other, 1, 0) + t.values[0][2] * M(other, 2, 0);
    M(m, 0, 1) = t.values[0][0] * M(other, 0, 1) + t.values[0][1] * M(other, 1, 1) + t.values[0][2] * M(other, 2, 1);
    M(m, 0, 2) = t.values[0][0] * M(other, 0, 2) + t.values[0][1] * M(other, 1, 2) + t.values[0][2] * M(other, 2, 2);
    M(m, 0, 3) = t.values[0][0] * M(other, 0, 3) + t.values[0][1] * M(other, 1, 3) + t.values[0][2] * M(other, 2, 3) +
                 t.values[0][3];
    M(m, 1, 0) = t.values[1][0] * M(other, 0, 0) + t.values[1][1] * M(other, 1, 0) + t.values[1][2] * M(other, 2, 0);
    M(m, 1, 1) = t.values[1][0] * M(other, 0, 1) + t.values[1][1] * M(other, 1, 1) + t.values[1][2] * M(other, 2, 1);
    M(m, 1, 2) = t.values[1][0] * M(other, 0, 2) + t.values[1][1] * M(other, 1, 2) + t.values[1][2] * M(other, 2, 2);
    M(m, 1, 3) = t.values[1][0] * M(other, 0, 3) + t.values[1][1] * M(other, 1, 3) + t.values[1][2] * M(other, 2, 3) +
                 t.values[1][3];
    M(m, 2, 0) = t.values[2][0] * M(other, 0, 0) + t.values[2][1] * M(other, 1, 0) + t.values[2][2] * M(other, 2, 0);
    M(m, 2, 1) = t.values[2][0] * M(other, 0, 1) + t.values[2][1] * M(other, 1, 1) + t.values[2][2] * M(other, 2, 1);
    M(m, 2, 2) = t.values[2][0] * M(other, 0, 2) + t.values[2][1] * M(other, 1, 2) + t.values[2][2] * M(other, 2, 2);
    M(m, 2, 3) = t.values[2][0] * M(other, 0, 3) + t.values[2][1] * M(other, 1, 3) + t.values[2][2] * M(other, 2, 3) +
                 t.values[2][3];
}

UnkMatrixValues_805E0720 fn_8040B8FC(const Mtx34f *a, const Mtx34f *b) {
    return UnkMatrixValues_805E0720(
        M(a, 0, 0) * M(b, 0, 0) + M(a, 0, 1) * M(b, 1, 0) + M(a, 0, 2) * M(b, 2, 0),
        M(a, 0, 0) * M(b, 0, 1) + M(a, 0, 1) * M(b, 1, 1) + M(a, 0, 2) * M(b, 2, 1),
        M(a, 0, 0) * M(b, 0, 2) + M(a, 0, 1) * M(b, 1, 2) + M(a, 0, 2) * M(b, 2, 2),
        M(a, 0, 0) * M(b, 0, 3) + M(a, 0, 1) * M(b, 1, 3) + M(a, 0, 2) * M(b, 2, 3) + M(a, 0, 3),
        M(a, 1, 0) * M(b, 0, 0) + M(a, 1, 1) * M(b, 1, 0) + M(a, 1, 2) * M(b, 2, 0),
        M(a, 1, 0) * M(b, 0, 1) + M(a, 1, 1) * M(b, 1, 1) + M(a, 1, 2) * M(b, 2, 1),
        M(a, 1, 0) * M(b, 0, 2) + M(a, 1, 1) * M(b, 1, 2) + M(a, 1, 2) * M(b, 2, 2),
        M(a, 1, 0) * M(b, 0, 3) + M(a, 1, 1) * M(b, 1, 3) + M(a, 1, 2) * M(b, 2, 3) + M(a, 1, 3),
        M(a, 2, 0) * M(b, 0, 0) + M(a, 2, 1) * M(b, 1, 0) + M(a, 2, 2) * M(b, 2, 0),
        M(a, 2, 0) * M(b, 0, 1) + M(a, 2, 1) * M(b, 1, 1) + M(a, 2, 2) * M(b, 2, 1),
        M(a, 2, 0) * M(b, 0, 2) + M(a, 2, 1) * M(b, 1, 2) + M(a, 2, 2) * M(b, 2, 2),
        M(a, 2, 0) * M(b, 0, 3) + M(a, 2, 1) * M(b, 1, 3) + M(a, 2, 2) * M(b, 2, 3) + M(a, 2, 3));
}

void fn_8040B8C0(Mtx34f *m, const UnkQuatf_801B1DD4 *q) {
    fn_8040BAC4(m, &(const Mtx34f &)fn_8040B228(q));
}

void fn_8040B884(Mtx34f *m, float radians) {
    fn_8040BAC4(m, &(const Mtx34f &)fn_8040B1B0(radians));
}

void fn_8040B848(Mtx34f *m, float radians) {
    fn_8040BAC4(m, &(const Mtx34f &)fn_8040B138(radians));
}

void fn_8040B80C(Mtx34f *m, float radians) {
    fn_8040BAC4(m, &(const Mtx34f &)fn_8040B0C0(radians));
}

void fn_8040B790(Mtx34f *m, const Vec3f *scale) {
    M(m, 0, 0) *= scale->x;
    M(m, 0, 1) *= scale->y;
    M(m, 0, 2) *= scale->z;
    M(m, 1, 0) *= scale->x;
    M(m, 1, 1) *= scale->y;
    M(m, 1, 2) *= scale->z;
    M(m, 2, 0) *= scale->x;
    M(m, 2, 1) *= scale->y;
    M(m, 2, 2) *= scale->z;
}

void fn_8040B720(Mtx34f *m, float sx, float sy, float sz) {
    M(m, 0, 0) *= sx;
    M(m, 0, 1) *= sy;
    M(m, 0, 2) *= sz;
    M(m, 1, 0) *= sx;
    M(m, 1, 1) *= sy;
    M(m, 1, 2) *= sz;
    M(m, 2, 0) *= sx;
    M(m, 2, 1) *= sy;
    M(m, 2, 2) *= sz;
}

void fn_8040B6F8(Mtx34f *m) {
    *static_cast<UnkMatrix_80325384 *>(m) = lbl_805E0720;
}

Vec3f fn_8040B67C(const Mtx34f *m, const Vec3f *v) {
    return Vec3f(M(m, 0, 0) * v->x + M(m, 0, 1) * v->y + M(m, 0, 2) * v->z + M(m, 0, 3),
                 M(m, 1, 0) * v->x + M(m, 1, 1) * v->y + M(m, 1, 2) * v->z + M(m, 1, 3),
                 M(m, 2, 0) * v->x + M(m, 2, 1) * v->y + M(m, 2, 2) * v->z + M(m, 2, 3));
}

Vec3f fn_8040B618(const Mtx34f *m, const Vec3f *v) {
    return Vec3f(M(m, 0, 0) * v->x + M(m, 0, 1) * v->y + M(m, 0, 2) * v->z,
                 M(m, 1, 0) * v->x + M(m, 1, 1) * v->y + M(m, 1, 2) * v->z,
                 M(m, 2, 0) * v->x + M(m, 2, 1) * v->y + M(m, 2, 2) * v->z);
}

void fn_8040B59C(Mtx34f *m, const Vec3f *offset) {
    M(m, 0, 3) += M(m, 0, 0) * offset->x + M(m, 0, 1) * offset->y + M(m, 0, 2) * offset->z;
    M(m, 1, 3) += M(m, 1, 0) * offset->x + M(m, 1, 1) * offset->y + M(m, 1, 2) * offset->z;
    M(m, 2, 3) += M(m, 2, 0) * offset->x + M(m, 2, 1) * offset->y + M(m, 2, 2) * offset->z;
}

void fn_8040B52C(Mtx34f *m, float x, float y, float z) {
    M(m, 0, 3) += M(m, 0, 0) * x + M(m, 0, 1) * y + M(m, 0, 2) * z;
    M(m, 1, 3) += M(m, 1, 0) * x + M(m, 1, 1) * y + M(m, 1, 2) * z;
    M(m, 2, 3) += M(m, 2, 0) * x + M(m, 2, 1) * y + M(m, 2, 2) * z;
}

void fn_8040B4D0(Mtx34f *out, const Mtx34f *m) {
    SetValues(out, M(m, 0, 0), M(m, 1, 0), M(m, 2, 0), 0.0f, M(m, 0, 1), M(m, 1, 1), M(m, 2, 1), 0.0f, M(m, 0, 2),
              M(m, 1, 2), M(m, 2, 2), 0.0f);
}

UnkMatrixValues_805E0720 fn_8040B33C(const Vec3f *eye, const Vec3f *up, const Vec3f *target) {
    Fn8040CopyVector3 z(((Vec3fBinaryFn)fn_8040CD74)(eye, target));
    fn_8040CE74(V(z));
    Fn8040CopyVector3 x(((Vec3fBinaryFn)fn_8040CFB8)(up, V(z)));
    fn_8040CE74(V(x));
    Fn8040CopyVector3 y(((Vec3fBinaryFn)fn_8040CFB8)(V(z), V(x)));
    return UnkMatrixValues_805E0720(x.x, x.y, x.z, -fn_8040CF90(eye, V(x)), y.x, y.y, y.z, -fn_8040CF90(eye, V(y)), z.x, z.y,
                                    z.z, -fn_8040CF90(eye, V(z)));
}

UnkMatrixValues_805E0720 fn_8040B228(const UnkQuatf_801B1DD4 *q) {
    float s = 2.0f / fn_8040CA84(q);
    float xs = q->x * s;
    float ys = q->y * s;
    float zs = q->z * s;
    float wx = q->w * xs;
    float wy = q->w * ys;
    float wz = q->w * zs;
    float xx = q->x * xs;
    float xy = q->x * ys;
    float xz = q->x * zs;
    float yy = q->y * ys;
    float yz = q->y * zs;
    float zz = q->z * zs;
    return UnkMatrixValues_805E0720(1.0f - (yy + zz), xy - wz, xz + wy, 0.0f, xy + wz, 1.0f - (xx + zz), yz - wx, 0.0f,
                                    xz - wy, yz + wx, 1.0f - (xx + yy), 0.0f);
}

UnkMatrixValues_805E0720 fn_8040B1B0(float radians) {
    float s;
    float c;
    fn_80031568(&s, &c, radians);
    return UnkMatrixValues_805E0720(1.0f, 0.0f, 0.0f, 0.0f, 0.0f, c, -s, 0.0f, 0.0f, s, c, 0.0f);
}

UnkMatrixValues_805E0720 fn_8040B138(float radians) {
    float s;
    float c;
    fn_80031568(&s, &c, radians);
    return UnkMatrixValues_805E0720(c, 0.0f, s, 0.0f, 0.0f, 1.0f, 0.0f, 0.0f, -s, 0.0f, c, 0.0f);
}

UnkMatrixValues_805E0720 fn_8040B0C0(float radians) {
    float s;
    float c;
    fn_80031568(&s, &c, radians);
    return UnkMatrixValues_805E0720(c, -s, 0.0f, 0.0f, s, c, 0.0f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f);
}

void fn_8040B07C(Mtx34f *m, const Vec3f *scale) {
    SetValues(m, scale->x, 0.0f, 0.0f, 0.0f, 0.0f, scale->y, 0.0f, 0.0f, 0.0f, 0.0f, scale->z, 0.0f);
}

void fn_8040B034(Mtx34f *m, const Vec3f *offset) {
    SetValues(m, 1.0f, 0.0f, 0.0f, offset->x, 0.0f, 1.0f, 0.0f, offset->y, 0.0f, 0.0f, 1.0f, offset->z);
}
