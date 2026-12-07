#ifndef GAME_ENEMYRENDER_H
#define GAME_ENEMYRENDER_H

#include <boost/function.hpp>

#include "Game/MathTypes.h"
#include "boost/shared_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* EnemyRender (class name from the RTTI of its shared_ptr control blocks, with a pimpl
 * EnemyRender::Impl): the model and motion of an enemy, defined in Game/EnemyRender.cpp. Its
 * functions (0x802CD21C..0x802CDB08) keep their address names and are declared where they are
 * used. */
class EnemyRender;

/* EnemyMotionEventArg (struct name from the RTTI of EggLastMech's callback binder): what an enemy's
 * motion passes to its event callback. Layout from EggLastMech's callback (names inferred). */
struct EnemyMotionEventArg {
    /* The data of an event (names inferred). */
    struct fn_8010B27C {
        /* 0x0 */ s32 kind;
        /* 0x4 */ s32 value;
    };

    /* 0x0 */ u16 m_type;
    /* 0x4 */ fn_8010B27C *m_data;
};
SIZE_ASSERT(EnemyMotionEventArg, 0x8);

/* The motion event callback (name inferred). */
typedef boost::function1<void, EnemyMotionEventArg &> EnemyMotionCallback;

/* The motion table EnemyRender is created with (layout from EggLastMech; names inferred). */
struct UnkEnemyMotionEntry_80195CE8 {
    /* 0x0 */ s16 id;
    /* 0x2 */ s16 value;
};

struct UnkEnemyMotionTable_801A7D90 {
    /* 0x0 */ const UnkEnemyMotionEntry_80195CE8 *entries;
    /* 0x4 */ s32 count;
};

#endif
