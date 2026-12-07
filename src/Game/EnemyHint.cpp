/* UnkEnemyHint_802FA9C0 (class name inferred; the unit has no RTTI): the one-time hint messages enemies show.
 * GunSoldier keeps an UnkEnemyHint_802FA9C0 and calls Show(index) for situations 0-4; each index shows its
 * hint the first time only. The message ids depend on the stage: a table holds, for each of nine
 * stages, five entries of one or two candidate ids, one of which is picked at random. ShowBossHint
 * shows the hint of a boss stage (used by EggLastMech). File name inferred from the class. Names
 * marked "(name inferred)" are not original. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). The unit's .rodata ends with the orphan RTTI name
 * of boost::detail::sp_counted_base (its vtable and RTTI record are dead-stripped);
 * KeepSpCountedBaseRtti reproduces it. */
#include "Game/EnemyHint.h"
#include "Game/Random.h"
#include "boost/shared_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* The hint manager (class name unknown; see HintRing.cpp). Only the member used here is laid
 * out. */
class UnkHintManager_801FB180 {
  public:
    /* 0x00 */ u8 field_0x0[0x24];
    /* 0x24 */ s32 field_0x24; /* nonzero while a hint is shown (meaning inferred) */
};

/* The out-of-line copy of the inline accessor HintRing.cpp defines (0x80109D64). */
UnkHintManager_801FB180 *fn_80109D64();

extern "C" {
/* Shows message id (behaviour inferred; arg2 unknown). */
void fn_801FAC44(UnkHintManager_801FB180 *manager, s32 id, int arg2);
/* Closes the shown hint (behaviour inferred). */
void fn_801FABE4(UnkHintManager_801FB180 *manager);
/* Hold and release the hint display around a change (behaviour inferred). */
void fn_801FAAA4(UnkHintManager_801FB180 *manager);
void fn_801FAAB4(UnkHintManager_801FB180 *manager);
/* Shows message id of branch (see HintRing.cpp). */
s32 fn_801FAF00(UnkHintManager_801FB180 *manager, s32 id, s32 branch, int arg3, int arg4);
}

/* The game state block in .bss (only the member used here). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0xAC];
    /* 0x0AC */ s32 m_stage; /* (name inferred) */
    /* 0x0B0 */ u8 field_0xB0[0x150 - 0xB0];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;

/* One hint situation: the candidate message ids (names inferred). */
struct EnemyHintEntry {
    /* 0x0 */ s32 count;
    /* 0x4 */ const s32 *ids;
};


/* Never called, and dropped by the linker: its inline base destructor call emits the vtable and
 * RTTI of boost::detail::sp_counted_base, whose name string retail keeps in this unit's .rodata
 * (the original's source of it is unknown). Defined first so that it is emitted last. */
void KeepSpCountedBaseRtti(boost::detail::sp_counted_base *counter) {
    counter->boost::detail::sp_counted_base::~sp_counted_base();
}

/* The candidate ids of each stage (values from .sdata2). */
// lbl_805F9558: ids 5a
static const s32 lbl_805F9558[] = {0x7F0, 0x79E};
// lbl_805F9560: ids 5b
static const s32 lbl_805F9560[] = {0x74F, 0x79F};
// lbl_805F9568: ids 7a
static const s32 lbl_805F9568[] = {0x76D, 0x7A8};
// lbl_805F9570: ids 7b
static const s32 lbl_805F9570[] = {0x74E, 0x7A9};
// lbl_805F9578: ids 8a
static const s32 lbl_805F9578[] = {0x76D, 0x7B2};
// lbl_805F9580: ids 8b
static const s32 lbl_805F9580[] = {0x74E, 0x7B3};
// lbl_805F9588: ids 12a
static const s32 lbl_805F9588[] = {0x76C, 0x7BC};
// lbl_805F9590: ids 12b
static const s32 lbl_805F9590[] = {0x74F, 0x7BD};
// lbl_805F9598: ids 13a
static const s32 lbl_805F9598[] = {0x76D, 0x7C6};
// lbl_805F95A0: ids 13b
static const s32 lbl_805F95A0[] = {0x750, 0x7C7};
// lbl_805F95A8: ids 16a
static const s32 lbl_805F95A8[] = {0x76D, 0x7D0};
// lbl_805F95B0: ids 16b
static const s32 lbl_805F95B0[] = {0x74E, 0x7D1};
// lbl_805F95B8: ids 18a
static const s32 lbl_805F95B8[] = {0x76C, 0x7DA};
// lbl_805F95C0: ids 18b
static const s32 lbl_805F95C0[] = {0x74F, 0x7DB};
// lbl_805F95C8: ids 21a
static const s32 lbl_805F95C8[] = {0x76C, 0x7E4};
// lbl_805F95D0: ids 21b
static const s32 lbl_805F95D0[] = {0x74F, 0x7E5};
// lbl_805F95D8: ids 22a
static const s32 lbl_805F95D8[] = {0x76D, 0x7EE};
// lbl_805F95E0: ids 22b
static const s32 lbl_805F95E0[] = {0x74E, 0x7EF};
// lbl_805F95E8: ids 4
static const s32 lbl_805F95E8[] = {0x762};
// lbl_805F95EC: ids 3
static const s32 lbl_805F95EC[] = {0x758};
// lbl_805F95F0: ids 2
static const s32 lbl_805F95F0[] = {0x744};

