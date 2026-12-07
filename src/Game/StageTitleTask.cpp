/* StageTitleTask (class name from RTTI) and the stage title it plays: the CSD project
 * "csdFiles/stageTitle/StageTitle<stage><language>.txd" shown when a stage starts. The title
 * object is a singleton (fn_801E67EC returns it; Game/StageManager.cpp owns its storage) and the
 * task only advances it once per frame. File name from the class; all member names and the names
 * marked "(name inferred)" are not original. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). */
#include "Game/PjsCsd.h"
#include "Game/Render.h"
#include "Game/Task.h"
#include "Game/TBGRead.h"
#include <dolphin/types.h>
#include <stdio.h>
#include <string.h>
#include "size_assert.h"

/* The game state (struct name unknown; as far as this unit reads it, see Game/Mission.cpp). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x58];
    /* 0x058 */ s32 m_language; /* indexes lbl_8051D528 (meaning inferred) */
    /* 0x05C */ u8 field_0x5C[0xB1 - 0x5C];
    /* 0x0B1 */ u8 field_0xB1; /* no stage title while set (meaning unknown) */
    /* 0x0B2 */ u8 field_0xB2[0x150 - 0xB2];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;
extern const char *const lbl_8051D528[];

extern "C" {
/* Unloads the project (behaviour inferred). */
void fn_8003E490(TPjsCsd &csd);
/* Loads the project from the files under dir (behaviour inferred). */
bool fn_8003F938(TPjsCsd &csd, const char *dir, const char *path);
}

/* The stage title (class name unknown; Game/StageManager.cpp declares it under this name). */
class UnkObject_801E67EC {
  public:
    UnkObject_801E67EC();

    /* Loads the title of stage (name inferred). */
    bool fn_80208F04(int stage);
    /* Advances and draws the title; false while nothing is loaded (name inferred). */
    bool fn_80208E5C();
    /* Starts showing the loaded title (name inferred). */
    void fn_80208DD4();
    /* Unloads the title and ends its task (name inferred). */
    void fn_80208D84();

    /* 0x00 */ TPjsCsd m_csd;
    /* 0x54 */ s32 m_state; /* 0 none, 1 loaded, 2 to show, 3 shown, 4 loading */
    /* 0x58 */ Task *m_task;
};
SIZE_ASSERT(UnkObject_801E67EC, 0x5C);

extern "C" UnkObject_801E67EC *fn_801E67EC(void);

/* Whether file path exists (name inferred; see Game/PjsEventActionManager.cpp). The check takes
 * the path alone, as Game/TBGRead.h declares it: the unit's earlier copy of the file system passed
 * the file system as a second argument, and that copy gave this one interference neighbour too
 * many in Load (wave 52; the same fix closed PjsEventActionManager's FindScenes). */
inline bool FileExists(const char *path) {
    UnkFileSystem_800371D8 *fileSystem = fn_800371D8();
    return fileSystem->m_exists(path);
}

class StageTitleTask : public Task {
  public:
    StageTitleTask(UnkRenderOwner_80046178 *owner) : Task((Task *)owner->field_0x3C) {
        m_name = "StageTitleTask";
    }
    virtual ~StageTitleTask();
    virtual void Tick(float dt);
};
SIZE_ASSERT(StageTitleTask, 0x28);

