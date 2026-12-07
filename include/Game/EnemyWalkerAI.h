#ifndef GAME_ENEMYWALKERAI_H
#define GAME_ENEMYWALKERAI_H

/* EnemyWalkerAI (class name from RTTI; vtable 0x8053A284): the AI of the walking enemies
 * (EggPawnAI, GunRobotAI; their bodies are EnemyWalkers, Game/EnemyWalker.h), with the states
 * they share. Its code and the states' are in Game/EnemyWalkerAI.cpp (0x80199968..0x8019A890);
 * the states' destructors are inline (weak copies first emitted with Game/EggPawnAI.cpp). Each
 * state has one static object, which the inline getters below construct on first use. State
 * names are from RTTI; the other names are inferred. */

#include "Game/EnemyAI.h"
#include <dolphin/types.h>
#include "size_assert.h"

class EnemyWalker;
class EnemyWalkerAI;

/* AssignVector and fn_8017DE10 moved to Game/EnemyAI.h (the soldier AIs use them too). */

/* The states, behind the same macro as EnemyBaseAI's (Game/EnemyAI.h): their statics come out in
 * .sbss and .bss of every unit that sees them, so only the AI units define it. */
#ifdef ENEMY_BASE_AI_STATES
#include "Game/EnemyAIState.h"

/* The walking enemies' states (class names from RTTI): returning home (walking, dashing),
 * waiting at a point (standing, moving between the points) and caution. */
class EnemyAIState_EnemyWalkerAI_ReturnHome : public TEnemyAIState {
  public:
    EnemyAIState_EnemyWalkerAI_ReturnHome(); /* 0x8019A86C */
    virtual ~EnemyAIState_EnemyWalkerAI_ReturnHome() {}
    virtual void vf_0x0C(EnemyBaseAI *ai); /* 0x8019A820 */
    virtual void vf_0x10();                   /* 0x8019A41C */
    virtual void vf_0x14();                  /* 0x8019A3C0 */
    virtual void vf_0x18();                    /* 0x8019A3BC */

    /* 0x4 */ EnemyWalkerAI *m_ai;
};

class EnemyAIState_EnemyWalkerAI_ReturnHomeDash : public TEnemyAIState {
  public:
    EnemyAIState_EnemyWalkerAI_ReturnHomeDash(); /* 0x8019A7FC */
    virtual ~EnemyAIState_EnemyWalkerAI_ReturnHomeDash() {}
    virtual void vf_0x0C(EnemyBaseAI *ai); /* 0x8019A7B0 */
    virtual void vf_0x10();                   /* 0x8019A340 */
    virtual void vf_0x14();                  /* 0x8019A2E4 */
    virtual void vf_0x18();                    /* 0x8019A2E0 */

    /* 0x4 */ EnemyWalkerAI *m_ai;
};

class EnemyAIState_EnemyWalkerAI_WaitAction_Standing : public TEnemyAIState {
  public:
    EnemyAIState_EnemyWalkerAI_WaitAction_Standing(); /* 0x8019A78C */
    virtual ~EnemyAIState_EnemyWalkerAI_WaitAction_Standing() {}
    virtual void vf_0x0C(EnemyBaseAI *ai); /* 0x8019A740 */
    virtual void vf_0x10();                   /* 0x8019A250 */
    virtual void vf_0x14();                  /* 0x80199F44 */
    virtual void vf_0x18();                    /* 0x80199F40 */

    /* 0x4 */ EnemyWalkerAI *m_ai;
};

class EnemyAIState_EnemyWalkerAI_WaitAction_Moving : public TEnemyAIState {
  public:
    EnemyAIState_EnemyWalkerAI_WaitAction_Moving(); /* 0x8019A71C */
    virtual ~EnemyAIState_EnemyWalkerAI_WaitAction_Moving() {}
    virtual void vf_0x0C(EnemyBaseAI *ai); /* 0x8019A6D0 */
    virtual void vf_0x10();                   /* 0x80199E5C */
    virtual void vf_0x14();                  /* 0x80199AD4 */
    virtual void vf_0x18();                    /* 0x80199AD0 */

    /* 0x4 */ EnemyWalkerAI *m_ai;
};

class EnemyAIState_EnemyWalkerAI_Caution : public TEnemyAIState {
  public:
    EnemyAIState_EnemyWalkerAI_Caution(); /* 0x8019A6AC */
    virtual ~EnemyAIState_EnemyWalkerAI_Caution() {}
    virtual void vf_0x0C(EnemyBaseAI *ai); /* 0x8019A660 */
    virtual void vf_0x10();                   /* 0x80199A50 */
    virtual void vf_0x14();                  /* 0x8019996C */
    virtual void vf_0x18();                    /* 0x80199968 */

