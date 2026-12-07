/* Mission::MissionManagerTask (class name from RTTI) and the manager it runs: the missions of
 * the three players and the timer they share. The manager is the object fn_8006D6A8 returns,
 * which other units call UnkPlayerManager_8006D6A8. Part of the stage missions (see
 * Game/Mission.cpp; split out of it in wave 39, see Game/CountMission.cpp). File name from the
 * class; all other names are inferred. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). Functions other units call under their addresses
 * (fn_8016DA34, fn_8016DFF8) keep C names here. */
#define MSL_VECTOR_MIDDLE
/* destroy_all comes out after reserve, among the vector's last members (see <vector>). */
#define MSL_VECTOR_DESTROY_ALL_LATE
#define MSL_VECTOR_DESTROY_ALL_FIRST
#include "Game/MissionManager.h"
#include <vector>

namespace Mission {

MissionManagerTask::~MissionManagerTask() {
    fn_8006D6A8()->fn_8016D89C();
}

void MissionManagerTask::Tick(float dt) {
    fn_8006D6A8()->fn_8016D974(dt);
}

UnkMissionManager_8016D89C::UnkMissionManager_8016D89C() : m_task(0), m_stage(-1), m_currentPlayer(1) {}

UnkMissionManager_8016D89C::~UnkMissionManager_8016D89C() {}

void UnkMissionManager_8016D89C::fn_8016E108(Task *parent, int stage) {
    m_stage = stage;
    m_currentPlayer = m_savedPlayer = 1;
    fn_8016DE3C(m_currentPlayer);
    if (lbl_8057D6A0.field_0x125) {
        fn_800B74B4();
        /* Byte arithmetic: indexing the array (lbl_804C4A18[stage].m_missionId) swaps two
         * registers. */
        m_missions[1] = m_table.fn_8016B384(
            *reinterpret_cast<int *>(reinterpret_cast<u8 *>(lbl_804C4A18) + stage * sizeof(UnkStageInfo_804C4A18) + 0x40),
            1);
    } else {
        for (int i = 0; i < 3; i++) {
            int id = fn_80176BE4(fn_800B74B4(), m_stage, i);
            m_missions[i] = m_table.fn_8016B384(id, i);
        }
    }
    m_hasTimer = false;
    m_timeLimit = -1.0f;
    m_allTimed = false;
    int count = 0;
    int timed = 0;
    for (int i = 0; i < 3; i++) {
        if (m_missions[i].get() != 0) {
            count++;
            if (m_missions[i]->vf_0x10()) {
                float limit = m_missions[i]->vf_0x14();
                m_timeLimit = *fn_80070494(&m_timeLimit, &limit);
                timed++;
            }
        }
    }
    if (timed > 0) {
        m_hasTimer = true;
        if (timed == count) {
            m_allTimed = true;
        }
    }
    fn_80336FE4(lbl_8057D6A0.m_timer);
    if (m_hasTimer) {
        m_timeLimit -= 0.001f;
        fn_80336FC0(lbl_8057D6A0.m_timer, m_timeLimit);
        if (m_allTimed) {
            lbl_8057D6A0.m_timerShown = 1;
        } else {
            lbl_8057D6A0.m_timerShown = 0;
        }
    } else {
        fn_80336FD0(lbl_8057D6A0.m_timer);
        lbl_8057D6A0.m_timerShown = 0;
    }
    fn_8016E070();
    m_task = new MissionManagerTask(parent);
}

/* Mission 0x1C (meaning unknown) starts flagged and makes its player the current one. */
// fn_8016E070: mark start mission
void UnkMissionManager_8016D89C::fn_8016E070() {
    for (int i = 0; i < 3; i++) {
        if (m_missions[i].get() != 0) {
            switch (m_missions[i]->GetId()) {
            case 0x1C:
                m_missions[i]->fn_80337300();
                m_missions[i]->m_savedFlag = 1;
                m_currentPlayer = m_savedPlayer = i;
                fn_8016DE3C(m_currentPlayer);
                break;
            }
        }
    }
}

} // namespace Mission

extern "C" void fn_8016DFF8(Mission::UnkMissionManager_8016D89C *manager) {
    for (int i = 0; i < 3; i++) {
        if (manager->m_missions[i].get() != 0) {
            manager->m_missions[i]->fn_8016B170();
        }
    }
    if (manager->m_hasTimer) {
        fn_80336FB4(lbl_8057D6A0.m_timer);
    }
    manager->m_savedPlayer = manager->m_currentPlayer;
}

