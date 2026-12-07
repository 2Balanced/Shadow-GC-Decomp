#ifndef GAME_STAGEACTION_H
#define GAME_STAGEACTION_H

#include "boost/shared_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* StageAction::IAction and the stage actions (class names from RTTI; IAction's vtable is at
 * 0x80543CDC). The stage action manager (Game/StageActionManager.cpp) holds the current one in a
 * boost::shared_ptr<IAction> and creates each through `new`, so the sizes below are the ones the
 * game allocates. Constructors and destructors live in the actions' own units; the destructors are
 * not virtual (boost::checked_delete calls each one directly). Member names are inferred. */
class Task;
class Render;
struct RednerDrawArgs;
namespace Chao {
namespace CSD {
class UnkCProject_8003E808;
} // namespace CSD
} // namespace Chao
struct UnkFlashbackEntry_803546C0;

namespace StageAction {

class IAction {
  public:
    /* Runs once per frame (name inferred; Game/StageInitalizeTask.cpp emits the out-of-line copy,
     * 0x8017458C, which the actions' vtables use). */
    virtual void vf_0x08() {}
    /* Whether the action has finished (name inferred; Game/ShootingGameManager.cpp emits the copy
     * at 0x8013D37C). */
    virtual bool vf_0x0C() {
        return false;
    }
};

#define STAGEACTION_DECLARE(Name, Size)                                                            \
    class Name : public IAction {                                                                  \
      public:                                                                                      \
        Name();                                                                                    \
        ~Name();                                                                                   \
                                                                                                   \
        u8 field_0x4[Size - 0x4];                                                                  \
    };                                                                                             \
    SIZE_ASSERT(Name, Size)

#define STAGEACTION_DECLARE_EMPTY(Name)                                                            \
    class Name : public IAction {                                                                  \
      public:                                                                                      \
        Name();                                                                                    \
        ~Name();                                                                                   \
    };                                                                                             \
    SIZE_ASSERT(Name, 0x4)

/* Game/InitAction.cpp. */
class InitAction : public IAction {
  public:
    InitAction();
    ~InitAction();
    virtual void vf_0x08();
};
SIZE_ASSERT(InitAction, 0x4);
/* Game/PlayAction.cpp. */
class PlayAction : public IAction {
  public:
    PlayAction();
    ~PlayAction();
    virtual void vf_0x08();
};
SIZE_ASSERT(PlayAction, 0x4);
/* Game/EventAction.cpp. */
class EventAction : public IAction {
  public:
    EventAction();
    ~EventAction();
    virtual void vf_0x08();

    /* 0x4 */ u8 m_hudVisible; /* the game state's flag before the event (meaning inferred) */
};
SIZE_ASSERT(EventAction, 0x8);
/* Game/GoalAction.cpp. */
class GoalAction : public IAction {
  public:
    GoalAction();
    ~GoalAction();
    virtual void vf_0x08();

    /* Starts the goal: fades to white and finds the mission cleared (name inferred). */
    void fn_802050A0();
    /* Records the result in the save data (name inferred). */
    void fn_80204D00();

    /* 0x04 */ s32 m_timer;
    /* 0x08 */ s32 m_prevTimer; /* m_timer at the end of the last Execute */
    /* 0x0C */ s32 m_frames;
    /* 0x10 */ s32 m_result;    /* the mission cleared (0 to 2) */
    /* 0x14 */ u8 m_savedD1;    /* the game state's byte 0xD1 before the goal (meaning unknown) */
    /* 0x18 */ s32 m_voice;     /* the clear voice, or -1 */
    /* 0x1C */ s32 m_state;
};
SIZE_ASSERT(GoalAction, 0x20);
/* Game/PauseAction.cpp. */
class PauseAction : public IAction {
  public:
    PauseAction();
    ~PauseAction();
    virtual void vf_0x08();
};
SIZE_ASSERT(PauseAction, 0x4);
/* Game/RestartAction.cpp. */
class RestartAction : public IAction {
  public:
    RestartAction();
    ~RestartAction();
    virtual void vf_0x08();
    virtual bool vf_0x0C();

    /* 0x4 */ s32 m_state;
    /* 0x8 */ s32 m_timer; /* frames left (meaning inferred) */
};
SIZE_ASSERT(RestartAction, 0xC);
/* Game/ContinueAction.cpp. */
class ContinueAction : public IAction {
  public:
    ContinueAction();
    ~ContinueAction();
    virtual void vf_0x08();
    virtual bool vf_0x0C();

    /* 0x4 */ s32 m_state;
    /* 0x8 */ s32 m_timer; /* frames left (meaning inferred) */
};
SIZE_ASSERT(ContinueAction, 0xC);
/* Game/DeadAction.cpp. */
class DeadAction : public IAction {
  public:
    DeadAction();
    ~DeadAction();
    virtual void vf_0x08();

    /* 0x4 */ s32 m_state;
    /* 0x8 */ s32 m_timer; /* frames left (meaning inferred) */
};
SIZE_ASSERT(DeadAction, 0xC);
/* Saves the game through a SaveCycle::CycleTask (Game/SaveAction.cpp). */
class SaveAction : public IAction {
  public:
    SaveAction();
    ~SaveAction();
    virtual void vf_0x08();

