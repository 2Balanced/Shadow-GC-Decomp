/* Effect::RW3::EffectShimmerRW3 (class name and bases from RTTI): the RenderWare heat-shimmer
 * element. It lays a grid of points over the effect's screen position, moves them with the wave
 * of Effect::System::EffectShimmer and draws a copy of the frame buffer through the moved grid as
 * a triangle strip. The unit also holds the RenderWare manager's screen shimmer, which does the
 * same over the whole screen (no RTTI; Game/EffectFilterRW3.h), and the extern "C" functions the
 * manager and EffectGlobalParamRW3 reach it through. File name from the class; member names are
 * inferred. Definitions are in reverse address order (deferred inlining emits functions
 * last-defined first). Float constants are read through their own addresses, as retail does,
 * with pool_data off; the functions that address the unit's RTTI records through one base
 * register are compiled with it on.
 *
 * Matching: all 21 functions (Draw since wave 61; main.dol OK).
 * - EffectShimmerRW3::Draw (914 instructions, matched in wave 61): GC/2.7 gave the element's 14
 *   floats and the loop counters other registers than retail's (`this` is r28 in retail, r31
 *   here) and scheduled the uv set-up differently. Wave 41: copy propagation, lifetimes, dead assignments,
 *   strength reduction, loop invariants, common subexpressions or scheduling off for the function
 *   do not bring it closer; the declaration-order levers below have not been run over it yet.
 *   Wave 43 (probes/Game_EffectShimmerRW3_W43.py): `this` through a local pointer (merged back,
 *   578 rows as before), with lifetimes off too, and pointer analysis on change nothing.
 *   Wave 49 (agent g2, probes/Game_EffectShimmerRW3_W49.py): retail reaches the RTTI records of
 *   both dynamic_casts through one base register (r19 = EffectSystem's record, +20, +28, +48),
 *   which `#pragma pool_data on` for Draw reproduces (578 to 562 rows; with the near and far
 *   tests as two returns, retail's bgt to the exit, 560), but it renumbers the unit's pooled
 *   constants: the other functions and .data drop below 100%, so it is not applied. The rest is
 *   registers (this r28 in retail, the far plane below the near one, f18/f19) and the order of
 *   the u/v set-up (retail reads parent->width into r20 and y first; GC/2.7 the height first).
 *   The far plane declared first and a local copy of this change nothing.
 *   Wave 50 (agent L9, probes/Game_EffectShimmerRW3_W50L9.py): in this source `#pragma pool_data
 *   on` for Draw renumbers nothing (the object's symbols and the other functions are as with it
 *   off; checked with nm and tools/fnstatus.py), so it is applied, with the two returns (560
 *   rows). Register-blind the function still differs in 135-148 rows: the u/v/z set-up block
 *   (one block of about 150 instructions: conversion stack slots, width in a saved register,
 *   loads of the aggregate templates) and both strip loops are scheduled differently, so this is
 *   not a register-only residue; reading parent->width/height in other orders or directly gives
 *   560-561 rows.
 *   Wave 51 (agent M7): the unit's data was 0% because <cmath> (whose inline sqrtf now carries two
 *   static doubles) put 16 bytes ahead of retail's .rodata; std::sin is declared here instead (as
 *   Game/EffectLocusRW3.cpp does for acos), which makes every function but Draw and .rodata
 *   retail's. Without those statics .rodata's first object is no longer weak, so Draw (pool_data
 *   on) pooled .rodata as well; kShimmerWeakRodataHead restores the .data-only base (the CSD
 *   library's weak-head rule, research-notes wave 44). objdiff counts the 4-byte weak head as a
 *   .rodata shift; the linker drops it. Draw is the unit's only blocker (912 of 914 instructions).
 *   Wave 55 (agent G4, probes/Game_EffectShimmerRW3_W55G4*.py): 560 -> 363 rows, 914 instructions,
 *   10 rows register-blind. The conversion slots gave the order away: retail converts rect.w/rect.h
 *   for screenWidth/screenHeight first (0x40, 0x48), so they are declared right after the
 *   sub-raster call (424 rows, the instruction count right). Case 0 reads the grid point by index
 *   like case 1 (retail reloads m_points for y after the x stores) with the vertex index computed
 *   first and px after the falloff (G4b/G4e); the size is a conditional expression (no copy: it
 *   lives in rect.h's register) and 1/z and the final scale are one variable (f26 for both);
 *   z is computed before screen[] with the depth scale inside its expression (G4c/G4d: the set-up
 *   block is now retail's order). vRange is written in place so the optimizer hoists it (f29).
 *   What is left is the allocation (rows 408-410 and 647-658 follow from it: the pass-1 schedule
 *   there turns on anti edges of retail's registers). GPRs: retail colours camera r31, the quad
 *   point index r30, alpha r29, this r28, raster r27; here `this` is pushed alone in a later pass
 *   (39 neighbours left at the start of pass 1, camera 38) and comes out r31. Floats: a simulated
 *   renumbering (build/t-style colsim replay) gives every saved float retail's register with the
 *   distance kept at its declared local's number (here it is merged into the call-result copy and
 *   coloured first), uRange numbered above the hoisted loads and near/far numbered below case 1's
 *   uEnd/vEnd; declaring the floats ahead of nearPlane (C style) gets sw..limit right (6 of 14
 *   wrong instead of 8, same rows) but nothing found numbers near/far that low. Tried without
 *   gain: one function-scope point index for the quad loop and case 0, alpha as int, at the top
 *   or declared early, the function's pragmas one at a time (propagation off: 333 rows but 16
 *   blind), uEnd/vEnd shared by both cases, uRange in place.
 *   Wave 56 (agent G4, probes/Game_EffectShimmerRW3_W56G4*.py): 363 -> 327 rows, still 10 blind
 *   (the same pass-1 rows). Retail adds the vertex index as row * (count * 2) + col * 2, then i,
 *   then - row (363 -> 360). The row's parity is not a local: retail colours it right after
 *   case 1's locals, as a hoisted temporary, so the column is an if/else on `row % 2` in the
 *   column loop (360 -> 327; a conditional expression is the same, `int column = col; if (row %
 *   2 != 0) ...` gives 364). Retail keeps the quad loop's point index and case 0's grid offset in
 *   r30: one function-scope `index` for both is the same rows and makes them one node, as in
 *   retail, so it is kept (case 1's column through it too: also 327). Left: GPRs (this r31 here,
 *   r28 in retail; camera, alpha, the parity and the case-1 locals one to three registers off)
 *   and the saved floats. A simulated search over the declared GPR locals' numbers (colsim,
 *   alpha and the parity as extra nodes) needs about twenty of them reordered and still leaves
 *   two wrong, so no declaration order alone is predicted to fix the GPRs. uRange written in
 *   place is hoisted as retail implies but costs 20 rows (347); distance stays merged into the
 *   call-result copy as const, register, split from its call, cast, through an inline or with
 *   lifetimes/propagation off (W56G4h); near/far read through the camera where used (W56G4i)
 *   do not number them below case 1's uEnd/vEnd.
 *   Wave 57 (agent G4, probes/Game_EffectShimmerRW3_W57G4*.py; research-notes wave 57, agent G4):
 *   every saved GPR comes out retail's (189 rows, 10 blind) with the loop counters of both cases
 *   declared once at the top (later webs), alpha as int and the raster read through a one-line
 *   static inline; on top of that the floats declared C-style at the top give every saved float
 *   but distance retail's register (202 rows). Not applied: both change the unit's @N count away
 *   from retail's. The helper adds 3 names before Draw's first dynamic_cast, where this source has
 *   retail's count; the later webs add 5 optimizer names where this source already has 16 more
 *   than retail (@635 to @860 here, @662 to @871 in retail). Retail's Draw makes fewer
 *   temporaries than this source; finding which ones (each conversion slot and each optimizer
 *   temporary takes a name) comes before any further register shape.
 *   Wave 58 (agent G4, probes/Game_EffectShimmerRW3_W58G4*.py): 327 -> 170 rows (10 blind) with
 *   retail's count of names in Draw's parse and optimizer gaps (117 and 209 numbers; they were 118
 *   and 225: Draw's first float constant @860 -> @843, retail @871; the 28 between lie ahead of
 *   Draw's casts). Found by tracing GC/2.7's unique-name counter (each name's creator):
 *   Game/EffectRW3.h's RwRenderStateSet/Get and RwIm2DRenderPrimitive inlines cost 14 optimizer
 *   names (the macros below), each `for` makes one label more than a `while` (the quad loop),
 *   writing the v range in place gives the linear-form pass 8 temporaries (vRange is a local, as
 *   uRange), and each variable declared once for both cases adds one name (its case-1 web): the
 *   loop counters, count, vertex and px together make up the rest. The floats are declared C
 *   style at the top in the order that colours closest (W58G4i, 187 -> 170). Left: distance is
 *   still propagated into the call-result copy (a back-end temporary, coloured first: f31 here,
 *   f22 in retail, where it keeps its declared slot between limit and freq), which moves seven
 *   saved floats by one; and raster/index/alpha get r30/r29/r27 (retail r27/r30/r29; alpha is
 *   propagated into its load's temporary). Alpha as int, raster/alpha/index declared at the top
 *   or a local for the manager's fields (W58G4j), the raster without ManagerFields (3 names
 *   fewer) with three more shared variables to give them back (W58G4k, 161-201 rows, the better
 *   ones one instruction long) do not improve on this. Still open in the numbering: retail makes
 *   its unsigned conversion double one name after the second conversion slot (here after the
 *   fourth; the frames are the same) and 3 more names after it.
 *   Wave 59 (agent G4, probes/Game_EffectShimmerRW3_W59G4.py): 170 -> 152 rows (10 blind). The
 *   raster is read through ManagerRaster, a one-line static inline defined ahead of the unit's
 *   functions, and alpha is an int: every saved GPR is now retail's (camera r31, index r30, alpha
 *   r29, this r28, raster r27). Defined there, the helper's 3 @N names fall before the file's first
 *   constant, where this source is 28 names short of retail; on the object (ours minus retail, from
 *   that retail number on): @195 -28 -> -25, @879 -26 -> -23, @939 -31 -> -28, Draw's own gaps
 *   unchanged. Defined just above Draw it gives the same rows but moves only the numbers from @540
 *   on; with alpha u8 233 rows, int alpha without the helper 247. Left: the floats. Traced in
 *   GC/2.7's back end: copy propagation (0x56B690, one round per call; the driver calls it again
 *   after each pass that changed something) never propagates a copy into a named GPR local, but
 *   float locals have no such guard, so `distance = call` (FMR t=f1; FMR distance=t) loses distance
 *   to t unless one of its uses is itself a move (an argument passed as is, a returned value), is
 *   reached by a second definition, or by a path without the copy. Retail reads f22 only in
 *   fmadds, fmuls, fcmpo and fdivs; none of the forms found keeps its node without code (dead
 *   operations on distance under opt_dead_assignments off: 915 instructions; an inline returning
 *   the call, with or without a local, under opt_propagation off: still merged, measured in a test
 *   function). opt_dead_assignments off alone gives 141 rows but puts 3 names into Draw's own parse
 *   gap (retail's count, 117), so it is not applied. uRange and vRange are also numbered
 *   differently (retail f31 and f29, here f29 and f26): in place, or vRange declared first, 161-171
 *   rows.
 *   Wave 60 (agent G4, probes/Game_EffectShimmerRW3_W60G4*.py): 152 -> 98 rows, 914
 *   instructions, 12 blind. distance keeps its declared node (f22, retail's) when the root is a
 *   local of its own copied into distance in both arms (a self-copy `distance = distance` in both
 *   arms keeps it too, but as a later web: 153), and vRange is declared ahead of px. Case 0's
 *   waveX is declared first and scaled in its own statement (2 and 1 rows); case 1's floats are
 *   declared C style at the head of the i loop in the order a colsim hill-climb asks for (py
 *   above fx/fy, falloff above falloffY, amplitude lowest; 24 rows, but alone that order leaves an
 *   `fmr f2,f0` for `amplitude = 0.0f` after `t < 0.0f`). amplitude set to 0 ahead of the sign
 *   test removes it: the compare then reads the constant from amplitude's register, as retail's
 *   lfs f2 / fcmpo f0,f2 (W60G4e amp_second, 109 rows). With `else if`, an initialiser, a named
 *   const zero, or amplitude declared at the case head or at the top, the fmr stays or the floats
 *   move (115-142). 1/z written ahead of the near plane gives the set-up's r7/r8 (98 rows).
 *   Every saved float comes out retail's when uRange's value is also a common subexpression of
 *   one in-place `(u[1] - u[0])` in the quad loop (W60G4b root_vff_cseq) or the result of a
 *   one-line inline (W60G4e inl_span, 92 rows), but those add 2 and 4 @N names inside Draw's own
 *   gaps, where this source has retail's count, so neither is applied: here f31 is the screen[0]
 *   load, uRange f30 and vRange f29.
 *   Left: (a) case 1's grid offset and count swap r4/r5, and the offset's arithmetic is numbered
 *   after the vertex index's (colsim: retail's registers when the offset's temporaries are made
 *   before the vertex index's). With the offset in two statements (W60G4e off2b, 103 rows; 92
 *   with the r7/r8 fix) the order is right but count and offset stay swapped, as count's case-1
 *   web is numbered above every declared local, and the add takes the offset first where retail
 *   adds the column first, so that form cannot be retail's; through `index`, a function-scope
 *   offset shared with case 0, or a helper inline: 109-207 rows. (b) Case 0's v[1] (a front-end
 *   common subexpression of the array element, live from the set-up into both case heads) takes
 *   f1, retail f2, and case 0's fx/fy/falloff/px and the case-1 head follow; colsim puts it right
 *   at index 32-45 (a case block's local) or 220 and above (a back-end temporary made in case 1's
 *   head or later), neither a front-end common subexpression can have. (c) The scheduling rows
 *   that follow from those colours (case 1's 647-659). Wave 60 X2's lever (a variable's later
 *   lifetimes are numbered by where it is first assigned; a dead initialiser counts) reaches
 *   none of these in colsim: case 1's later webs (row, col, i, count, vertex) in any order leave
 *   the offset block as it is, px's case-1 web is the only float one, and with v[1] moved to
 *   its window 37 floats stay wrong, mostly case 0's back-end temporaries. Case 1 through the
 *   shared `index` is forwarded like the one-definition offset (W60G4e x_idx, same code).
 *   Tried without gain in the first round (W60G4c/d): vEnd/uEnd first in case 1's head (138),
 *   case 1's grid offset through `index` (134), waveX at the top (134), uEnd/vEnd through one- or
 *   two-level inlines (136, 200), distance through an identity inline or a division (152, 144
 *   with 915 instructions). @N: the applied forms add no names (Draw's first constant stays
 *   @846). Sections: flipped to Matching in a worktree with a 914-instruction Draw, main.dol has
 *   retail's section layout and differs in 124 words, all inside Draw (0x804342CC-0x80435114):
 *   .data -4 is the next object's alignment padding and .rodata +4 the weak head the linker
 *   drops, so once Draw matches the unit links as it is.
 *   Wave 61 (agent G4, probes/Game_EffectShimmerRW3_W61G4*.py): 98 -> 27 -> 0 rows, matched.
 *   (a) Case 1's grid offset starts at the column and
 *   adds the row's points in a second statement (W61G4b o_col1, 87): built at its statement, ahead
 *   of the vertex index, with the column's copy propagated into the add (column first, as retail).
 *   (b) uRange's value is written in place in the quad loop as well (W60G4b's common
 *   subexpression: every saved float retail's) and its two optimizer names are given back by two
 *   variables no longer shared by both cases (each shared variable's case-1 web takes a name, each
 *   front-end common subexpression one; W61G4c): case 1's px and case 0's point x, a local of its
 *   own (81, then 45). (c) Both cases build the falloff in two statements, its first value
 *   1 - fx*fx right after fx: one web, as retail keeps both in one register (f3 in case 0, f0 in
 *   case 1), and the 1.0f constant is loaded ahead of fy's operands. Case 1 computes px after the
 *   falloff (screen[0] f0, the constant f5) and converts the limit ahead of the phase; case 0
 *   declares its i loop's floats C style (fx above waveY, px and the point's x between waveY and
 *   the falloff). Found with colsim on traced graphs, two nodes merged into one where retail
 *   shares a register (W61G4e/f: 81 -> 53 -> 45 -> 27). @N unchanged from the start: Draw's gaps
 *   117/208 (retail's), first constant @846 (retail @871). That left v[1] (f1 here, f2 in
 *   retail), a front-end common subexpression of the array element live from the set-up into
 *   both case heads: colsim gave every float retail's register when case 0's uEnd and waveX
 *   are numbered above u[1]'s and v[1]'s common subexpressions (waveX above uEnd). (d) Case 0
 *   writes u[0] + u[1], v[0] + v[1] and waveX * scale where they are used (W61G4g g_all3, 0
 *   rows): the optimizer hoists the sums to the case head (in retail's order) and the product to
 *   the column loop, into temporaries numbered above the common subexpressions (waveX's load
 *   alone is not invariant in the i loop, as the vertex stores may alias m_waveX, but the
 *   product of two registers is). @N: Draw's optimizer gap +7 (first constant @846 -> @853,
 *   retail @871): every name from there on is 18 short of retail's number instead of 25; the
 *   file head and the parse gap are as before. Not it (W61G4d/g): uEnd/vEnd in place with
 *   waveX a declared local (84 rows), waveX in place unscaled-load-and-all (287), v as two
 *   scalars (903 instructions), its initialiser as two statements (904), v[1] through a second
 *   pointer (916: reloaded), helper inlines for uEnd/waveX (30). Name moves measured for the
 *   inline route (W61G4a, parse/optimizer names): for -> while (-1, -1), if/else <-> ?: (+-3,
 *   0), a default or an else round a break (+1, +1), a 3-term && as nested ifs (+2, +2), the
 *   span inline (0, +4; +3 at the file head). Sections: .data -4 is the next object's
 *   alignment padding and .rodata +4 the weak head the linker drops (main.dol OK).
 *
 * What matched the other three in wave 39:
 * - The constructor: the loop that gives the strip its depth and colour is an inline function
 *   (InitStrip). A loop inlined from a function starts its strength-reduced byte offset with a
 *   copy of the zeroed counter (mr r3,r9), a loop written in place with li r3,0.
 * - The screen shimmer's Update: the volatile registers of the last loop nest follow the
 *   declaration order of its locals (earlier declaration, lower register; values the compiler
 *   hoists or shares itself come first). The row counter is declared before the vertex pointer,
 *   the point's weight before the column's wave, and the row's parity is not a local: `row % 2`
 *   stays in the column loop and the compiler hoists it.
 * - The screen shimmer's Draw: the same, with every local of the last loop nest declared ahead of
 *   it in retail's order (point, row, vertex, alpha, column counter, column, i, count: the last
 *   two overflow into r29 and r0). The size check reads rect through a pointer (`size->w`), which
 *   is what makes retail reload rect.w for the store, and the quad loop takes `i % 2` after the
 *   x store, not before it. */
