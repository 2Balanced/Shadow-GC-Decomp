/* DevilDoomCtrlUnit_PsychoObject and DevilDoomCtrlUnit_PsychoObjectControl (class names from
 * RTTI): the objects the Devil Doom boss raises with psychokinesis and throws at the player. The
 * control unit raises them once the boss's psycho mode starts (field_0x19C 1): ring capsules first
 * (more while time remains), then the debris kinds the boss's health level asks for, and deals them
 * at random into two rows (DevilDoomVarParam 0x20C and 0x210) that float around the boss. Each
 * frame it spaces the rows out by the objects' widths, and when the boss asks, it sends the first
 * heavy object (kind 2 or more) at the player (state 2) or has the sent ones fly on (state 3).
 * An object bobs at its place in a row (state 1), turns (state 2), flies at the target (state 3),
 * flies on until its time is up (state 4), falls and fades when its row is let go (state 5), and
 * breaks when hit (state 6). File name inferred from the classes; names marked "(name inferred)"
 * and all member names are not original. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first).
 *
 * The unit matches and links since wave 62 (Tick through contrived lines: a scoped pragma, a zero
 * added to first, element.px beside a discarded get(); each commented there, see the wave 62 note
 * below). Until then every function, the data and the function order matched
 * except DevilDoomCtrlUnit_PsychoObjectControl::Tick (20/21 functions), whose code matched but for
 * the register assignment: retail keeps the object count in r31 and this in r30, GC/2.7 the other way
 * round (and the group bases one register lower). About 25 source shapes were tried; in wave 41
 * a copy of this with copy propagation off, the total declared first, and both (130 to 132 rows,
 * probes/Game_DevilDoomCtrlUnitPsychoObject_W41.py); wave 42: a const copy of this (alone, after
 * the total, after the list and the total; with and without the pragma) gives 104 to 132 rows
 * (probes/Game_DevilDoomCtrlUnitPsychoObject_W42.py).
 * Wave 43 (probes/Game_DevilDoomCtrlUnitPsychoObject_W43*.py): `#pragma opt_common_subs off`
 * scoped to Tick halves the rows (130 to 64: the group bases); this and the total stay swapped
 * under it with the total declared first or at the top, a const copy of this, and lifetimes, loop
 * invariants, strength reduction or pointer analysis on top; PushBack's walk spelled without its
 * local changes nothing.
 * Wave 44 (probes/Game_DevilDoomCtrlUnitPsychoObject_W44g5.py), read with the colouring rule of
 * docs/research-notes.md ("How GC/2.7 colours saved registers"): retail's order is the total
 * (r31), this (r30), the first type (r29), then the table's address (r28), so the total was set
 * aside with this (19 or more neighbours) and the address was not a pool base. The owner read
 * through an inline function in one to four of the calls, or in the object's constructor
 * arguments, adds no neighbour here (130 rows, or 64 with common subexpressions off; the
 * constructor arguments cost instructions). With the pass off the rows that are left show what
 * else differs: retail forms the type table's address anew for each group and trades the two
 * registers between groups (the address r28 and the type r29, then r29 and r28), GC/2.7 keeps one
 * address for all three; the groups were probably written with locals of their own. Not solved.
 * Wave 45 (agent t2): the three groups as an inline function (counts, type and total through the
 * group's index and a pointer to the total) give retail's per-group table address with common
 * subexpressions on: with the control (`this`) as its first parameter the code is retail's
 * register-blind, but the registers are the old ones plus the new object and the count swapped
 * (73 differing words against 46 as written); with the owner as the parameter it is kept in a
 * register instead of reloaded. Separate count and first locals per group (46 to 54 words) and
 * `first` declared after the first count (55: the total moves to r30, `this` stays r31) do not put
 * the total ahead of `this`.
 * Wave 50 (agent L9, tools/colsim.py on alloctrace graphs, probes/Game_DevilDoomCtrlUnitPsychoObject_W50L9.py):
 * 130 -> 6 rows. The total needs a lower index than the locals still unpushed in the last
 * colouring passes, so first, count, left and row are declared ahead of it (locals are numbered in
 * reverse declaration order); retail keeps `first` in r29 for group 1 and r28 for groups 2 and 3,
 * so each group has its own first. Left: group 1's first and table address swapped (r28/r29):
 * colsim's only fix is first's node above the address temporary (a back-end temporary), which no
 * declared local reaches; a `types` pointer local is propagated away (also with propagation off),
 * the sums written in the loops reload in the loop, an inline FirstType(), *s_groupTypes, a
 * non-const table and the groups as an inline function (152 rows) do not do it; neither does any
 * single added or removed neighbour (build/t/cs2.py search).
 * Wave 51 (agent M4, probes/Game_DevilDoomCtrlUnitPsychoObject_W51M4.py): colsim's two single fixes
 * are the group-1 table address numbered between first2 and first (a declared local there) or
 * first numbered after the address (a back-end temporary). A `types` local declared between them
 * stays propagated away however it is written (self-assigned, through an inline function that
 * writes its parameter, moved on by `first - first`, with propagation and common subexpressions
 * off: 6 to 57 rows); first as a const or late-declared local is still a declared local (110);
 * with no first variable the loop reloads s_groupTypes[0] (31).
 * Wave 52 (agent G4, probes/Game_DevilDoomCtrlUnitPsychoObject_W52G4.py): first, first2 and first3
 * as webs of one variable (`first = s_groupTypes[1] + first`, in place or not) or first as a
 * second web of count, left, row, first2 or first3 give 10 to 143 rows.
 * Wave 53 (agent G3, probes/Game_DevilDoomCtrlUnitPsychoObject_W53G3.py): first through an inline
 * whose local holds the load (TypeAt(0), TypeOf(s_groupTypes), a by-value parameter written to, an
 * out pointer) becomes that local (v78, still below the table address v92, which is a back-end
 * temporary); chained assignments (`first2 = first = ...`) and the table pointer as a written inline
 * parameter or inline local (propagated away) all stay at 6 rows. colsim on the inline variant asks
 * for the same thing: first numbered after the address, or the address below the inline's local.
 * Wave 54 (agent G2, probes/Game_DevilDoomCtrlUnitPsychoObject_W54G2.py): first left to the
 * optimizer as a loop-invariant load (a `types` pointer to const read in the loop, the first type
 * read in the loop beside a declared first, group 1's loop in an inline taking the table as a
 * pointer to const) is reloaded in the loop or worse (14 to 117 rows). Measured in
 * Game/PlayerShadowMotionHand this wave: an expansion's locals are numbered after the caller's
 * locals and the optimizer's common subexpressions but below every back-end temporary, so no
 * inline local can reach the table address's number either.
 * Wave 55 (agent G2): the .text gap (+3468, also .data +84, .rodata +74, .sdata +24) is the weak
 * copies of the boost templates (shared_ptr/weak_ptr/shared_count/function1), BossCtrlUnit's
 * destructor and the weak vtables/RTTI of BossCtrlUnit, std::exception, boost::bad_weak_ptr and
 * sp_counted_base: every one is already defined by an earlier unit in retail (symbols.txt; the
 * one placeholder is weak_ptr<CharaColliAttack>::expired = fn_80053538, from the linked
 * Game/BulletCannon), so MWLD drops them. Flipped to Matching, main.dol differs in exactly six
 * words, all in this Tick (group 1's first and table address). colsim --only also lists group 1's
 * back-end temporaries (count-table address, level, the loop's load) numbered below the table
 * address, but the count read ahead of first, with or without the total, gives 24 rows
 * (probes/Game_DevilDoomCtrlUnitPsychoObject_W55G2.py).
 * Wave 56 (agent G2, tools/alloctrace.py, probes/Game_DevilDoomCtrlUnitPsychoObject_W56G2.py):
 * retail's push order needs first2 (v46), then the table address (the back-end addi, v91), then
 * first (v47): first must be numbered above the address, or the address between v46 and v47.
 * The address in a named pointer (const s32 *, a u32 base, a struct field, read directly or through
 * an inline) is always propagated away (6 rows, unchanged), and with opt_propagation,
 * opt_dead_assignments, opt_lifetimes and opt_common_subs off around Tick it survives but changes
 * the code (152-155 rows; 43 with propagation off alone). Assigned again at the loop's head
 * (several definitions), the addi becomes back-end temporary v83, hoisted to block 6 (14 rows);
 * `int type = lbl_8050D710[0]` at the loop's head is hoisted by the optimizer as declared local
 * v40 (24 rows) and `first =` inside the loop gives 26. A degree change cannot reorder them
 * either: first has 18 neighbours left at its pass-2 scan and would need 29. Treated as blocked by
 * GC/2.7's numbering. */