    /* 0x4 */ Task *m_task; /* a SaveCycle::CycleTask */
    /* 0x8 */ s32 m_state;
    /* 0xC */ u8 m_started;
};
SIZE_ASSERT(SaveAction, 0x10);
/* The try-again question after a game over (Game/TryAgainAction.cpp). */
class TryAgainAction : public IAction {
  public:
    TryAgainAction();
    ~TryAgainAction();
    virtual void vf_0x08();

    /* 0x4 */ s32 m_state;
    /* 0x8 */ u8 m_retry; /* the selected answer: 1 try again, 0 quit */
};
SIZE_ASSERT(TryAgainAction, 0xC);
#ifdef STAGEACTION_SHOWACTION_IMPL
/* Shows the 2P battle's start screen (Game/ShowAction.cpp defines STAGEACTION_SHOWACTION_IMPL; the
 * other units see the macro's view, so that the members' types add nothing to them). */
class ShowAction : public IAction {
  public:
    ShowAction();
    ~ShowAction();
    virtual void vf_0x08();
    void fn_8034893C(RednerDrawArgs &args);
    void fn_8034888C(int player);

    /* 0x04 */ s32 m_state;
    /* 0x08 */ boost::shared_ptr<Render> m_render;
    /* 0x10 */ Chao::CSD::UnkCProject_8003E808 *m_project;
    /* 0x14 */ u8 m_playing; /* the current scene is playing */
};
SIZE_ASSERT(ShowAction, 0x18);
#else
STAGEACTION_DECLARE(ShowAction, 0x18);
#endif
/* Plays the flashback event of a stage of the story's flashbacks (Game/FlashbackAction.cpp). */
class FlashbackAction : public IAction {
  public:
    FlashbackAction();
    ~FlashbackAction();
    virtual void vf_0x08();

    /* 0x4 */ s32 m_state;
    /* 0x8 */ UnkFlashbackEntry_803546C0 *m_entry; /* the flashback being played */
};
SIZE_ASSERT(FlashbackAction, 0xC);
/* The result screen of a two-player round (Game/Result2PAction.cpp). */
class Result2PAction : public IAction {
  public:
    Result2PAction();
    ~Result2PAction();
    virtual void vf_0x08();

    /* Draws the CSD project (the Render's draw callback). */
    void fn_803508C0(RednerDrawArgs &args);

    /* 0x04 */ s32 m_timer;
    /* 0x08 */ u8 m_savedD1; /* the game state's byte 0xD1 before the result (meaning unknown) */
    /* 0x0C */ Chao::CSD::UnkCProject_8003E808 *m_project;
    /* 0x10 */ boost::shared_ptr<Render> m_render;
    /* 0x18 */ float m_wait;
    /* 0x1C */ void *m_texData; /* the loaded texture archive */
    /* 0x20 */ u32 m_texSize;
    /* 0x24 */ u8 m_texFailed;
    /* 0x28 */ void *m_projectData; /* the loaded project file */
    /* 0x2C */ u32 m_projectSize;
    /* 0x30 */ u8 m_projectFailed;
    /* 0x34 */ s32 m_winner; /* 0 a draw, 1 a round won, 2 the match won (meaning inferred) */
    /* 0x38 */ s32 m_state;
};
SIZE_ASSERT(Result2PAction, 0x3C);
/* The time-up: fades to black and goes on to the continue or the game over (Game/TimeupAction.cpp). */
class TimeupAction : public IAction {
  public:
    TimeupAction();
    ~TimeupAction();
    virtual void vf_0x08();

    /* 0x4 */ s32 m_state;
    /* 0x8 */ s32 m_timer; /* frames left (meaning inferred) */
};
SIZE_ASSERT(TimeupAction, 0xC);
/* Game/EndAction.cpp. */
class EndAction : public IAction {
  public:
    EndAction();
    ~EndAction();
    virtual void vf_0x08();

    /* 0x4 */ u8 m_held;   /* the end was held up at least once (meaning inferred) */
    /* 0x8 */ s32 m_timer; /* frames left (meaning inferred) */
};
SIZE_ASSERT(EndAction, 0xC);

#undef STAGEACTION_DECLARE
#undef STAGEACTION_DECLARE_EMPTY

} // namespace StageAction

/* The stage action manager (class name unknown; Game/StageActionManager.cpp): fn_80074470 returns
 * the game's one. A small state machine that replaces the current action whenever the state
 * changes. */
struct UnkStageActionManager_800744DC {
    UnkStageActionManager_800744DC();

    /* Sets how the stage ended (name and meaning inferred). */
    void fn_802E477C(int result) {
        field_0x10 = result;
    }
    /* True unless the current action is still running (name inferred; Game/ShootingGameManager.cpp
     * defines it). */
    bool fn_8013D33C();

    /* 0x00 */ boost::shared_ptr<StageAction::IAction> m_action;
    /* 0x08 */ s32 m_prevState;
    /* 0x0C */ s32 m_state;
    /* 0x10 */ s32 field_0x10;
    /* 0x14 */ u8 m_locked;
    /* 0x15 */ u8 field_0x15[2];
    /* 0x17 */ u8 m_holds[17]; /* per state: keep the state after it ran (name inferred) */
};
SIZE_ASSERT(UnkStageActionManager_800744DC, 0x28);

extern "C" {
UnkStageActionManager_800744DC *fn_80074470(void);
/* Requests a state (see Game/StageActionManager.cpp). */
void fn_80175EEC(UnkStageActionManager_800744DC *manager, int state, bool force);
}

#endif