#include "Game/EffectFilterRW3.h"
#include "Game/MathConstants.h"

/* RenderWare's render-state and Im2D calls as its non-debug builds define them: macros through
 * the open device's function pointers (rwcore.h's RwRenderStateGetMacro/SetMacro and
 * RwIm2DRenderPrimitiveMacro), not Game/EffectRW3.h's inline stand-ins. The code is the same; each
 * inline expansion costs Draw a label and argument temporaries (14 @N numbers retail does not
 * have before Draw's first float constant). */
#define RwRenderStateSet(state, value) \
    lbl_805F15B4->dOpenDevice.fpRenderStateSet((state), (void *)(value))
#define RwRenderStateGet(state, value) \
    lbl_805F15B4->dOpenDevice.fpRenderStateGet((state), (void *)(value))
#define RwIm2DRenderPrimitive(primType, vertices, count) \
    lbl_805F15B4->dOpenDevice.fpIm2DRenderPrimitive((primType), (vertices), (count))

/* The float overload of <cmath>'s sin, out of line elsewhere in the game (sin__3stdFf); <cmath>
 * itself is not included: its inline sqrtf leaves two static doubles at the start of .rodata. */
namespace std {
float sin(float x);
} // namespace std

/* A weak first .rodata object (as Game/csdAccess.cpp's kCsdWeakRodataHead): with it GC/2.7 gives
 * .rodata no pooled base, so Draw, compiled with pool_data on for its RTTI records, still reads
 * each float constant through its own address. The linker drops it (nothing refers to it). */