/* Wave 57 (agent G2, probes/Game_DevilDoomCtrlUnitPsychoObject_W57G2.py; colsim on the traced
 * graph): moving the three nodes to every index pair, retail's registers come only with
 * first2 < address < first, or with first a back-end temporary made right after the address
 * (between v91 and v97); adding coalesced neighbours fixes it only with 11 on first and 3 or more
 * on the total. The address v91 is the one codegen makes for `first = ...`; the loop's own address
 * (v98/v99, made in the loop and hoisted by the back end) is merged into it, the lower index
 * surviving. A named table pointer is gone even under opt_propagation off (its node is left with
 * no neighbours: the back end's copy propagation). optimization_level 1/2/3 around Tick: 214, 164
 * and 6 rows (with a named pointer 221, 230, 6); a reference to the table, &lbl_8050D710[0],
 * stepping the pointer with *types++, a non-const pointer, first as long, s32 or u32: 6; the
 * three groups as a loop over the group index (not unrolled, also with opt_unroll_loops on): 160. */
/* Wave 58 (agent G2, probes/Game_DevilDoomCtrlUnitPsychoObject_W58G2.py; alloctrace graph
 * replayed with the push passes forced): autowant finds only first (v47) and the group-1 address
 * (v91) wrong. Retail's registers come from one push structure only: v91 pushed in pass 1 and the
 * group-2 hoisted address (v114) in pass 2. v91 gets to pass 1 with one neighbour fewer (v92) or
 * an index above v92, but v114 then needs five more never-pushed neighbours or an index in the
 * front end's band (47..68). A coalesced copy cloned at any existing temporary's point (up to 8)
 * never gives it; a third pass ahead of this and the total gives it with first alone in pass 3
 * (11 more neighbours, 3 on the total), first2 with v114, or first3 with v129. Reordering each
 * group's set-up statements (count before first, the table read after the count, in groups 1, 2,
 * 3 and together): 10, 10, 12, 12, 16, 16 and 33 rows. Still blocked by GC/2.7's numbering. */
/* Wave 59 (agent G2, probes/Game_DevilDoomCtrlUnitPsychoObject_W59G2.py; alloctrace graphs,
 * colsim): v91 is pushed in pass 1 because its pass-0 scan degree is 29 (one of v92, v107, v109
 * too many); v114 needs five more neighbours from v123, v125..v128 and first's v45 (never v129).
 * colsim gives retail's whole map for any such set, but this (v32, scan 28) takes no new coalesced
 * neighbour without dropping to pass 3 (this and the total then swap). Dead assignments kept by
 * opt_dead_assignments off are deleted before the interference graph is built: their nodes have
 * no neighbours and their uses extend nothing; they only reorder the first scheduling pass and
 * force a second one. Under that pragma or opt_propagation off, element.get() keeps its result as
 * one more neighbour of this (43 rows; &*element and operator->() the same); element.px gives 6
 * back but @1514 becomes @1513 (later @N -1), and a for loop for the while gives @N +1 from @837.
 * Dead first, first2, first3, each group's count, the total, row: 7, 8, 6, 7, 8, 6, 6, 6. A dead
 * `left = lbl_8055C970[0][1]` after group 1's count gives group 1 retail's r28/r29 and keeps
 * block 17's order, but the count's addi moves to r4 and left's split web moves others (17).
 * Dead loads or addresses of group 2's table after first3 (to stretch v114 through block 39): 6 to
 * 126, none adds interference. A named `const s32 *types` for group 2 is propagated away unless
 * redefined; set before group 2's count 13/14 (@N -2), after it 6 (redefined after the loop 8,
 * before the count 7), with a save/restore copy in the loop 12 (an extra mr). Count before first
 * in group 1: 24. opt_common_subs off 30 (15 with types), opt_lifetimes off 126. No front-end
 * temporary (nodes 48..79) holds a table address. Still blocked by GC/2.7's numbering. */
/* Wave 60 (agent G2, probes/Game_DevilDoomCtrlUnitPsychoObject_W60G2.py; alloctrace, schedtrace):
 * retail's blocks 17 and 28 are in GC/2.7's first scheduling pass order (the type addi goes ahead of
 * the count addi because it frees the first type's load), so retail had the same neighbours for
 * the group-1 address there. Replayed graph: without the v91-v92 edge retail's map needs five
 * coalesced copies neighbouring the group-2 address v114 (alone, or with the total and first2);
 * 1 to 6 copies cloned over any existing temporary's range (1114 neighbour sets) never fix first
 * and the address on their own. Measured (rows): copies of this read in group 2 (also set again
 * before group 3: two definitions) 6, all gone before allocation; the new object in a local of each
 * loop 6 (graph unchanged); first as *table, through a cast or (&table[1])[-1] 6; no first 31; a
 * group-1 `types` pointer 6, stored back at the loop's end or head 74/83 (an uncoalesced mr),
 * self-assigned, through an identity inline, &types[0] or += 0 there 6, saved and restored in the
 * loop 6 (114 with propagation off); a named copy of the count table (to give the count addi a
 * successor of its own) is removed by the back end's copy propagation before scheduling (6); first
 * as int[1] is split into a register numbered v66 (the front end's band, still below the address;
 * 6), the three bases as int[3] 10, the counts as int[3] 6. Still blocked by GC/2.7's numbering. */