namespace Mission {

// fn_8016DF7C: restore all
void UnkMissionManager_8016D89C::fn_8016DF7C() {
    for (int i = 0; i < 3; i++) {
        if (m_missions[i].get() != 0) {
            m_missions[i]->fn_8016B110();
        }
    }
    if (m_hasTimer) {
        fn_80336F98(lbl_8057D6A0.m_timer);
    }
    fn_8016DE3C(m_savedPlayer);
}

// fn_8016DEF4: reset all
void UnkMissionManager_8016D89C::fn_8016DEF4() {
    for (int i = 0; i < 3; i++) {
        if (m_missions[i].get() != 0) {
            m_missions[i]->fn_8016B0AC();
        }
    }
    if (m_hasTimer) {
        fn_80336FC0(lbl_8057D6A0.m_timer, m_timeLimit);
    }
    fn_8016DE3C(1);
    fn_8016E070();
}

void UnkMissionManager_8016D89C::fn_8016DE3C(int player) {
    m_currentPlayer = player;
    fn_800749FC(fn_8006F754(), m_currentPlayer);
    if (m_hasTimer && !m_allTimed) {
        if (m_missions[player].get() != 0) {
            if (m_missions[player]->vf_0x10()) {
                lbl_8057D6A0.m_timerShown = 1;
            } else {
                lbl_8057D6A0.m_timerShown = 0;
            }
        } else {
            lbl_8057D6A0.m_timerShown = 0;
        }
    }
}

// fn_8016DDC4: is flag set
u8 UnkMissionManager_8016D89C::fn_8016DDC4(int player) {
    if (lbl_8057D6A0.field_0xB1) {
        return false;
    }
    if (player == 1) {
        return true;
    }
    if (m_missions[player].get() != 0) {
        return m_missions[player]->GetFlag();
    }
    return false;
}

} // namespace Mission

/* Clears the first goal mission still running (a timer goal mission first); returns whether one
 * was cleared. */
extern "C" bool fn_8016DA34(Mission::UnkMissionManager_8016D89C *manager) {
    std::vector<boost::shared_ptr<Mission::Mission> > goals;
    goals.clear();
    goals.reserve(3);
    for (int i = 0; i < 3; i++) {
        if (manager->m_missions[i].get() != 0 &&
            (manager->m_missions[i]->vf_0x0C() == 5 || manager->m_missions[i]->vf_0x0C() == 1)) {
            goals.push_back(manager->m_missions[i]);
        }
    }
    typedef std::vector<boost::shared_ptr<Mission::Mission> >::iterator Iterator;
    for (Iterator it = goals.begin(); it != goals.end(); ++it) {
        if ((*it)->vf_0x0C() == 5 && !(*it)->IsState(2)) {
            fn_8016B2A4(it->get());
            return true;
        }
    }
    for (Iterator it2 = goals.begin(); it2 != goals.end(); ++it2) {
        if ((*it2)->vf_0x0C() == 1) {
            fn_8016B2A4(it2->get());
            return true;
        }
    }
    return false;
}

namespace Mission {

// fn_8016D9D8: check all failed
void UnkMissionManager_8016D89C::fn_8016D9D8() {
    for (int i = 0; i < 3; i++) {
        if (m_missions[i].get() != 0 && m_missions[i]->m_state != 2) {
            return;
        }
    }
    fn_80175EEC(fn_80074470(), 0xF, 0);
}

void UnkMissionManager_8016D89C::fn_8016D974(float dt) {
    for (int i = 0; i < 3; i++) {
        if (m_missions[i].get() != 0) {
            m_missions[i]->fn_8016B1D0(dt);
        }
    }
}

void UnkMissionManager_8016D89C::fn_8016D89C() {
    m_stage = -1;
    for (int i = 0; i < 3; i++) {
        m_missions[i].reset();
    }
    fn_80336FD0(lbl_8057D6A0.m_timer);
    m_task = 0;
}

} // namespace Mission

#include <vector_impl>

const char *Mission::MissionManagerTask::lbl_805E67D8 = "MissionManagerTask";

/* Not called anywhere: the linker strips it from the game. It creates the task's RTTI records
 * where retail has them, the name "Task" first in .sdata2 (see Game/TrigerCounter.cpp). */
const std::type_info &TaskTypes(int i) {
    if (i == 0) {
        return typeid(Task);
    }
    return typeid(Mission::MissionManagerTask);
}