__declspec(weak) extern const s32 kShimmerWeakRodataHead = 0;

#pragma pool_data off

using ::Effect::RW3::EffectSystemRW3;
using ::Effect::RW3::EffectManagerRW3;
using ::Effect::System::EffectLaunchInfo;
using ::Effect::System::EffectManager;
using ::Effect::System::UnkEffectDesc_801D0AFC;

/* The manager's raster for Draw through a one-line accessor. Defined here, ahead of the unit's
 * functions, its definition takes the three @N names retail has before the first constant of
 * the file (W59G4); through it the raster keeps a node of its own (r27, as retail). */
static inline RwRaster *ManagerRaster(EffectManagerRW3 *manager) {
    return reinterpret_cast<UnkManagerRW3Fields_804329C4 *>(manager)->m_raster;
}

extern "C" {
/* RenderWare: RwRasterCreate, RwRasterDestroy, RwRasterSubRaster, RwRasterGetOffset,
 * RwCameraBeginUpdate, RwCameraEndUpdate and RwV3dTransformPoints (one point). */
RwRaster *fn_80489E74(s32 width, s32 height, s32 depth, s32 flags);
s32 fn_80489BDC(RwRaster *raster);
RwRaster *fn_80489DC4(RwRaster *subRaster, RwRaster *raster, RwRect *rect);
RwRaster *fn_80489B2C(RwRaster *raster, s16 *x, s16 *y);
RwCamera *fn_804854DC(RwCamera *camera);
RwCamera *fn_804854B4(RwCamera *camera);
RwV3d *fn_80482458(RwV3d *out, const RwV3d *in, const RwMatrix *matrix);
/* Copies the frame buffer into a raster (behaviour inferred). */
void fn_804951B8(RwRaster *raster, s32 arg);
/* Square root. */
float fn_8000FEE4(float x);
}

/* The screen shimmer (size from its creation). */
class UnkScreenShimmer_80436D48 {
  public:
    UnkScreenShimmer_80436D48(EffectManager *manager, const UnkScreenShimmerParams_804370D4 *params);
    ~UnkScreenShimmer_80436D48();
    UnkScreenShimmerParams_804370D4 fn_80436A28() const;
    void SetParams(const UnkScreenShimmerParams_804370D4 &params);
    void SetParams(const UnkScreenShimmerParams_804370D4 *params);
    void Rebuild();
    void fn_804364A0();
    void fn_80436128(float dt);
    void fn_8043597C();