/* Wave 61 (agent G2, probes/Game_DevilDoomCtrlUnitPsychoObject_W61G2.py; alloctrace, colsim,
 * schedsim): colsim over every index pair of first and the group-1 address gives retail's map for
 * the address anywhere in [46.5, 91.5] with first above it and below the count's element address
 * v97, and nothing else (alone: the address just below first, or first in 91.5..96.5); removing
 * one or two of the 40 virtual-register edges of the two, or any one coalesced node, never gives
 * it. Measured (rows): a group-1 `types` pointer set again at group 2, 3 or both 14, 15, 23 (types
 * gets node v47 but each use is reached by one definition and reads the addi), set again at the
 * end of loop 1 74 (the back end hoists the loop's own address as a copy appended to block 17,
 * after types' copy, so the two interfere: two mr), first or types bound to a const reference
 * 176/173 (stack temporaries), volatile first 6, types copied from the address after first's read
 * 6, its address taken in a dead expression 6; a single-definition types under opt_propagation,
 * opt_common_subs, opt_lifetimes or opt_dead_assignments off 43, 22, 126, 43, and under the pairs
 * and the triple without opt_lifetimes 43-57, has no copy in the IR (declared right after first it
 * would be numbered v47, retail's slot). Count before first 24 (group 1 right, 10 values off
 * elsewhere). first, a named GPR local, is never a back-end temporary. Still blocked by GC/2.7's
 * numbering. */
/* Wave 62 (agent G2, probes/Game_DevilDoomCtrlUnitPsychoObject_W62G2.py; alloctrace, colsim,
 * schedsim, a pass tracer): MATCHED (6 rows -> 0) through the contrived lines in Tick. Findings:
 * the coalescer merges two virtual registers only when both are compiler temporaries (index 48..195
 * in Tick: later lifetimes, inline locals, common subexpressions, back-end temporaries), so a
 * declared local's first lifetime never absorbs the address; a types/p copy cycle as later
 * lifetimes (dead initialisers, opt_propagation and opt_dead_assignments off) does put the address
 * below first (39 rows), but its coalesced copy makes the allocator change block 17, which is then
 * scheduled again with retail's registers into another order (schedsim: lis r5 frees addi r28
 * alone, addi r3,r4 also waits for lwz r0,432(r3)); so retail's block 17 has no allocator change,
 * the address is the addi's own temporary, and first must be a back-end temporary made after it.
 * That is what `first = lbl_8050D710[0] + zero` gives under opt_propagation off (the front end
 * leaves the zero, the back end folds it and copy propagation drops first's copy); identities the
 * front end folds itself (>> 0, / 1, & -1, | 0) give 6. element.px (needed under the pragma, wave
 * 59) with a discarded get() keeps the unit's @N numbering; element.px alone takes one @N (@1514
 * -> @1513 and the seven later ones -1), so the discarded get() stays. */
#include <boost/function.hpp>

#include "Effect/System/EffectElement.h"
#include "Game/BossCtrlUnit.h"
#include "Game/CharCommand.h"
#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/CharaColliAttack.h"
#include "Game/DevilDoomCtrlUnit.h"
#include "Game/EffectPJSLauncher.h"
#include "Game/EnemyCharInfo.h"
#include "Game/GadgetDebris.h"
#include "Game/WeaponBullet.h"
#include "Game/MathTypes.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

namespace std {
float sin(float x);
} // namespace std

using Effect::System::EffectElement;
using Effect::System::EffectLaunchInfo;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;
using SonicteamUSA::System::CharaColli::CharaColliBase;

/* The RenderWare types used here, declared locally (layouts as in rw/rwcore.h, reduced to the
 * members used; as in HeavyDog0410CtrlUnit.cpp). */
extern "C" {
typedef struct RwV3d {
    float x;
    float y;
    float z;
} RwV3d;

typedef struct RwMatrix {
    RwV3d right;
    u32 flags;
    RwV3d up;
    u32 pad1;
    RwV3d at;
    u32 pad2;
    RwV3d pos;
    u32 pad3;
} RwMatrix;

typedef struct RwObject {
    u8 type;
    u8 subKind;
    u8 flags;
    u8 privateFlags;
    void *parent;
} RwObject;

typedef struct RwFrame {
    /* 0x00 */ RwObject object;
    /* 0x08 */ u8 inDirtyListLink[0x8];
    /* 0x10 */ RwMatrix modelling;
} RwFrame;

typedef struct RpClump {
    /* 0x00 */ RwObject object; /* the parent is the clump's frame */
} RpClump;
}

/* Target (class name from RTTI): a point characters aim at (as in ArkCannon.cpp). */
class Target {
  public:
    /* Moves the target to position (name inferred). */
    void fn_800CCE38(const Vec3f *position);
};

/* The effect manager fn_800A31F0 returns (as in DevilDoomCtrlUnit.cpp); its third virtual
 * function launches effect id from a launch description. */
class UnkEffectManager_800A31F0 {
  public:
    virtual void vf08();
    virtual boost::weak_ptr<EffectElement> LaunchId(s32 id, s32 arg);
    virtual boost::weak_ptr<EffectElement> Launch(boost::shared_ptr<EffectLaunchInfo> info, s32 id);
};

/* The boss's character info, which BossVarParam keeps in a shared_ptr (its px is mapped as
 * m_chara). */
inline const boost::shared_ptr<EnemyCharInfo> &BossCharInfo(BossVarParam *param) {
    return *reinterpret_cast<const boost::shared_ptr<EnemyCharInfo> *>(&param->m_chara);
}

/* The game state (struct name unknown; see DevilDoomCtrlUnit.cpp): the frame time at 0x24. */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x24];
    /* 0x024 */ float m_dt;
};
extern UnkGameState_8057D6A0 lbl_8057D6A0;

/* The frame time the effects follow (as in DevilDoomCtrlUnit.cpp). */
#define fn_80087F84() ((u32)&lbl_8057D6A0.m_dt)

/* The world of each stage area (layout as in DevilDoomCtrlUnit.cpp). */
struct UnkWorldEntry_8051D208 {
    /* 0x00 */ u8 field_0x0[0x10];
    /* 0x10 */ void *m_world;
    /* 0x14 */ u8 field_0x14[0x18 - 0x14];
};
extern UnkWorldEntry_8051D208 lbl_8051D208[];

/* The save data (see EggLastMech.cpp): the record at 0x70C keeps the score. */
struct UnkObject_80079808 {
    /* 0x000 */ u8 field_0x0[0x70C];
    /* 0x70C */ u8 m_score[1];
};

/* A colour fade applied to a clump's materials (class name unknown; constructor 0x80027D5C, size
 * from its allocation): the alpha at 0xC, a mode at 0x24. */
struct UnkClumpFade_80027D5C {
    /* 0x00 */ float m_color[4];
    /* 0x10 */ u8 field_0x10[0x24 - 0x10];
    /* 0x24 */ u8 m_mode;
    /* 0x25 */ u8 field_0x25[0x2C - 0x25];

    /* Sets the alpha (name inferred). */
    void SetAlpha(float alpha) {
        m_color[3] = alpha;
    }
};
SIZE_ASSERT(UnkClumpFade_80027D5C, 0x2C);

class UnkCharaList_80074194;

/* The player's character id (see Helicopter.cpp) and the null owner of colliders. */
extern s32 lbl_805EE588;
extern boost::shared_ptr<CharInfo> lbl_805EE698;
extern const float lbl_805FAD38; /* pi */