    /* 0x4 */ EnemyWalkerAI *m_ai;
};

/* The state an AI state getter returns (not original: retail keeps GetCautionState out of line,
 * which GC/2.7 does for an inline function that calls another inline function; see
 * Game/EnemyWalkerAI.cpp). */
inline TEnemyAIState *StateOf(TEnemyAIState *state) {
    return state;
}

#endif

#ifdef ENEMY_WALKER_AI_UNKNOWN_STATICS
/* Stand-ins for six function-local statics of the original headers that this project does not
 * know (not original). Game/EggPawnAI.cpp's .bss is kept whole (its vfAI_0x38 reaches the states'
 * destructor records through one base register), and the game's has six more of those 12-byte
 * records than the known states give it: five between EnemyBaseAI's twelve and the walker's five,
 * one after those. So the original headers had six more statics with destructors there; what
 * they were is unknown, and nothing references them. Declared as statics of EnemyWalkerAI's
 * inline functions, these keep the walker's records at the game's offsets (a static needs a
 * destructor to get a record, and 8 bytes or less to stay out of .bss itself). Only that unit
 * defines the macro. */
struct UnkWalkerAIStatic {
    UnkWalkerAIStatic();
    ~UnkWalkerAIStatic();

    u32 m_words[2];
};
#endif

class EnemyWalkerAI : public EnemyBaseAI {
  public:
    EnemyWalkerAI();            /* 0x8019A5E0 */
#ifdef ENEMY_WALKER_AI_UNIT
    /* Out of line in Game/EnemyWalkerAI.cpp, at its place in the unit (0x8019A584). */
    virtual ~EnemyWalkerAI();
#else
    virtual ~EnemyWalkerAI() {} /* first at 0x8019A584 */
#endif
    virtual void vfAI_0x44();   /* 0x8019A4A0 */

#ifdef ENEMY_BASE_AI_STATES
    /* The states' objects. MWCC lays out the statics of a class's inline functions in reverse
     * order, so these are declared last state first. */
#ifdef ENEMY_WALKER_AI_UNKNOWN_STATICS
    /* See UnkWalkerAIStatic below. */
    static void *GetUnknownStatic5() {
        static UnkWalkerAIStatic s_state;
        return &s_state;
    }
#endif
    static TEnemyAIState *GetCautionState() {
        static EnemyAIState_EnemyWalkerAI_Caution s_state;
        return StateOf(&s_state);
    }
    static TEnemyAIState *GetMovingState() {
        static EnemyAIState_EnemyWalkerAI_WaitAction_Moving s_state;
        return &s_state;
    }
    static TEnemyAIState *GetStandingState() {
        static EnemyAIState_EnemyWalkerAI_WaitAction_Standing s_state;
        return &s_state;
    }
    static TEnemyAIState *GetReturnHomeDashState() {
        static EnemyAIState_EnemyWalkerAI_ReturnHomeDash s_state;
        return &s_state;
    }
    static TEnemyAIState *GetReturnHomeState() {
        static EnemyAIState_EnemyWalkerAI_ReturnHome s_state;
        return &s_state;
    }
#ifdef ENEMY_WALKER_AI_UNKNOWN_STATICS
    static void *GetUnknownStatic4() {
        static UnkWalkerAIStatic s_state;
        return &s_state;
    }
    static void *GetUnknownStatic3() {
        static UnkWalkerAIStatic s_state;
        return &s_state;
    }
#ifndef ENEMY_BASE_AI_UNKNOWN_STATICS
    /* With ENEMY_BASE_AI_UNKNOWN_STATICS three of the five stand in EnemyBaseAI. */
    static void *GetUnknownStatic2() {
        static UnkWalkerAIStatic s_state;
        return &s_state;
    }
    static void *GetUnknownStatic1() {
        static UnkWalkerAIStatic s_state;
        return &s_state;
    }
    static void *GetUnknownStatic0() {
        static UnkWalkerAIStatic s_state;
        return &s_state;
    }
#endif
#endif
#endif

    /* 0x74 */ EnemyWalker *m_body; /* the body, from m_disp (constructor) */
    /* 0x78 */ s32 m_point;         /* the point the enemy walks to or waits at (0 to 3) */
};

#endif