    /* 0x00 */ EffectManager *m_manager;
    /* 0x04 */ RwRaster *m_raster;    /* the frame buffer copy (a sub-raster) */
    /* 0x08 */ RwRaster *m_ownRaster; /* set when the manager had no copy to lend */
    /* 0x0C */ UnkScreenShimmerParams_804370D4 m_params;
    /* 0x44 */ UnkIm2DVertex_804342CC m_quad[4];
    /* 0xA4 */ UnkIm2DVertex_804342CC *m_vertices;
    /* 0xA8 */ RwV3d *m_points;
    /* 0xAC */ float *m_waveY; /* m_y.m_count + 1 */
    /* 0xB0 */ float *m_waveX; /* m_x.m_count + 1 */
    /* 0xB4 */ s32 m_vertexCount;
    /* 0xB8 */ s32 m_pointCount;
    /* 0xBC */ float m_phaseX;
    /* 0xC0 */ float m_phaseY;
    /* 0xC4 */ s32 m_fullWidth;
    /* 0xC8 */ s32 m_fullHeight;
    /* 0xCC */ s32 m_width;
    /* 0xD0 */ s32 m_height;
};
SIZE_ASSERT(UnkScreenShimmer_80436D48, 0xD4);

UnkScreenShimmerParams_804370D4::UnkScreenShimmerParams_804370D4(
    bool enabled, u8 alpha, s32 countX, float amplitudeX, float cycleX, float waveLengthX,
    float startX, float endX, s32 countY, float amplitudeY, float cycleY, float waveLengthY,
    float startY, float endY) {
    m_enabled = enabled;
    m_alpha = alpha;
    m_x.m_count = countX;
    m_x.m_amplitude = amplitudeX;
    m_x.m_cycle = cycleX;
    m_x.m_waveLength = waveLengthX;
    m_x.m_start = startX;
    m_x.m_end = endX;
    m_y.m_count = countY;
    m_y.m_amplitude = amplitudeY;
    m_y.m_cycle = cycleY;
    m_y.m_waveLength = waveLengthY;
    m_y.m_start = startY;
    m_y.m_end = endY;
}

extern "C" void fn_80437088(EffectManager *manager, const UnkScreenShimmerParams_804370D4 *params) {
    ManagerFields(manager)->m_shimmer = new UnkScreenShimmer_80436D48(manager, params);
}

extern "C" void fn_80437044(EffectManager *manager) {
    if (ManagerFields(manager)->m_shimmer != 0) {
        delete ManagerFields(manager)->m_shimmer;
        ManagerFields(manager)->m_shimmer = 0;
    }
}

extern "C" void fn_80437018(EffectManager *manager, float dt) {
    if (ManagerFields(manager)->m_shimmer != 0) {
        ManagerFields(manager)->m_shimmer->fn_80436128(dt);
    }
}

extern "C" void fn_80436FEC(EffectManager *manager) {
    if (ManagerFields(manager)->m_shimmer != 0) {
        ManagerFields(manager)->m_shimmer->fn_8043597C();
    }
}

extern "C" void fn_80436FC0(EffectManager *manager, const UnkScreenShimmerParams_804370D4 &params) {
    if (ManagerFields(manager)->m_shimmer != 0) {
        ManagerFields(manager)->m_shimmer->SetParams(params);
    }
}

extern "C" UnkScreenShimmerParams_804370D4 fn_80436F2C(EffectManager *manager) {
    if (ManagerFields(manager)->m_shimmer != 0) {
        return ManagerFields(manager)->m_shimmer->fn_80436A28();
    }
    UnkScreenShimmerParams_804370D4 params(false, 0xFF, 0, 0.0f, 0.0f, 0.0f, 0.0f, 1.0f, 0, 0.0f,
                                           0.0f, 0.0f, 0.0f, 1.0f);
    return params;
}

UnkScreenShimmer_80436D48::UnkScreenShimmer_80436D48(EffectManager *manager,
                                                     const UnkScreenShimmerParams_804370D4 *params)
    : m_manager(manager), m_params(false, 0xFF, 0, 0.0f, 0.0f, 0.0f, 0.0f, 1.0f, 0, 0.0f, 0.0f,
                                   0.0f, 0.0f, 1.0f) {
    EffectSystemRW3 *system = dynamic_cast<EffectSystemRW3 *>(::Effect::System::fn_8042A5D0());
    if (system == 0) {
        return;
    }
    RwCamera *camera = static_cast<RwCamera *>(system->fn_80028730());
    if (camera == 0) {
        return;
    }
    RwRect rect = {0, 0, camera->frameBuffer->width, camera->frameBuffer->height};
    if (ManagerFields(manager)->m_raster != 0) {
        m_raster = ManagerFields(manager)->m_raster;
        m_ownRaster = 0;
    } else {
        m_raster = m_ownRaster = fn_80489E74(0, 0, 0, 0x505);
        fn_80489DC4(m_raster, fn_80489E74(rect.w, rect.h, 0, 0x505), &rect);
    }
    float z = lbl_805F15B4->dOpenDevice.zBufferNear;
    for (int i = 0; i < 4; i++) {
        m_quad[i].z = z;
        m_quad[i].r = 0xFF;
        m_quad[i].g = 0xFF;
        m_quad[i].b = 0xFF;
        m_quad[i].a = 0xFF;
    }
    m_fullWidth = rect.w;
    m_fullHeight = rect.h;
    m_points = 0;
    m_vertices = 0;
    m_waveY = 0;
    m_waveX = 0;
    if (params != 0) {
        SetParams(params);
    } else {
        m_params.m_enabled = false;
    }
}

UnkScreenShimmer_80436D48::~UnkScreenShimmer_80436D48() {
    if (m_points != 0) {
        delete[] m_points;
        m_points = 0;
    }
    if (m_vertices != 0) {
        delete[] m_vertices;
        m_vertices = 0;
    }
    if (m_waveX != 0) {
        delete[] m_waveX;
        m_waveX = 0;
    }
    if (m_waveY != 0) {
        delete[] m_waveY;
        m_waveY = 0;
    }
    if (m_ownRaster != 0) {
        if (m_ownRaster->parent != m_ownRaster) {
            fn_80489BDC(m_ownRaster->parent);
        }
        fn_80489BDC(m_ownRaster);
        m_ownRaster = 0;
    }
    m_raster = 0;
}

void UnkScreenShimmer_80436D48::SetParams(const UnkScreenShimmerParams_804370D4 *params) {
    if (params != 0) {
        SetParams(*params);
    }
}

void UnkScreenShimmer_80436D48::SetParams(const UnkScreenShimmerParams_804370D4 &params) {
    UnkScreenShimmerParams_804370D4 old = m_params;
    m_params = params;
    if (m_params.m_y.m_count < 1) {
        m_params.m_y.m_count = 1;
    }
    if (m_params.m_x.m_count < 1) {
        m_params.m_x.m_count = 1;
    }
    if (m_params.m_enabled) {
        if (old.m_x.m_count != m_params.m_x.m_count || old.m_y.m_count != m_params.m_y.m_count) {
            Rebuild();
        } else if (old.m_x.m_end != m_params.m_x.m_end ||
                   old.m_x.m_start != m_params.m_x.m_start ||
                   old.m_y.m_end != m_params.m_y.m_end ||
                   old.m_y.m_start != m_params.m_y.m_start) {
            m_height = 0;
            m_width = 0;
        }
    }
}

UnkScreenShimmerParams_804370D4 UnkScreenShimmer_80436D48::fn_80436A28() const {
    return m_params;
}