extern "C" {
/* Effects (see DevilDoomCtrlUnit.cpp and GoalRing.cpp). */
UnkEffectManager_800A31F0 *fn_800A31F0(void);
void fn_800A4210(boost::shared_ptr<EffectElement> *effect);
void fn_80425E4C(EffectElement *effect, const Vec3f *position);
boost::weak_ptr<EffectElement> fn_801D2B38(int arg0, const Vec3f *position,
                                           const Vec3f *rotation, int number, const float *time);

/* RenderWare clumps and frames (see DevilDoomCtrlUnit.cpp). */
void *fn_8046256C(RpClump *clump);
void fn_804623EC(void *world, RpClump *clump);
void fn_804622FC(void *world, RpClump *clump);
RpClump *fn_80457090(void *data);
void fn_80457468(RpClump *clump);
void *fn_80169364(RpClump *clump);
int fn_80169350(void *frame);
void fn_8003A840(int area);
void fn_8047EBA0(RwMatrix *matrix);
RwFrame *fn_8048722C(RwFrame *frame);

/* The clump fade (behaviour inferred). */
UnkClumpFade_80027D5C *fn_80027D5C(UnkClumpFade_80027D5C *fade);
void fn_80038198(RpClump *clump, UnkClumpFade_80027D5C *fade);

/* The resource loader (see DevilDoomCtrlUnit.cpp). */
void *fn_800122D4(void);
void *fn_8001277C(void *loader, s32 slot, int arg2);

/* Sounds (see DevilDoomCtrlUnit.cpp). */
void *fn_80053164(void);
void fn_801D54F4(void *manager, u16 id, const void *source, int arg3, int arg4);
void fn_801D53C4(void *manager, int id, const Vec3f *position, void *source, int arg4,
                 int arg5, int arg6);

/* The score (see EggLastMech.cpp), the player and the item command (Player::GetItemCommand's
 * constructor, 0x8015F760). */
UnkObject_80079808 *fn_80079808(void);
void fn_8016F0CC(void *score, int arg1, int points);
UnkCharaList_80074194 *fn_80074194(void);
boost::weak_ptr<CharInfo> fn_800A8B74(UnkCharaList_80074194 *manager, int id);
CharCommand *fn_8015F760(void *command, int arg0, int item, u8 arg2, int arg3);

/* Colliders and targets (see DevilDoomCtrlUnit.cpp and BalloonGenerator.cpp). */
void *fn_80021B08(void);
boost::shared_ptr<CharaColliBase> fn_800C86A8(void *manager, void *data, const Vec3f *position,
                                              const Vec3f *rotation, int arg4, int arg5, int arg6,
                                              const boost::weak_ptr<CharInfo> &owner);
boost::weak_ptr<CharaColliAttack> fn_800C4374(void *manager, boost::shared_ptr<CharaColliBase> collider);
boost::weak_ptr<CharaColliAttack> fn_800C42D0(void *manager, boost::shared_ptr<CharaColliBase> collider);
boost::shared_ptr<Target> fn_801E72DC(int flags);

/* Math (behaviour inferred). */
float fn_8040EE90(void); /* a random value in [0, 1) */
float fn_8040CF90(const Vec3f *a, const Vec3f *b);
Vec3f fn_8040B67C(const Mtx34f *matrix, const Vec3f *point);
Vec3f fn_800091A4(const Vec3f *vector, float scale);
void fn_8040CE04(Vec3f *vector, const Vec3f *value); /* -= */
void fn_8040CFF8(Vec3f *vector, const Vec3f *value); /* += */
Vec3f fn_8040CDA8(const Vec3f *vector, float scale);
Vec3f fn_8040CEE8(const Vec3f *vector);
Vec3f fn_80093230(const Vec3f *vector, float dt);
}

/* fn_8040CD74 called as returning a - b by value (see ArkCannon.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* Passes a returned vector on by address (as in DevilDoomCtrlUnit.cpp). */
inline const Vec3f &Ref(const Vec3f &vector) {
    return vector;
}

/* A copied vector passed on by address (as in HeavyDog0410CtrlUnit.cpp). */
#define Ptr(vector) ((Vec3f *)&(vector))