/* NonMatching: GC/2.7 gives `this` r31 and the string pool base r30; retail has them the other
 * way round (14 register operands differ). About fifteen source shapes were tried (an alias of
 * m_csd by reference or pointer, the strings named ahead of their use). The load's success is
 * the taken branch, as retail has it. Wave 40 (probes/Game_StageTitleTask_W40*.py, 18 forms):
 * the body in an inline function (never inlined), a copy of this, loops of one pass around this,
 * the format or the whole body, inline accessors for m_csd and m_state, each string through a
 * comma expression (the lever that flips the same pair the other way in Game/GiGameOver.cpp), the
 * language suffix through an inline function: 14 rows or more. Wave 41
 * (probes/Game_StageTitleTask_W41.py, 14 shapes): copy propagation off, alone or with a named
 * copy of this (plain or const, before or after the buffer) or of stage, and each string through
 * a local with and without it: 14 rows or more. Wave 43 (probes/Game_StageTitleTask_W43p.py): none
 * of opt_common_subs, opt_loop_invariants, opt_lifetimes, opt_pointer_analysis on,
 * opt_propagation, opt_strength_reduction, opt_dead_assignments, scheduling or peephole around
 * Load, nor eleven pairs of them, changes its code at all (scheduling off: 24 rows); the
 * whole-file forms change other functions, so the pragmas are taken.
 * Wave 45 (agent t2): read with the 19-neighbour rule, `this` is set aside here and the pool base
 * is not, while retail colours the base first (neither set aside, or both). Values that would add a
 * neighbour to both (the language suffix, the load call and its directory string through inline
 * functions, the load's result or FileExists's result in a local, the language index through an
 * inline getter) leave the 16 rows; FileExists written out (the file system in a local) costs an
 * instruction (18 rows) and with it called twice 28.
 * Wave 46 (agent g1, build/t's allocator trace of wave 44, probes/Game_StageTitleTask_W46g1.py):
 * this has exactly 29 interference neighbours (K = 29: 12 physical registers, the stage's copy,
 * the file system's call-result copy and the inline's local, which are coalesced into r4) and is
 * set aside; with 28 it would be pushed in the first pass and the pool base, pushed after it,
 * would take r31. The base's own 27 differ from this's by the base's lis, the base itself and
 * the final m_state store's constant. A member Exists inside FileExists drops both copies but
 * leaves FileExists out of line (4 instructions fewer); the file system through a const local,
 * a split declaration, a function-pointer local, a parameter, a default argument, an inline
 * getter, an assignment in the condition or a register local keeps 29 or changes the code.
 * Wave 47 (agent g1): a colouring simulator on the traced graph confirms that one coalesced
 * neighbour fewer for this (28) is the only single change that gives retail's registers (or this
 * numbered between the base's lis and the base, which a parameter cannot be); the member Exists
 * called on the call result keeps the same three copies (its this is an inline parameter).
 * Wave 49 (agent g3, probes/Game_StageTitleTask_W49g3.py): colsim still asks for exactly one
 * coalesced neighbour fewer on this. A reference return, &*call, &call[0], call + 0, a u32 return
 * cast to the pointer, a reference local and the file system set in Load by a comma expression or
 * a statement keep 14 rows (16 for the last two: the call result is then a node of its own in r0,
 * still a neighbour). Test functions (build/t) show every spelling that keeps one bl gives the
 * call result's copy plus the local's or the inline parameter's.
 * Wave 52 (agent G4, probes/Game_StageTitleTask_W52G4.py): colsim's other single fix, the pool base
 * with two more neighbours, is not reached by passing one to three of the strings through an
 * inline identity function (14 rows, or 19 with its parameter written to).
 */
bool UnkObject_801E67EC::fn_80208F04(int stage) {
    char path[0x80];
    if (m_state != 0) {
        return false;
    }
    m_state = 4;
    if (lbl_8057D6A0.field_0xB1 != 0) {
        return false;
    }
    sprintf(path, "csdFiles/stageTitle/StageTitle%04d%s.txd", stage,
            lbl_8051D528[lbl_8057D6A0.m_language]);
    if (!FileExists(path)) {
        return false;
    }
    if (fn_8003F938(m_csd, "csdFiles/stageTitle/StageTitle", path)) {
        strcpy(m_csd.m_sceneName, "StageTitle");
        fn_8003E414(m_csd, 1, 1);
        fn_8003E414(m_csd, 2, 0);
        fn_8003FB10(m_csd);
        m_state = 1;
        fn_8003FE2C(m_csd);
        return true;
    }
    return false;
}

bool UnkObject_801E67EC::fn_80208E5C() {
    switch (m_state) {
    case 0:
        return false;
    case 1:
        fn_8003FE2C(m_csd);
        fn_8003FDF4(m_csd);
        break;
    case 2:
        fn_8003FB10(m_csd);
        m_state = 3;
    case 3:
        if (!m_csd.m_playing) {
            fn_80208D84();
        } else {
            fn_8003FE2C(m_csd);
            fn_8003FDF4(m_csd);
        }
        break;
    case 4:
        break;
    }
    return true;
}

void UnkObject_801E67EC::fn_80208DD4() {
    if (m_state != 0) {
        m_state = 2;
        if (m_task == 0) {
            m_task = new StageTitleTask(fn_80046178());
        }
    }
}

void UnkObject_801E67EC::fn_80208D84() {
    fn_8003E490(m_csd);
    m_state = 0;
    if (m_task != 0) {
        m_task->m_flags |= 1;
        m_task = 0;
    }
}

UnkObject_801E67EC::UnkObject_801E67EC() {
    m_state = 0;
}

StageTitleTask::~StageTitleTask() {}

void StageTitleTask::Tick(float dt) {
    fn_801E67EC()->fn_80208E5C();
}