void UnkScreenShimmer_80436D48::Rebuild() {
    if (m_points != 0) {
        delete[] m_points;
        m_points = 0;
    }
    if (m_vertices != 0) {
        delete[] m_vertices;
        m_vertices = 0;
    }
    if (m_waveX != 0) {
        delete[] m_waveX;
        m_waveX = 0;
    }
    if (m_waveY != 0) {
        delete[] m_waveY;
        m_waveY = 0;
    }
    m_pointCount = (m_params.m_x.m_count + 1) * (m_params.m_y.m_count + 1);
    m_points = new RwV3d[m_pointCount];
    m_vertexCount = (m_params.m_x.m_count + 1) * 2 * m_params.m_y.m_count;
    m_vertices = new UnkIm2DVertex_804342CC[m_vertexCount];
    m_waveX = new float[m_params.m_x.m_count + 1];
    m_waveY = new float[m_params.m_y.m_count + 1];
    if (m_points == 0 || m_vertices == 0 || m_waveX == 0 || m_waveY == 0) {
        if (m_points != 0) {
            delete[] m_points;
            m_points = 0;
        }
        if (m_vertices != 0) {
            delete[] m_vertices;
            m_vertices = 0;
        }
        if (m_waveX != 0) {
            delete[] m_waveX;
            m_waveX = 0;
        }
        if (m_waveY != 0) {
            delete[] m_waveY;
            m_waveY = 0;
        }
    }
    UnkIm2DVertex_804342CC *vertex = m_vertices;
    dynamic_cast<EffectSystemRW3 *>(::Effect::System::fn_8042A5D0())->fn_80028730();
    float z = lbl_805F15B4->dOpenDevice.zBufferNear;
    for (int y = 0; y < m_params.m_y.m_count; y++) {
        for (int x = 0; x < m_params.m_x.m_count + 1; x++) {
            for (int i = 0; i < 2; i++) {
                vertex->z = z;
                vertex->r = 0xFF;
                vertex->g = 0xFF;
                vertex->b = 0xFF;
                vertex->a = 0xFF;
                vertex++;
            }
        }
    }
    m_height = 0;
    m_width = 0;
    m_phaseX = 0.0f;
    m_phaseY = 0.0f;
}

// fn_804364A0: build grid
void UnkScreenShimmer_80436D48::fn_804364A0() {
    float ratioX = (float)m_fullWidth / (float)m_width;
    float rangeX[2] = {(m_params.m_x.m_start - 0.5f) * ratioX + 0.5f,
                       (m_params.m_x.m_end - 0.5f) * ratioX + 0.5f};
    for (int i = 0; i < 2; i++) {
        if (rangeX[i] > 1.0f) {
            rangeX[i] = 1.0f;
        }
        if (rangeX[i] < 0.0f) {
            rangeX[i] = 0.0f;
        }
    }
    float stepX = (float)m_width * (rangeX[1] - rangeX[0]) / (float)m_params.m_x.m_count;
    float startX = rangeX[0] * (float)m_width;
    float ratioY = (float)m_fullHeight / (float)m_height;
    float rangeY[2] = {(m_params.m_y.m_start - 0.5f) * ratioY + 0.5f,
                       (m_params.m_y.m_end - 0.5f) * ratioY + 0.5f};
    for (int i = 0; i < 2; i++) {
        if (rangeY[i] > 1.0f) {
            rangeY[i] = 1.0f;
        }
        if (rangeY[i] < 0.0f) {
            rangeY[i] = 0.0f;
        }
    }
    float stepY = (float)m_height * (rangeY[1] - rangeY[0]) / (float)m_params.m_y.m_count;
    float startY = rangeY[0] * (float)m_height;
    for (int y = 0; y < m_params.m_y.m_count + 1; y++) {
        for (int x = 0; x < m_params.m_x.m_count + 1; x++) {
            RwV3d *point = &m_points[x + y * (m_params.m_x.m_count + 1)];
            point->x = stepX * (float)x + startX;
            point->y = stepY * (float)y + startY;
            if (y == 0 || x == 0 || y == m_params.m_y.m_count || x == m_params.m_x.m_count) {
                point->z = 0.0f;
            } else {
                point->z = 1.0f;
            }
        }
    }
}

void UnkScreenShimmer_80436D48::fn_80436128(float dt) {
    if (!m_params.m_enabled) {
        return;
    }
    if (m_points == 0 || m_vertices == 0 || m_waveX == 0 || m_waveY == 0) {
        Rebuild();
        if (m_points == 0 || m_vertices == 0 || m_waveX == 0 || m_waveY == 0) {
            return;
        }
    }
    if (m_width == 0 || m_height == 0) {
        return;
    }
    m_phaseY += dt;
    m_phaseX += dt;
    while (m_phaseY > m_params.m_y.m_cycle) {
        m_phaseY -= m_params.m_y.m_cycle;
    }
    while (m_phaseX > m_params.m_x.m_cycle) {
        m_phaseX -= m_params.m_x.m_cycle;
    }
    float twoPi = 2.0f * lbl_805FAD38;
    float phaseX = twoPi * m_phaseX / m_params.m_x.m_cycle;
    float freqY = twoPi * (float)m_height / ((float)m_params.m_y.m_count * m_params.m_y.m_waveLength);
    for (int i = 0; i < m_params.m_y.m_count + 1; i++) {
        m_waveY[i] = m_params.m_y.m_amplitude * std::sin((float)i * freqY + phaseX);
    }
    float phaseY = twoPi * m_phaseY / m_params.m_y.m_cycle;
    float freqX = twoPi * (float)m_width / ((float)m_params.m_x.m_count * m_params.m_x.m_waveLength);
    for (int i = 0; i < m_params.m_x.m_count + 1; i++) {
        m_waveX[i] = m_params.m_x.m_amplitude * std::sin((float)i * freqX + phaseY);
    }
    int y;
    UnkIm2DVertex_804342CC *vertex = m_vertices;
    int count = m_params.m_x.m_count + 1;
    for (y = 0; y < m_params.m_y.m_count; y++) {
        for (int x = 0; x < count; x++) {
            int column;
            float weight;
            if (y % 2 != 0) {
                column = m_params.m_x.m_count - x;
            } else {
                column = x;
            }
            float waveX = m_waveX[column];
            for (int i = 0; i < 2; i++) {
                RwV3d *point = &m_points[column + count * (y + i)];
                weight = point->z;
                vertex->x = weight * m_waveY[y + i] + point->x;
                vertex->y = waveX * weight + point->y;
                vertex++;
            }
        }
    }
}