/* Degrees to radians (name inferred). */
inline float ToRadian(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

/* The parts of AttackCallbackParam OnHit reads (as in DevilDoomCtrlUnit.cpp). */
struct DevilDoomAttackParam {
    /* 0x00 */ boost::weak_ptr<CharaColliAttack> m_attacker;
    /* 0x08 */ u8 field_0x8[0x18 - 0x8];
    /* 0x18 */ Vec3f m_position;
    /* 0x24 */ u8 field_0x24[0x34 - 0x24];
    /* 0x34 */ Vec3f m_offset;
    /* 0x40 */ u8 field_0x40[0x50 - 0x40];
    /* 0x50 */ float m_damage;
    /* 0x54 */ s32 m_result;
};

#define Param(param) (*(DevilDoomAttackParam *)&(param))

/* Puts clump in world (name inferred; as in DevilDoomCtrlUnit.cpp). */
inline void SetClumpWorld(RpClump *clump, void *world) {
    void *current = fn_8046256C(clump);
    if (current != world) {
        if (current != 0) {
            fn_804623EC(current, clump);
        }
        fn_804622FC(world, clump);
    }
}

/* The place of a psycho object in its row (struct name inferred): the rows are doubly linked
 * lists of these. */
struct UnkPsychoObjectNode_80323BDC {
    /* 0x00 */ float m_angle; /* around the boss */
    /* 0x04 */ s32 m_type;    /* the index in s_objects */
    /* 0x08 */ s32 m_state;
    /* 0x0C */ UnkPsychoObjectNode_80323BDC *m_next;
    /* 0x10 */ UnkPsychoObjectNode_80323BDC *m_prev;
};

/* The two rows the boss keeps, DevilDoomVarParam 0x20C and 0x210 (mapped there as two words; struct
 * and member names inferred). PsychoRow is a macro: an inline function here would keep Unlink,
 * which uses it, from being inlined. */
struct DevilDoomPsychoRows {
    /* 0x000 */ u8 field_0x0[0x20C];
    /* 0x20C */ UnkPsychoObjectNode_80323BDC *m_rows[2];
};
#define PsychoRow(param, index) (reinterpret_cast<DevilDoomPsychoRows *>(param)->m_rows[index])

/* Appends node to the list at head (name inferred). */
inline void PushBack(UnkPsychoObjectNode_80323BDC **head, UnkPsychoObjectNode_80323BDC *node) {
    if (*head == 0) {
        *head = node;
        node->m_prev = 0;
        node->m_next = 0;
    } else {
        UnkPsychoObjectNode_80323BDC *tail;
        for (tail = *head; tail->m_next != 0; tail = tail->m_next) {
        }
        tail->m_next = node;
        node->m_prev = tail;
        node->m_next = 0;
    }
}

/* A kind of psycho object (struct name inferred): kind 0 is a ring capsule, 1 light debris,
 * 2 and 3 heavy debris; the models, collision and debris are resource slot 0x16 entries. */
struct PsychoObjectInfo {
    /* 0x00 */ s32 m_kind;
    /* 0x04 */ s32 m_models[2];
    /* 0x0C */ s32 m_debris;
    /* 0x10 */ s32 m_collision;
    /* 0x14 */ s32 field_0x14;
    /* 0x18 */ float m_health;
    /* 0x1C */ s32 m_score;
    /* 0x20 */ s32 m_item;
    /* 0x24 */ s32 field_0x24;
    /* 0x28 */ s32 m_effect;
    /* 0x2C */ s32 m_sound;
};

/* The types each group of objects is drawn from: the first type, then the number of types of
 * each of the three debris groups (name inferred). */
// lbl_8050D710: group types
static const s32 lbl_8050D710[4] = {1, 8, 3, 2};

/* The number of objects of each group per health level (name inferred). */
// lbl_8055C970: group counts
static s32 lbl_8055C970[4][4] = {
    {0, 5, 10, 20},
    {0, 5, 10, 10},
    {0, 5, 15, 5},
    {0, 5, 10, 5},
};

/* The width each kind takes in a row, in degrees (name inferred). */
// lbl_8055C9B0: widths
static float lbl_8055C9B0[4] = {5.0f, 5.0f, 10.0f, 40.0f};

// lbl_8055C9C0: objects
static PsychoObjectInfo lbl_8055C9C0[14] = {
    {0, {0x16, 0x18}, -1, 0x15, 0x17, 1.0f, 0, 0x14, -1, -1, -1},
    {1, {0x32, -1}, 0x33, 0x31, -1, 1.0f, 500, 0, -1, 0x47, -1},
    {1, {0x35, -1}, 0x36, 0x34, -1, 1.0f, 500, 0, -1, 0x47, -1},
    {1, {0x38, -1}, 0x39, 0x37, -1, 1.0f, 500, 0, -1, 0x47, -1},
    {1, {0x1A, -1}, 0x1B, 0x19, -1, 1.0f, 500, 0, -1, 0x17, 0x813A},
    {1, {0x23, -1}, 0x24, 0x22, -1, 1.0f, 500, 0, -1, 0x44, 0x813B},
    {1, {0x29, -1}, 0x2A, 0x28, -1, 1.0f, 500, 0, -1, 0x3B, 0x8138},
    {1, {0x3B, -1}, 0x3C, 0x3A, -1, 1.0f, 500, 0, -1, 0x4A, 0x813C},
    {1, {0x3E, -1}, 0x3F, 0x3D, -1, 1.0f, 500, 0, -1, 0x1A, 0x813B},
    {2, {0x20, -1}, 0x21, 0x1F, -1, 6.0f, 1000, 0, -1, 0x41, 0x8138},
    {2, {0x26, -1}, 0x27, 0x25, -1, 6.0f, 1000, 0, -1, 0x2C, 0x8139},
    {2, {0x2C, -1}, 0x2D, 0x2B, -1, 6.0f, 1000, 0, -1, 0x3E, 0x8138},
    {3, {0x1D, -1}, 0x1E, 0x1C, -1, 12.0f, 2000, 0, -1, 0x2F, 0x8138},
    {3, {0x2F, -1}, 0x30, 0x2E, -1, 12.0f, 2000, 0, -1, 0x33, 0x8138},
};

class DevilDoomCtrlUnit_PsychoObject : public DevilDoomCtrlUnit, public AttackCallbackContainer {
  public:
    DevilDoomCtrlUnit_PsychoObject(DevilDoomVarParam *param, UnkPsychoObjectNode_80323BDC **list, int type);
    virtual ~DevilDoomCtrlUnit_PsychoObject();
    virtual int Tick(float dt);
    virtual void OnHit(AttackCallbackParam &param);
    virtual void vf_0x10(AttackCallbackParam &param);

    /* Names inferred. */
    void fn_80322A70(float dt);
    void fn_80322B0C(float dt);
    Fn8040CopyVector3 fn_80322BCC();

    /* Takes the object out of its row (name inferred). */
    void Unlink() {
        if (m_node.m_prev != 0) {
            m_node.m_prev->m_next = m_node.m_next;
        }
        if (m_node.m_next != 0) {
            m_node.m_next->m_prev = m_node.m_prev;
        }
        if (PsychoRow(m_owner, 0) == &m_node) {
            PsychoRow(m_owner, 0) = m_node.m_next;
        }
        if (PsychoRow(m_owner, 1) == &m_node) {
            PsychoRow(m_owner, 1) = m_node.m_next;
        }
        m_node.m_prev = 0;
        m_node.m_next = 0;
    }

    /* The random value between low and high (name inferred). */
    static float Random(const float &low, const float &high) {
        return low + (high - low) * fn_8040EE90();
    }

    /* 0x10 */ UnkPsychoObjectNode_80323BDC m_node;
    /* 0x24 */ u32 field_0x24;
    /* 0x28 */ float m_health;
    /* 0x2C */ float m_height;    /* above the boss */
    /* 0x30 */ float m_distance;  /* from the boss */
    /* 0x34 */ float m_time;
    /* 0x38 */ float m_phase;     /* of the bobbing */
    /* 0x3C */ float m_amplitude; /* of the bobbing */
    /* 0x40 */ float m_period;    /* of the bobbing */
    /* 0x44 */ float m_holdTime;  /* before a let-go capsule falls */
    /* 0x48 */ Vec3f m_position;
    /* 0x54 */ Vec3f m_rotation;
    /* 0x60 */ Vec3f m_velocity;
    /* 0x6C */ Vec3f m_spin;
    /* 0x78 */ Vec3f m_spinAccel;
    /* 0x84 */ u8 m_passed; /* has passed the player */
    /* 0x88 */ RpClump *m_clumps[2];
    /* 0x90 */ RwFrame *m_frames[2];
    /* 0x98 */ boost::weak_ptr<EffectElement> m_effect;
    /* 0xA0 */ float m_alpha;
    /* 0xA4 */ float m_alphaSpeed;
    /* 0xA8 */ UnkClumpFade_80027D5C *m_fade;
    /* 0xAC */ boost::shared_ptr<CharaColliBase> m_collider;
    /* 0xB4 */ boost::shared_ptr<Target> m_target;
};
SIZE_ASSERT(DevilDoomCtrlUnit_PsychoObject, 0xCC);

DevilDoomCtrlUnit_PsychoObjectControl::DevilDoomCtrlUnit_PsychoObjectControl(DevilDoomVarParam *owner)
    : BossCtrlUnit(owner), DevilDoomCtrlUnit(owner) {
    m_kind = 2;
    m_owner->field_0x196 = 0;
    m_owner->field_0x198 = 0;
    m_owner->field_0x197 = 0;
    field_0xC[0] = 0;
}

DevilDoomCtrlUnit_PsychoObjectControl::~DevilDoomCtrlUnit_PsychoObjectControl() {
    for (int i = 0; i < 2; i++) {
        UnkPsychoObjectNode_80323BDC *head = PsychoRow(m_owner, i);
        if (head != 0) {
            for (UnkPsychoObjectNode_80323BDC *node = head; node != 0; node = node->m_next) {
                node->m_state = 5;
            }
        }
    }
}

/* Not the original's code (wave 62): Tick is compiled with copy propagation off, so that the front
 * end leaves the zero added to group 1's first type alone (see `zero` below) and only the back end
 * folds it. The pragma changes nothing else in Tick but element.get()'s result (see there). */
#pragma opt_propagation off
int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {
    if (m_owner->field_0x19C != 1) {
        return true;
    }
    fn_801D53C4(fn_80053164(), 0x8136, 0, this, 2, 0, 3);
    if (!field_0xC[0]) {
        /* Not the original's code (wave 62): `lbl_8050D710[0] + zero` is the first type plus 0, the
         * same value, and the back end's constant propagation folds the add away (no instruction
         * is left). The front end does not substitute the zero under opt_propagation off, so the
         * type's load reaches the back end as a temporary of its own, numbered right after the
         * table's addi, and the copy into first is propagated away: first takes that temporary's
         * number, above the table address, which is then coloured after it (retail's address r28,
         * first r29; as a declared local first is numbered below every back-end temporary). */
        int zero = 0;
        int first;
        int first2;
        int first3;
        int count;
        int left;
        int row;
        UnkPsychoObjectNode_80323BDC *list = 0;
        int total = 0;
        if (m_owner->m_timeRatio > 0.0f) {
            int count = (int)(m_owner->m_settings.field_0x3C * m_owner->m_timeRatio) + 1;
            total = count;
            for (; count != 0; count--) {
                fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(m_owner, &list, 0));
            }
        }
        first = lbl_8050D710[0] + zero;
        count = lbl_8055C970[m_owner->m_healthLevel][1];
        total += count;
        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first + (int)(lbl_8050D710[1] * fn_8040EE90())));
        }
        first2 = first + lbl_8050D710[1];
        count = lbl_8055C970[m_owner->m_healthLevel][2];
        total += count;
        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first2 + (int)(lbl_8050D710[2] * fn_8040EE90())));
        }
        first3 = first2 + lbl_8050D710[2];
        count = lbl_8055C970[m_owner->m_healthLevel][3];
        total += count;
        for (; count != 0; count--) {
            fn_803358D0(m_owner, new DevilDoomCtrlUnit_PsychoObject(
                                     m_owner, &list, first3 + (int)(lbl_8050D710[3] * fn_8040EE90())));
        }
        left = total;
        row = 0;
        for (; left != 0; left--) {
            int index = (int)(left * fn_8040EE90());
            UnkPsychoObjectNode_80323BDC *node = list;
            for (int i = 0; node != 0; node = node->m_next, i++) {
                if (i == index) {
                    break;
                }
            }
            if (node->m_next != 0) {
                node->m_next->m_prev = node->m_prev;
            }
            if (node->m_prev != 0) {
                node->m_prev->m_next = node->m_next;
            }
            if (node == list) {
                list = node->m_next;
            }
            PushBack(&PsychoRow(m_owner, row), node);
            row = 1 - row;
        }
        boost::weak_ptr<EffectElement> effect = fn_800A31F0()->Launch(m_owner->m_effects, 0x34);
        boost::shared_ptr<EffectElement> element = effect.lock();
        if (element) {
            Vec3f position;
            fn_800091EC(&position, &m_owner->m_chara->m_position);
            position.y = 0.5f * (m_owner->m_settings.field_0x44 + m_owner->m_settings.field_0x40);
            /* Not the original's code (wave 62): under opt_propagation off element.get()'s result
             * is kept as a copy, one more neighbour of `this` (this and the total swap registers);
             * element.px is the same pointer without the copy, and the discarded get() (no code)
             * keeps the unit's @N numbering, which the inline's temporary takes one of. */
            (void)element.get();
            fn_80425E4C(element.px, &position);
            element->SetField14(fn_80087F84());
        }
        field_0xC[0] = 1;
    }
    if (PsychoRow(m_owner, 0) == 0 && PsychoRow(m_owner, 1) == 0) {
        return true;
    }
    fn_80324070();
    if (!m_owner->field_0x196) {
        return true;
    }
    int sent = 0;
    if (m_owner->field_0x197) {
        UnkPsychoObjectNode_80323BDC *nodes[2];
        nodes[0] = PsychoRow(m_owner, 0);
        nodes[1] = PsychoRow(m_owner, 1);
        while (nodes[0] != 0 || nodes[1] != 0) {
            for (int i = 0; i < 2; i++) {
                if (nodes[i] != 0) {
                    if (lbl_8055C9C0[nodes[i]->m_type].m_kind >= 2) {
                        sent++;
                        nodes[i]->m_state = 2;
                        if (sent >= 1) {
                            break;
                        }
                    }
                    nodes[i] = nodes[i]->m_next;
                }
            }
            if (sent >= 1) {
                break;
            }
        }
        m_owner->field_0x197 = 0;
    }
    if (m_owner->field_0x198) {
        for (int i = 0; i < 2; i++) {
            for (UnkPsychoObjectNode_80323BDC *node = PsychoRow(m_owner, i); node != 0; node = node->m_next) {
                if (node->m_state == 2) {
                    node->m_state = 3;
                }
            }
        }
        m_owner->field_0x198 = 0;
    }
    return false;
}
#pragma opt_propagation reset

