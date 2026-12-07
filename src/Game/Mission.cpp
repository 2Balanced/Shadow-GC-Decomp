/* Mission::Mission (class name from RTTI): a stage's mission for one player, its state and the
 * message manager that shows it. The subclasses live in their own units (Game/CountMission.cpp,
 * Game/GoalMission.cpp, Game/EnemyMission.cpp, Game/RingMission.cpp; the timer missions at
 * 0x802C8AF4 and 0x802EB7F0), the table of mission kinds in Game/MissionTable.cpp and the manager
 * in Game/MissionManagerTask.cpp (they were one unit until wave 39: see Game/CountMission.cpp).
 * File name from the namespace; all other names are inferred. Definitions are in reverse address
 * order (deferred inlining emits functions last-defined first). Functions other units call under
 * their addresses (fn_8016B270, fn_8016B2A4) keep C names here.
 *
 * The eight stage-event callbacks at 0x8016A9E0..0x8016AA90 before Game/CountMission.cpp are not
 * part of these units: only the stage table at 0x804C4A18 (another unit's .rodata) refers to
 * them, so their owner is not clear. */
#include "Game/MissionManager.h"
#include <stdio.h>
#include <string.h>

namespace Mission {

Mission::Mission(int id, int player)
    : m_id(id), m_player(player), m_state(0), m_savedState(0), m_flag(0), m_savedFlag(0),
      m_message(id, player) {}

Mission::~Mission() {}

} // namespace Mission

extern "C" void fn_8016B2A4(Mission::Mission *mission) {
    mission->m_state = 1;
    mission->fn_8016B058();
}

extern "C" void fn_8016B270(Mission::Mission *mission) {
    if (mission->m_state != 1) {
        mission->m_state = 2;
        mission->fn_8016AF4C();
    }
}

namespace Mission {

int Mission::GetCount(int index) {
    if (index == 0) {
        return IsState(1);
    }
    return IsState(2);
}

int Mission::GetTarget() {
    return 1;
}

int Mission::GetSubTarget() {
    return 1;
}

float Mission::vf_0x14() {
    return 0.0f;
}

void Mission::AddCount(int delta, int index) {}

void Mission::SetCount(int value, int index) {}

void Mission::SetTarget(int value, int index) {}

int Mission::vf_0x30() {
    return 0;
}

void Mission::vf_0x34() {}

void Mission::fn_8016B1D0(float dt) {
    if (!IsState(2) && !IsState(1)) {
        OnUpdate();
    }
}

void Mission::fn_8016B170() {
    m_savedState = m_state;
    m_savedFlag = m_flag;
    MessageOf(m_message).vf_0x08();
    OnSave();
}

void Mission::fn_8016B110() {
    m_state = m_savedState;
    m_flag = m_savedFlag;
    MessageOf(m_message).vf_0x0C();
    OnRestore();
}

void Mission::fn_8016B0AC() {
    m_state = m_savedState = 0;
    m_flag = m_savedFlag = 0;
    MessageOf(m_message).Reset();
    OnReset();
}

// fn_8016B058: on cleared
void Mission::fn_8016B058() {
    if (fn_80074470()->m_mode != 9) {
        m_message.fn_802EBE68(kMissionCleared);
        fn_80175EEC(fn_80074470(), 6, 0);
    }
}

/* Retail forms the game state's address in r5 and loads the format string's address last, into
 * r4. GC/2.7 does so with the language in a named local and copy propagation off for this
 * function (as UnkNowLoadingScreen_801E26C8::Load in Game/NowLoading.cpp; wave 41, probes/Game_Mission_W41.py);
 * with propagation on, about thirty source shapes formed the state's address in r4 and the
 * string's in r5 first (probes/Game_Mission.py, probes/Game_Mission_R2.py). */
#pragma opt_propagation off
// fn_8016AF4C: on failed
void Mission::fn_8016AF4C() {
    if (fn_80074470()->m_mode != 9) {
        UnkMissionManager_8016D89C *manager = fn_8006D6A8();
        if (m_player == manager->m_currentPlayer) {
            manager->fn_8016DE3C(1);
        }
        m_flag = 0;
        m_message.fn_802EBE68(kMissionFailed);
        if (!manager->m_allTimed) {
            char path[0x40];
            memset(path, 0, sizeof(path));
            s32 language = lbl_8057D6A0.m_language;
            sprintf(path, "CsdFiles/MissionFailed%s", lbl_8051D528[language]);
            if (m_player == 2) {
                fn_8035367C(path, "mf", "Hero");
            } else if (m_player == 0) {
                fn_8035367C(path, "mf", "Dark");
            }
            fn_801D560C(fn_80053164(), 0x1028, 0, 0);
        }
        manager->fn_8016D9D8();
    }
}
#pragma opt_propagation reset

void Mission::OnReset() {}

void Mission::OnRestore() {}

void Mission::OnSave() {}

int Mission::vf_0x0C() {
    return 0;
}

} // namespace Mission