void UnkScreenShimmer_80436D48::fn_8043597C() {
    if (!m_params.m_enabled) {
        return;
    }
    if (m_points == 0 || m_vertices == 0 || m_waveX == 0 || m_waveY == 0) {
        return;
    }
    if (m_raster == 0) {
        return;
    }
    EffectSystemRW3 *system = dynamic_cast<EffectSystemRW3 *>(::Effect::System::fn_8042A5D0());
    if (system == 0) {
        return;
    }
    RwCamera *camera = static_cast<RwCamera *>(system->fn_80028730());
    if (camera == 0) {
        return;
    }
    RwRect rect;
    float u[2];
    float v[2];
    s32 srcBlend;
    s32 destBlend;
    s32 state9;
    s32 vertexAlpha;
    s32 zTest;
    s32 zWrite;
    s32 state14;
    s32 cullMode;
    s16 x;
    s16 y;
    RwRaster *frameBuffer = camera->frameBuffer;
    fn_80489B2C(frameBuffer, &x, &y);
    rect.x = x;
    rect.y = y;
    rect.w = frameBuffer->width;
    rect.h = frameBuffer->height;
    fn_80489DC4(m_raster, m_raster->parent, &rect);
    RwRaster *parent = frameBuffer->parent;
    u32 width = parent->width;
    u32 height = parent->height;
    float u0[2] = {(0.5f + x) / width, (0.5f + (x + rect.w)) / width};
    float v0[2] = {(0.5f + y) / height, (0.5f + (y + rect.h)) / height};
    for (int i = 0; i < 4; i++) {
        int column = i / 2;
        m_quad[i].x = column * rect.w;
        int row = i % 2;
        m_quad[i].y = row * rect.h;
        m_quad[i].u = u0[column];
        m_quad[i].v = v0[row];
    }
    RwRect *size = &rect;
    if (rect.w != m_width || rect.h != m_height) {
        m_width = size->w;
        m_height = size->h;
        fn_804364A0();
        fn_80436128(0.0f);
    }
    float uRange = u0[1] - u0[0];
    float vRange = v0[1] - v0[0];
    RwV3d *point;
    int row;
    UnkIm2DVertex_804342CC *vertex;
    u8 alpha;
    int col;
    int column;
    int i;
    int count;
    vertex = m_vertices;
    alpha = m_params.m_alpha;
    count = m_params.m_x.m_count + 1;
    for (row = 0; row < m_params.m_y.m_count; row++) {
        for (col = 0; col < count; col++) {
            if (row % 2 != 0) {
                column = m_params.m_x.m_count - col;
            } else {
                column = col;
            }
            for (i = 0; i < 2; i++) {
                point = &m_points[column + count * (row + i)];
                vertex->u = uRange * (point->x / m_width) + u0[0];
                vertex->v = vRange * (point->y / m_height) + v0[0];
                vertex->r = 0xFF;
                vertex->g = 0xFF;
                vertex->b = 0xFF;
                vertex->a = alpha;
                vertex++;
            }
        }
    }
    RwRenderStateGet(10, &srcBlend);
    RwRenderStateGet(11, &destBlend);
    RwRenderStateGet(9, &state9);
    RwRenderStateGet(12, &vertexAlpha);
    RwRenderStateGet(6, &zTest);
    RwRenderStateGet(8, &zWrite);
    RwRenderStateGet(14, &state14);
    RwRenderStateGet(20, &cullMode);
    fn_804951B8(m_raster->parent, 0);
    if (fn_804854DC(camera) != 0) {
        RwRenderStateSet(1, m_raster->parent);
        RwRenderStateSet(10, (void *)5);
        RwRenderStateSet(11, (void *)6);
        RwRenderStateSet(12, (void *)1);
        RwRenderStateSet(6, (void *)0);
        RwRenderStateSet(8, (void *)0);
        RwRenderStateSet(14, (void *)0);
        RwRenderStateSet(9, (void *)1);
        RwRenderStateSet(20, (void *)1);
        RwIm2DRenderPrimitive(4, m_vertices, m_vertexCount);
        fn_804854B4(camera);
    }
    if (fn_804854DC(camera) != 0) {
        RwRenderStateSet(10, (void *)srcBlend);
        RwRenderStateSet(11, (void *)destBlend);
        RwRenderStateSet(12, (void *)vertexAlpha);
        RwRenderStateSet(6, (void *)zTest);
        RwRenderStateSet(8, (void *)zWrite);
        RwRenderStateSet(14, (void *)state14);
        RwRenderStateSet(9, (void *)state9);
        RwRenderStateSet(20, (void *)cullMode);
        fn_804854B4(camera);
    }
}