// fn_80324070: update angles
void DevilDoomCtrlUnit_PsychoObjectControl::fn_80324070() {
    UnkPsychoObjectNode_80323BDC *prev;
    UnkPsychoObjectNode_80323BDC *node;
    m_owner->field_0x196 = 0;
    for (int i = 0; i < 2; i++) {
        prev = 0;
        node = PsychoRow(m_owner, i);
        float sign = i != 0 ? -1.0f : 1.0f;
        while (node != 0) {
            float step;
            if (prev == 0) {
                node->m_angle = 0.0f;
                step = 0.5f * ToRadian(lbl_8055C9B0[lbl_8055C9C0[node->m_type].m_kind]);
            } else {
                node->m_angle = prev->m_angle;
                float width = ToRadian(lbl_8055C9B0[lbl_8055C9C0[node->m_type].m_kind]);
                float prevWidth = ToRadian(lbl_8055C9B0[lbl_8055C9C0[prev->m_type].m_kind]);
                step = width + prevWidth;
                step *= 0.5f;
            }
            node->m_angle += sign * step;
            if (lbl_8055C9C0[node->m_type].m_kind >= 2) {
                m_owner->field_0x196 = 1;
            }
            prev = node;
            node = node->m_next;
        }
    }
}

DevilDoomCtrlUnit_PsychoObject::DevilDoomCtrlUnit_PsychoObject(DevilDoomVarParam *param,
                                                               UnkPsychoObjectNode_80323BDC **list, int type)
    : BossCtrlUnit(param), DevilDoomCtrlUnit(param), m_rotation(0.0f, 0.0f, 0.0f) {
    m_kind = 2;
    m_node.m_type = type;
    m_node.m_state = 0;
    m_passed = 0;
    m_height = Random(m_owner->m_settings.field_0x4C, m_owner->m_settings.field_0x50);
    m_distance = Random(m_owner->m_settings.field_0x54, m_owner->m_settings.field_0x58);
    m_health = lbl_8055C9C0[m_node.m_type].m_health;
    m_rotation.x = fn_8040EE90() * ToRadian(360.0f);
    m_rotation.y = fn_8040EE90() * ToRadian(360.0f);
    m_rotation.z = fn_8040EE90() * ToRadian(360.0f);
    m_spin.x = fn_8040EE90() * ToRadian(360.0f);
    m_spin.y = fn_8040EE90() * ToRadian(360.0f);
    m_spin.z = fn_8040EE90() * ToRadian(360.0f);
    fn_800091D0(&m_spin, &Ref(fn_8040CDA8(&Ref(fn_8040CEE8(&m_spin)), ToRadian(m_owner->m_settings.field_0x5C))));
    fn_800091D0(&m_spinAccel, &lbl_805E07A0);
    m_period = m_owner->m_settings.field_0x60;
    m_amplitude = m_owner->m_settings.field_0x64;
    m_time = 0.0f;
    m_phase = m_period * fn_8040EE90();
    m_holdTime = 0.0f;
    if (lbl_8055C9C0[m_node.m_type].m_kind == 0) {
        m_holdTime = m_owner->m_settings.field_0x80;
    }
    if (*list == 0) {
        *list = &m_node;
        m_node.m_prev = 0;
        m_node.m_next = 0;
    } else {
        UnkPsychoObjectNode_80323BDC *tail = *list;
        UnkPsychoObjectNode_80323BDC *next;
        while ((next = tail->m_next) != 0) {
            tail = next;
        }
        tail->m_next = &m_node;
        m_node.m_prev = tail;
        m_node.m_next = 0;
    }
    UnkClumpFade_80027D5C *fade = (UnkClumpFade_80027D5C *)operator new(sizeof(UnkClumpFade_80027D5C));
    if (fade != 0) {
        fade = fn_80027D5C(fade);
    }
    m_fade = fade;
    if (m_fade != 0) {
        m_fade->m_mode = 4;
        m_fade->SetAlpha(m_alpha);
    }
    m_alpha = 0.0f;
    m_alphaSpeed = 1.0f;
    for (int i = 0; i < 2; i++) {
        m_clumps[i] = 0;
        m_frames[i] = 0;
        if (lbl_8055C9C0[m_node.m_type].m_models[i] == -1) {
            break;
        }
        void *data = fn_8001277C(fn_800122D4(), 0x16, lbl_8055C9C0[m_node.m_type].m_models[i]);
        if (data != 0) {
            m_clumps[i] = fn_80457090(data);
        }
        if (m_clumps[i] != 0) {
            int area = fn_80169350(fn_80169364(m_clumps[i]));
            fn_8003A840(area);
            SetClumpWorld(m_clumps[i], lbl_8051D208[area].m_world);
            m_frames[i] = (RwFrame *)m_clumps[i]->object.parent;
            if (m_fade != 0) {
                fn_80038198(m_clumps[i], m_fade);
            }
        }
    }
    m_target = fn_801E72DC(0x800);
}