/* The five hint entries of each stage. */
// lbl_8050A7E8: stage 5
static const EnemyHintEntry lbl_8050A7E8[5] = {
    {2, lbl_805F9558}, {2, lbl_805F9560}, {1, lbl_805F95F0}, {1, lbl_805F95EC}, {1, lbl_805F95E8}};
// lbl_8050A810: stage 7
static const EnemyHintEntry lbl_8050A810[5] = {
    {2, lbl_805F9568}, {2, lbl_805F9570}, {1, lbl_805F95F0}, {1, lbl_805F95EC}, {1, lbl_805F95E8}};
// lbl_8050A838: stage 8
static const EnemyHintEntry lbl_8050A838[5] = {
    {2, lbl_805F9578}, {2, lbl_805F9580}, {1, lbl_805F95F0}, {1, lbl_805F95EC}, {1, lbl_805F95E8}};
// lbl_8050A860: stage 12
static const EnemyHintEntry lbl_8050A860[5] = {
    {2, lbl_805F9588}, {2, lbl_805F9590}, {1, lbl_805F95F0}, {1, lbl_805F95EC}, {1, lbl_805F95E8}};
// lbl_8050A888: stage 13
static const EnemyHintEntry lbl_8050A888[5] = {
    {2, lbl_805F9598}, {2, lbl_805F95A0}, {1, lbl_805F95F0}, {1, lbl_805F95EC}, {1, lbl_805F95E8}};
// lbl_8050A8B0: stage 16
static const EnemyHintEntry lbl_8050A8B0[5] = {
    {2, lbl_805F95A8}, {2, lbl_805F95B0}, {1, lbl_805F95F0}, {1, lbl_805F95EC}, {1, lbl_805F95E8}};
// lbl_8050A8D8: stage 18
static const EnemyHintEntry lbl_8050A8D8[5] = {
    {2, lbl_805F95B8}, {2, lbl_805F95C0}, {1, lbl_805F95F0}, {1, lbl_805F95EC}, {1, lbl_805F95E8}};
// lbl_8050A900: stage 21
static const EnemyHintEntry lbl_8050A900[5] = {
    {2, lbl_805F95C8}, {2, lbl_805F95D0}, {1, lbl_805F95F0}, {1, lbl_805F95EC}, {1, lbl_805F95E8}};
// lbl_8050A928: stage 22
static const EnemyHintEntry lbl_8050A928[5] = {
    {2, lbl_805F95D8}, {2, lbl_805F95E0}, {1, lbl_805F95F0}, {1, lbl_805F95EC}, {1, lbl_805F95E8}};

// fn_802FAB88: show boss hint
void UnkEnemyHint_802FA9C0::fn_802FAB88(int index) {
    if (index == -2) {
        fn_801FABE4(fn_80109D64());
    } else if (index != -1) {
        bool held = false;
        if (fn_80109D64()->field_0x24 != 0) {
            held = true;
            fn_801FAAA4(fn_80109D64());
        }
        switch (lbl_8057D6A0.m_stage) {
        case 0x25:
            fn_801FAF00(fn_80109D64(), index + 0x11E, 0, 0, 0);
            break;
        case 0x27:
            fn_801FAF00(fn_80109D64(), index + 0x149, 0, 0, 0);
            break;
        case 0x28:
            fn_801FAF00(fn_80109D64(), index + 0x15D, 0, 0, 0);
            break;
        }
        if (held) {
            fn_801FAAB4(fn_80109D64());
        }
    }
}

/* The entry of hint index on the current stage, or 0 (name inferred). */
// fn_802FAAB8: get entry
static const EnemyHintEntry *fn_802FAAB8(int index) {
    switch (lbl_8057D6A0.m_stage) {
    case 5:
        return &lbl_8050A7E8[index];
    case 7:
        return &lbl_8050A810[index];
    case 8:
        return &lbl_8050A838[index];
    case 12:
        return &lbl_8050A860[index];
    case 13:
        return &lbl_8050A888[index];
    case 16:
        return &lbl_8050A8B0[index];
    case 18:
        return &lbl_8050A8D8[index];
    case 21:
        return &lbl_8050A900[index];
    case 22:
        return &lbl_8050A928[index];
    }
    return 0;
}

/* Shows one of the candidate ids of hint index (name inferred). */
// fn_802FAA58: show entry
static void fn_802FAA58(int index) {
    const EnemyHintEntry *entry = fn_802FAAB8(index);
    if (entry != 0) {
        int pick = 0;
        if (entry->count > 1) {
            pick = fn_8040EA90(entry->count);
        }
        fn_801FAC44(fn_80109D64(), entry->ids[pick], 1);
    }
}

UnkEnemyHint_802FA9C0::UnkEnemyHint_802FA9C0() : m_shown(0) {}

UnkEnemyHint_802FA9C0::~UnkEnemyHint_802FA9C0() {}

void UnkEnemyHint_802FA9C0::fn_802FA9C0(int index) {
    if ((m_shown & (1 << index)) == 0) {
        fn_802FAA58(index);
        m_shown |= 1 << index;
    }
}