namespace Effect {
namespace RW3 {

/* Gives the strip's vertices their depth and colour. */
inline void InitStrip(EffectShimmerRW3 *self, float z) {
    for (int i = 0; i < self->m_vertexCount; i++) {
        self->m_vertices[i].z = z;
        self->m_vertices[i].r = 0xFF;
        self->m_vertices[i].g = 0xFF;
        self->m_vertices[i].b = 0xFF;
        self->m_vertices[i].a = 0xFF;
    }
}

#pragma pool_data on
EffectShimmerRW3::EffectShimmerRW3(const UnkEffectDesc_801D0AFC *desc, EffectLaunchInfo *info,
                                   EffectManager *manager)
    : EffectShimmer(const_cast<UnkEffectDesc_801D0AFC *>(desc), info, manager) {
    m_vertices = 0;
    m_points = 0;
    m_waveX = 0;
    m_waveY = 0;
    m_size -= sizeof(EffectShimmer);
    m_size += sizeof(EffectShimmerRW3);
    if (!(m_flags & 1)) {
        return;
    }
    EffectSystemRW3 *system = dynamic_cast<EffectSystemRW3 *>(::Effect::System::fn_8042A5D0());
    if (system == 0) {
        return;
    }
    if (system->fn_80028730() == 0) {
        return;
    }
    float z = lbl_805F15B4->dOpenDevice.zBufferNear;
    m_quad[0].z = z;
    m_quad[1].z = z;
    m_quad[2].z = z;
    m_quad[3].z = z;
    m_quad[0].r = 0xFF;
    m_quad[0].g = 0xFF;
    m_quad[0].b = 0xFF;
    m_quad[0].a = 0xFF;
    m_quad[1].r = 0xFF;
    m_quad[1].g = 0xFF;
    m_quad[1].b = 0xFF;
    m_quad[1].a = 0xFF;
    m_quad[2].r = 0xFF;
    m_quad[2].g = 0xFF;
    m_quad[2].b = 0xFF;
    m_quad[2].a = 0xFF;
    m_quad[3].r = 0xFF;
    m_quad[3].g = 0xFF;
    m_quad[3].b = 0xFF;
    m_quad[3].a = 0xFF;
    m_phaseX = m_phaseY = 0.0f;
    m_pointCount = (m_counts[0] + 1) * (m_counts[1] + 1);
    m_points = static_cast<RwV3d *>(system->vf_0x10(m_pointCount * sizeof(RwV3d)));
    if (m_points == 0) {
        m_flags &= ~1;
        return;
    }
    m_size += m_pointCount * sizeof(RwV3d);
    float stepX = field_0x110.x / (float)m_counts[0];
    float stepY = field_0x110.y / (float)m_counts[1];
    for (int y = 0; y < m_counts[1] + 1; y++) {
        for (int x = 0; x < m_counts[0] + 1; x++) {
            RwV3d *point = &m_points[x + y * (m_counts[0] + 1)];
            point->x = stepX * (float)x - 0.5f * field_0x110.x;
            point->y = stepY * (float)y - 0.5f * field_0x110.y;
            point->z = 0.0f;
        }
    }
    m_vertexCount = m_counts[1] * ((m_counts[0] + 1) * 2);
    if (m_counts[1] > 1) {
        m_vertexCount -= m_counts[1] - 1;
    }
    m_vertices = static_cast<UnkIm2DVertex_804342CC *>(
        system->vf_0x10(m_vertexCount * sizeof(UnkIm2DVertex_804342CC)));
    if (m_vertices == 0) {
        m_flags &= ~1;
        return;
    }
    m_size += m_vertexCount * sizeof(UnkIm2DVertex_804342CC);
    InitStrip(this, z);
    switch (*static_cast<const s32 *>(m_params)) {
    case 0:
        m_waveX = static_cast<float *>(system->vf_0x10(m_counts[0] * sizeof(float) + 1));
        if (m_waveX == 0) {
            m_flags &= ~1;
            return;
        }
        m_size += m_counts[0] * sizeof(float) + 1;
        m_waveY = static_cast<float *>(system->vf_0x10(m_counts[1] * sizeof(float) + 1));
        if (m_waveY == 0) {
            m_flags &= ~1;
            return;
        }
        m_size += m_counts[1] * sizeof(float) + 1;
        break;
    }
}

EffectShimmerRW3::~EffectShimmerRW3() {
    EffectSystemRW3 *system = dynamic_cast<EffectSystemRW3 *>(::Effect::System::fn_8042A5D0());
    if (system != 0) {
        if (m_points != 0) {
            system->vf_0x14(m_points);
        }
        if (m_vertices != 0) {
            system->vf_0x14(m_vertices);
        }
        if (m_waveX != 0) {
            system->vf_0x14(m_waveX);
        }
        if (m_waveY != 0) {
            system->vf_0x14(m_waveY);
        }
    }
}

#pragma pool_data off
void EffectShimmerRW3::vf_0x0C(float dt) {
    EffectShimmer::vf_0x0C(dt);
    if (!(m_flags & 1) || (m_flags & 4) || m_points == 0 || m_vertices == 0) {
        return;
    }
    float twoPi = 2.0f * lbl_805FAD38;
    switch (*static_cast<const s32 *>(m_params)) {
    case 0: {
        m_phaseX += dt / 60.0f;
        m_phaseY += dt / 60.0f;
        if (m_cycle.x > 0.0001f) {
            while (m_phaseX > m_cycle.x) {
                m_phaseX -= m_cycle.x;
            }
        }
        if (m_cycle.y > 0.0001f) {
            while (m_phaseY > m_cycle.y) {
                m_phaseY -= m_cycle.y;
            }
        }
        float freqX = twoPi * field_0x110.x / ((float)m_counts[0] * m_waveLength.x);
        float phaseX = twoPi * m_phaseX / m_cycle.x;
        float freqY = twoPi * field_0x110.y / ((float)m_counts[1] * m_waveLength.y);
        float phaseY = twoPi * m_phaseY / m_cycle.y;
        for (int i = 0; i < m_counts[0] + 1; i++) {
            m_waveX[i] = m_amplitude.x * std::sin((float)i * freqX + phaseX);
        }
        for (int i = 0; i < m_counts[1] + 1; i++) {
            m_waveY[i] = m_amplitude.y * std::sin((float)i * freqY + phaseY);
        }
        break;
    }
    case 1:
        m_phaseX += dt / 60.0f;
        if ((s32)field_0x13C == 0 && m_cycle.x > 0.0001f) {
            while (m_phaseX > m_cycle.x) {
                m_phaseX -= m_cycle.x;
            }
        }
        break;
    }
}

#pragma pool_data on
void EffectShimmerRW3::vf_0x10() {
    /* C style: the strip loops' counters, count and the vertex index serve both cases (case 1's
     * uses are later webs; each case declares its own px), the floats are declared in the order
     * that numbers them closest to retail's colouring (case 1's uEnd/vEnd are locals, case 0
     * writes the ends in place; vRange declared first numbers it below every other float, f29
     * as in retail). */
    int row;
    int col;
    int i;
    int count;
    int vertex;
    float vRange;
    float uRange;
    float screenWidth;
    float screenHeight;
    float nearZ;
    float scale;
    float z;
    float twoPi;
    float limit;
    float distance;
    float freq;
    float phase;
    float uEnd;
    float vEnd;
    float farPlane;
    float nearPlane;
    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {
        return;
    }
    EffectSystemRW3 *system = dynamic_cast<EffectSystemRW3 *>(::Effect::System::fn_8042A5D0());
    if (system == 0) {
        return;
    }
    RwCamera *camera = static_cast<RwCamera *>(system->fn_80028730());
    if (camera == 0) {
        return;
    }
    RwRaster *frameBuffer = camera->frameBuffer;
    RwRaster *raster = ManagerRaster(dynamic_cast<EffectManagerRW3 *>(m_manager));
    if (raster == 0) {
        return;
    }
    RwRaster *parent = frameBuffer->parent;
    if (parent == 0) {
        return;
    }
    RwV3d position = {m_lastPosition.x, m_lastPosition.y, m_lastPosition.z};
    fn_80482458(&position, &position, &camera->viewMatrix);
    nearPlane = camera->nearPlane;
    farPlane = camera->farPlane;
    if (position.z < nearPlane) {
        return;
    }
    if (position.z > farPlane) {
        return;
    }
    s16 x;
    s16 y;
    fn_80489B2C(frameBuffer, &x, &y);
    RwRect rect;
    rect.x = x;
    rect.y = y;
    rect.w = frameBuffer->width;
    rect.h = frameBuffer->height;
    fn_80489DC4(raster, raster->parent, &rect);
    screenWidth = rect.w;
    screenHeight = rect.h;
    u32 width = parent->width;
    u32 height = parent->height;
    float u[2] = {(0.5f + x) / width, (0.5f + (x + rect.w)) / width};
    float v[2] = {(0.5f + y) / height, (0.5f + (y + rect.h)) / height};
    /* 1/z ahead of the near plane: the 1.0f constant's address is then made before
     * lbl_805F15B4's, which gives retail's registers for the two (r8 and r7). */
    scale = 1.0f / position.z;
    nearZ = lbl_805F15B4->dOpenDevice.zBufferNear;
    /* The depth range's scale is written inside the expression: as a local of its own, the far/z
     * division moves behind v[1]'s (retail divides far/z right after 1/z). */
    z = farPlane / position.z *
            ((position.z - nearPlane) *
             ((lbl_805F15B4->dOpenDevice.zBufferFar - nearZ) / (farPlane - nearPlane))) +
        nearZ;
    float screen[2] = {scale * (position.x * (float)rect.w), scale * (position.y * (float)rect.h)};
    int size = rect.w > rect.h ? rect.w : rect.h;
    scale *= (float)size;
    uRange = u[1] - u[0];
    vRange = v[1] - v[0];
    int index;
    int q = 0;
    while (q < 4) {
        switch (q) {
        case 0:
            index = 0;
            break;
        case 1:
            index = m_counts[1] * (m_counts[0] + 1);
            break;
        case 2:
            index = m_counts[0];
            break;
        case 3:
            index = m_pointCount - 1;
            break;
        }
        float qx = scale * m_points[index].x + screen[0];
        float qy = scale * m_points[index].y + screen[1];
        if (qx < 0.0f) {
            qx = 0.0f;
        }
        if (qx > screenWidth) {
            qx = screenWidth;
        }
        if (qy < 0.0f) {
            qy = 0.0f;
        }
        if (qy > screenHeight) {
            qy = screenHeight;
        }
        m_quad[q].x = qx;
        m_quad[q].y = qy;
        /* The u range written out here (uRange is the same value): its second occurrence makes
         * u[1] - u[0] a common subexpression, numbered above screen[1]'s, which gives uRange
         * retail's f31 (as a local alone it is numbered among the declared floats, f29). It
         * costs two optimizer names; case 1's own px gives one back, and case 0's point x as a
         * local (not a common subexpression) the other. */
        m_quad[q].u = (u[1] - u[0]) * (qx / rect.w) + u[0];
        m_quad[q].v = vRange * (qy / rect.h) + v[0];
        q++;
    }
    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];
    twoPi = 2.0f * lbl_805FAD38;
    switch (*static_cast<const s32 *>(m_params)) {
    case 0: {
        /* The ends of the u and v ranges and the column's wave times the scale are written where
         * they are used: the optimizer hoists u[0] + u[1] and v[0] + v[1] to the case head and
         * waveX * scale to the column loop, into temporaries numbered above the common
         * subexpressions u[1] and v[1], so they are coloured ahead of v[1] (f1, f2 and f0, as
         * retail). As locals they are numbered below v[1], which then takes f1. */
        float waveX;
        for (row = 0; row < m_counts[1]; row++) {
            for (col = 0; col < m_counts[0] + 1; col++) {
                int column;
                if (row % 2 != 0) {
                    column = m_counts[0] - col;
                } else {
                    column = col;
                }
                waveX = m_waveX[column];
                for (i = 0; i < 2; i++) {
                    if (row != 0 && col == 0 && i == 0) {
                        continue;
                    }
                    /* C style, in the order that numbers them as retail colours them (fx above waveY,
                     * px and the point's x between waveY and the falloff). The point's x is a local:
                     * used twice, it keeps its declared node (as a common subexpression it is numbered
                     * above every local and takes fx's register). */
                    float fx;
                    float waveY;
                    float px;
                    float pointX;
                    float falloff;
                    float fy;
                    float py;
                    count = m_counts[0] + 1;
                    index = column + count * (row + i);
                    vertex = row * (count * 2) + col * 2 + i - row;
                    waveY = m_waveY[row + i];
                    pointX = m_points[index].x;
                    fx = pointX / (0.5f * field_0x110.x);
                    /* The falloff is built in two statements, its first value right after fx: one
                     * web with 1 - fx*fx (retail's f3 for both), and the 1.0f constant is loaded
                     * ahead of the y load. */
                    falloff = 1.0f - fx * fx;
                    fy = m_points[index].y / (0.5f * field_0x110.y);
                    falloff *= 1.0f - fy * fy;
                    px = scale * pointX + screen[0];
                    if (px < 0.0f) {
                        m_vertices[vertex].u = u[0];
                        m_vertices[vertex].x = 0.0f;
                    } else if (px > rect.w) {
                        m_vertices[vertex].u = u[0] + u[1];
                        m_vertices[vertex].x = screenWidth;
                    } else {
                        m_vertices[vertex].u = uRange * (px / rect.w) + u[0];
                        m_vertices[vertex].x = falloff * (waveY * scale) + px;
                    }
                    py = scale * m_points[index].y + screen[1];
                    if (py < 0.0f) {
                        m_vertices[vertex].v = v[0];
                        m_vertices[vertex].y = 0.0f;
                    } else if (py > rect.h) {
                        m_vertices[vertex].v = v[0] + v[1];
                        m_vertices[vertex].y = screenHeight;
                    } else {
                        m_vertices[vertex].v = vRange * (py / rect.h) + v[0];
                        m_vertices[vertex].y = falloff * (waveX * scale) + py;
                    }
                    m_vertices[vertex].z = z;
                    m_vertices[vertex].r = 0xFF;
                    m_vertices[vertex].g = 0xFF;
                    m_vertices[vertex].b = 0xFF;
                    m_vertices[vertex].a = alpha;
                }
            }
        }
        break;
    }
    case 1: {
        /* The limit is converted ahead of the phase: its conversion constant is then loaded
         * before twoPi * m_phaseX is made (retail's f6 and f5). */
        freq = twoPi / m_waveLength.x;
        limit = (s32)field_0x13C;
        phase = twoPi * m_phaseX / m_cycle.x;
        bool ended = true;
        uEnd = u[0] + u[1];
        vEnd = v[0] + v[1];
        for (row = 0; row < m_counts[1]; row++) {
            for (col = 0; col < m_counts[0] + 1; col++) {
                int column;
                if (row % 2 != 0) {
                    column = m_counts[0] - col;
                } else {
                    column = col;
                }
                for (i = 0; i < 2; i++) {
                    if (row != 0 && col == 0 && i == 0) {
                        continue;
                    }
                    /* C style, in the order that numbers them as retail colours them (py above
                     * fx/fy, falloff above falloffY, amplitude lowest). */
                    float px;
                    float root;
                    float py;
                    float fx;
                    float fy;
                    float falloff;
                    float falloffY;
                    float amplitude;
                    count = m_counts[0] + 1;
                    /* The grid offset starts at the column and adds the row's points: with two
                     * definitions it is built at its statement, ahead of the vertex index (one
                     * definition is built where m_points[offset] is first read), and the copy of
                     * the column is propagated into the add, which takes the column first. */
                    int offset = column;
                    offset += count * (row + i);
                    vertex = row * (count * 2) + col * 2 + i - row;
                    /* Not the original's code: the root goes through a local of its own, copied
                     * into distance in both arms. Assigned the call directly, distance is merged
                     * into the call-result copy (copy propagation guards named GPR locals, not
                     * floats) and coloured first (f31); with the copy in both arms distance keeps
                     * its declared node (f22, retail's register) and root takes the same
                     * register, so both copies are deleted as moves to self and the code is
                     * unchanged. */
                    root = fn_8000FEE4(m_points[offset].x * m_points[offset].x +
                                       m_points[offset].y * m_points[offset].y);
                    if ((s32)field_0x13C == 0) {
                        amplitude = m_amplitude.x * std::sin(root * freq + phase);
                        ended = false;
                        distance = root;
                    } else {
                        distance = root;
                        float t = (m_phaseX - distance * m_cycle.x / m_waveLength.x) / m_cycle.x;
                        if (t > limit) {
                            amplitude = 0.0f;
                        } else {
                            /* Set ahead of the sign test, which then reads the 0.0f from
                             * amplitude's register (retail's lfs f2; fcmpo f0,f2). As
                             * `else if (t < 0.0f) { amplitude = 0.0f; ...` the compare loads
                             * the constant into a register of its own and the assignment is
                             * an fmr whenever the two are coloured apart. */
                            amplitude = 0.0f;
                            if (t < 0.0f) {
                                ended = false;
                            } else {
                                amplitude = m_amplitude.x * std::sin(twoPi * t);
                                ended = false;
                            }
                        }
                    }
                    if (distance > 0.0001f) {
                        amplitude /= distance;
                    } else {
                        amplitude = 0.0f;
                    }
                    /* The falloff as in case 0 (its first value right after fx: one web with 1 - fx*fx,
                     * and the 1.0f constant is loaded ahead of fy's operands), px after it: screen[0] is
                     * then loaded after 0.5*h and takes f0, the constant f5, as in retail. */
                    fx = m_points[offset].x / (0.5f * field_0x110.x);
                    falloff = 1.0f - fx * fx;
                    fy = m_points[offset].y / (0.5f * field_0x110.y);
                    falloffY = 1.0f - fy * fy;
                    falloff *= falloffY;
                    px = scale * m_points[offset].x + screen[0];
                    if (px < 0.0f) {
                        m_vertices[vertex].u = u[0];
                        m_vertices[vertex].x = 0.0f;
                    } else if (px > rect.w) {
                        m_vertices[vertex].u = uEnd;
                        m_vertices[vertex].x = screenWidth;
                    } else {
                        m_vertices[vertex].u = uRange * (px / rect.w) + u[0];
                        m_vertices[vertex].x =
                            falloff * (falloffY * (scale * (amplitude * m_points[offset].x))) + px;
                    }
                    py = scale * m_points[offset].y + screen[1];
                    if (py < 0.0f) {
                        m_vertices[vertex].v = v[0];
                        m_vertices[vertex].y = 0.0f;
                    } else if (py > rect.h) {
                        m_vertices[vertex].v = vEnd;
                        m_vertices[vertex].y = screenHeight;
                    } else {
                        m_vertices[vertex].v = vRange * (py / rect.h) + v[0];
                        m_vertices[vertex].y =
                            falloff * (falloffY * (scale * (amplitude * m_points[offset].y))) + py;
                    }
                    m_vertices[vertex].z = z;
                    m_vertices[vertex].r = 0xFF;
                    m_vertices[vertex].g = 0xFF;
                    m_vertices[vertex].b = 0xFF;
                    m_vertices[vertex].a = alpha;
                }
            }
        }
        if (ended) {
            m_flags &= ~1;
            return;
        }
        break;
    }
    }
    fn_804951B8(raster->parent, 0);
    if (fn_804854DC(camera) != 0) {
        RwRenderStateSet(1, raster->parent);
        RwRenderStateSet(10, (void *)5);
        RwRenderStateSet(11, (void *)6);
        RwRenderStateSet(12, (void *)1);
        RwRenderStateSet(6, (void *)1);
        RwRenderStateSet(8, (void *)0);
        RwRenderStateSet(14, (void *)0);
        RwRenderStateSet(9, (void *)1);
        RwIm2DRenderPrimitive(4, m_vertices, m_vertexCount);
        fn_804854B4(camera);
    }
}

} // namespace RW3
} // namespace Effect