DevilDoomCtrlUnit_PsychoObject::~DevilDoomCtrlUnit_PsychoObject() {
    Unlink();
    for (int i = 0; i < 2; i++) {
        if (m_clumps[i] != 0) {
            void *world = fn_8046256C(m_clumps[i]);
            if (world != 0) {
                fn_804623EC(world, m_clumps[i]);
            }
            fn_80457468(m_clumps[i]);
            m_clumps[i] = 0;
            m_frames[i] = 0;
        }
    }
    if (m_fade != 0) {
        operator delete(m_fade);
        m_fade = 0;
    }
    boost::shared_ptr<EffectElement> effect(m_effect.lock());
    if (effect) {
        effect->SetField4C(0);
        effect->Stop();
        fn_800A4210(&effect);
    }
    if (m_collider) {
        m_collider.reset();
    }
    if (m_target) {
        m_target.reset();
    }
}

int DevilDoomCtrlUnit_PsychoObject::Tick(float dt) {
    int i;
    m_time += dt;
    m_alpha += dt * m_alphaSpeed;
    if (m_alpha > 1.0f) {
        m_alpha = 1.0f;
    } else if (m_alpha < 0.0f) {
        m_alpha = 0.0f;
    }
    switch (m_node.m_state) {
    case 0: {
        fn_800091D0(&m_position, Ptr(fn_80322BCC()));
        m_position.y = Random(m_owner->m_settings.field_0x40, m_owner->m_settings.field_0x44);
        void *data = fn_8001277C(fn_800122D4(), 0x16, lbl_8055C9C0[m_node.m_type].m_collision);
        if (data != 0) {
            void *manager = fn_80021B08();
            m_collider = fn_800C86A8(manager, data, &m_position, &m_rotation, 0, 4, 0, lbl_805EE698);
            if (m_collider) {
                m_collider->SetField2C(1);
                boost::weak_ptr<CharaColliAttack> attack = fn_800C4374(manager, m_collider);
                boost::shared_ptr<CharaColliAttack> collision(attack.lock());
                if (collision) {
                    collision->m_power = 1.0f;
                    collision->m_kind = 4;
                    collision->m_flags = 0x40;
                    collision->field_0x54 = 0;
                    collision->m_hitCallback = fn_80335FFC();
                    *reinterpret_cast<u32 *>(collision->field_0x3C) = 4;
                    collision->field_0x55 = 1;
                    collision->m_attackCallback = fn_80335A80();
                }
            }
        }
        fn_800091D0(&m_velocity, &lbl_805E07A0);
        m_velocity.y = m_owner->m_settings.field_0x48 * fn_8040EE90();
        m_node.m_state = 1;
        break;
    }
    case 1:
        fn_80322B0C(dt);
        break;
    case 2:
        if (fn_8040CF50(&m_spinAccel) < 0.0001) {
            fn_800091D0(&m_spinAccel,
                        &Ref(fn_8040CDA8(&Ref(fn_8040CEE8(&m_spin)), ToRadian(m_owner->m_settings.field_0x70))));
        }
        fn_8040CFF8(&m_spin, &Ref(fn_80093230(&m_spinAccel, dt)));
        fn_800091D0(&m_velocity, &lbl_805E07A0);
        break;
    case 3: {
        fn_800091D0(&m_velocity, &Ref(((VectorSubtractFn)fn_8040CD74)(&m_owner->m_target, &m_position)));
        float speed = m_owner->m_settings.field_0x74;
        fn_800091D0(&m_velocity, &Ref(fn_8040CDA8(&Ref(fn_8040CEE8(&m_velocity)), speed)));
        boost::shared_ptr<CharaColliAttack> collision = fn_800C42D0(fn_80021B08(), m_collider).lock();
        if (collision) {
            collision->field_0x54 = 1;
        }
    }
        Unlink();
        m_node.m_state = 4;
        m_time = 0.0f;
        break;
    case 4:
        if (!m_passed) {
            Vec3f offset;
            fn_800091EC(&offset,
                        &Ref(((VectorSubtractFn)fn_8040CD74)(&m_owner->m_playerPosition, &m_position)));
            if (fn_8040CF90(&offset, &m_velocity) < 0.0f) {
                float range;
                if (lbl_8055C9C0[m_node.m_type].m_kind == 3) {
                    range = 250.0f;
                } else {
                    range = 100.0f;
                }
                if (fn_8040CF50(&offset) < range) {
                    fn_801D54F4(fn_80053164(), 0x8137, &m_position, 0, 1);
                }
                m_passed = 1;
            }
        }
        if (m_time > m_owner->m_settings.field_0x78) {
            return true;
        }
        break;
    case 5:
        m_holdTime -= dt;
        if (m_holdTime > 0.0f) {
            fn_80322B0C(dt);
            break;
        }
        Unlink();
        fn_80322A70(dt);
        if (m_position.y < m_owner->m_settings.field_0x44) {
            m_alphaSpeed = -1.0f;
        }
        if (m_alpha <= 0.0f) {
            return true;
        }
        break;
    case 6: {
        if (lbl_8055C9C0[m_node.m_type].m_debris != -1) {
            void *data = fn_8001277C(fn_800122D4(), 0x16, lbl_8055C9C0[m_node.m_type].m_debris);
            if (data != 0) {
                UnkDebrisParam_8015F0B8 debris(BossCharInfo(m_owner), 0);
                fn_800091D0(reinterpret_cast<Vec3f *>(&debris.field_0x0[0x4]), &m_position);
                reinterpret_cast<Vec3f *>(&debris.field_0x0[0x10])->x = m_rotation.x;
                reinterpret_cast<Vec3f *>(&debris.field_0x0[0x10])->y = m_rotation.y;
                reinterpret_cast<Vec3f *>(&debris.field_0x0[0x10])->z = m_rotation.z;
                debris.scale = 1.3f;
                debris.model = (s32)data;
                debris.field_0x4C = 0x96;
                fn_8015D93C(&debris);
            }
        }
        if (lbl_8055C9C0[m_node.m_type].m_kind == 0) {
            fn_801D2B38(0, &m_position, &m_rotation, 0xA9, &lbl_8057D6A0.m_dt);
            fn_801D54F4(fn_80053164(), 0x813D, &m_position, 0, 1);
        } else if (lbl_8055C9C0[m_node.m_type].m_effect != -1) {
            boost::weak_ptr<EffectElement> effect =
                fn_800A31F0()->Launch(m_owner->m_effects, lbl_8055C9C0[m_node.m_type].m_effect);
            boost::shared_ptr<EffectElement> element = effect.lock();
            if (element) {
                fn_80425E4C(element.get(), &m_position);
                element->SetField14(fn_80087F84());
            }
            if (lbl_8055C9C0[m_node.m_type].m_sound != -1) {
                fn_801D54F4(fn_80053164(), lbl_8055C9C0[m_node.m_type].m_sound, &m_position, 0, 1);
            }
        }
        for (i = 0; i < 2; i++) {
            if (m_clumps[i] != 0) {
                void *world = fn_8046256C(m_clumps[i]);
                if (world != 0) {
                    fn_804623EC(world, m_clumps[i]);
                }
            }
        }
        return true;
    }
    }
    fn_8040CFF8(&m_position, &Ref(fn_80093230(&m_velocity, dt)));
    m_rotation.x += dt * m_spin.x;
    m_rotation.y += dt * m_spin.y;
    m_rotation.z += dt * m_spin.z;
    Mtx34f matrix;
    fn_8040C148(&matrix, &lbl_805E0720);
    fn_8040B59C(&matrix, &m_position);
    fn_8040B80C(&matrix, m_rotation.z);
    fn_8040B848(&matrix, m_rotation.y);
    fn_8040B884(&matrix, m_rotation.x);
    for (i = 0; i < 2; i++) {
        if (m_frames[i] != 0) {
            RwMatrix *modelling = &m_frames[i]->modelling;
            modelling->right.x = matrix.values[0][0];
            modelling->right.y = matrix.values[1][0];
            modelling->right.z = matrix.values[2][0];
            modelling->up.x = matrix.values[0][1];
            modelling->up.y = matrix.values[1][1];
            modelling->up.z = matrix.values[2][1];
            modelling->at.x = matrix.values[0][2];
            modelling->at.y = matrix.values[1][2];
            modelling->at.z = matrix.values[2][2];
            modelling->pos.x = matrix.values[0][3];
            modelling->pos.y = matrix.values[1][3];
            modelling->pos.z = matrix.values[2][3];
            modelling->pad3 = 0;
            modelling->pad2 = 0;
            modelling->pad1 = 0;
            modelling->flags = 0;
            fn_8047EBA0(modelling);
            fn_8048722C(m_frames[i]);
        }
    }
    if (m_fade != 0) {
        m_fade->m_color[3] = m_alpha;
    }
    if (m_collider) {
        /* Slot 0x3C reads a position from the start of what it is given. */
        m_collider.px->vf_0x3C((CharInfo *)&m_position);
        m_collider.px->vf_0x40(&m_rotation);
    }
    if (m_target) {
        m_target->fn_800CCE38(&m_position);
    }
    return false;
}

