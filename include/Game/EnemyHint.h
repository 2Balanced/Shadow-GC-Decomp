#ifndef GAME_ENEMYHINT_H
#define GAME_ENEMYHINT_H

#include <dolphin/types.h>
#include "size_assert.h"

/* UnkEnemyHint_802FA9C0 (class name inferred; Game/EnemyHint.cpp has no RTTI): the one-time hint messages of
 * enemies. GunSoldier keeps one (at 0x35C) and calls Show for its situations 0-4; ShowBossHint
 * shows a hint of a boss stage (EggLastMech calls it). */
class UnkEnemyHint_802FA9C0 {
  public:
    UnkEnemyHint_802FA9C0();
    ~UnkEnemyHint_802FA9C0();

    /* Shows hint index unless it was shown before (name inferred). */
    void fn_802FA9C0(int index);

    /* Shows hint index of the boss stage, or closes the shown hint for -2 (name inferred). */
    static void fn_802FAB88(int index);

    /* 0x0 */ u32 m_shown; /* one bit per index */
};
SIZE_ASSERT(UnkEnemyHint_802FA9C0, 0x4);

#endif