void DevilDoomCtrlUnit_PsychoObject::OnHit(AttackCallbackParam &param) {
    boost::weak_ptr<CharaColliAttack> attack(Param(param).m_attacker);
    fn_800091D0(&Param(param).m_offset, &Ref(((VectorSubtractFn)fn_8040CD74)(
                                            &Param(param).m_position, &m_owner->m_chara->m_position)));
    Param(param).m_damage = attack.lock()->m_power;
    m_node.m_state = 6;
}

void DevilDoomCtrlUnit_PsychoObject::vf_0x10(AttackCallbackParam &param) {
    param.m_result = 1;
    m_health -= param.m_damage;
    if (m_health <= 0.0f) {
        fn_8016F0CC(fn_80079808()->m_score, 1, lbl_8055C9C0[m_node.m_type].m_score);
        boost::shared_ptr<CharInfo> player = fn_800A8B74(fn_80074194(), lbl_805EE588).lock();
        if (player) {
            CharCommand *command = (CharCommand *)CharCommand::operator new(0x20);
            if (command != 0) {
                command = fn_8015F760(command, 0, lbl_8055C9C0[m_node.m_type].m_item, 1, 4);
            }
            player->vf_0x10(command);
        }
        m_node.m_state = 6;
    }
}

// fn_80322BCC: get home
Fn8040CopyVector3 DevilDoomCtrlUnit_PsychoObject::fn_80322BCC() {
    Mtx34f matrix;
    Vec3f offset(0.0f, 0.0f, -m_distance);
    fn_8040C148(&matrix, &lbl_805E0720);
    fn_8040B59C(&matrix, &m_owner->m_chara->m_position);
    fn_8040B848(&matrix, m_owner->m_angle + m_node.m_angle);
    fn_800091D0(&offset, &Ref(fn_8040B67C(&matrix, &offset)));
    offset.y += m_height;
    offset.y += m_amplitude * std::sin(2.0f * (lbl_805FAD38 * ((m_time + m_phase) / m_period)));
    return *(Fn8040CopyVector3 *)&offset;
}

// fn_80322B0C: float
void DevilDoomCtrlUnit_PsychoObject::fn_80322B0C(float dt) {
    Vec3f offset;
    fn_800091EC(&offset, &Ref(((VectorSubtractFn)fn_8040CD74)(Ptr(fn_80322BCC()), &m_position)));
    Vec3f acceleration;
    fn_800091EC(&acceleration, &Ref(fn_8040CDA8(&offset, m_owner->m_settings.field_0x68)));
    fn_8040CE04(&acceleration, &Ref(fn_800091A4(&m_velocity, m_owner->m_settings.field_0x6C)));
    fn_8040CFF8(&m_velocity, &Ref(fn_800091A4(&acceleration, dt)));
}

void DevilDoomCtrlUnit_PsychoObject::fn_80322A70(float dt) {
    Vec3f acceleration;
    fn_800091EC(&acceleration, &Vec3f(0.0f, m_owner->m_settings.field_0x7C, 0.0f));
    fn_8040CE04(&acceleration, &Ref(fn_800091A4(&m_velocity, m_owner->m_settings.field_0x6C)));
    fn_8040CFF8(&m_velocity, &Ref(fn_800091A4(&acceleration, dt)));
}
