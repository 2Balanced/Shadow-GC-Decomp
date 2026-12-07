/* The pad manager (Sonicteam::System::Peripheral; class name unknown): four pads and the
 * IManagerImp that reads them (Game/ManagerImpGc.cpp on the GameCube). Every frame it turns the
 * reads into each pad's state: buttons held, pressed and released, and the two sticks with their
 * dead zone taken out, scaled to -1..1. Game/CameraModeMtnViewer.cpp keeps it as a function-local
 * static (fn_80009208). Other units call its functions by their fn_ names, so they keep them; the
 * file, class and member names are inferred. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first).
 *
 * fn_8040D9EC (the read) took waves 39 to 45 (probes/Game_SonicteamPadManager_W4*.py, about 500
 * shapes: declaration orders, inline readers, every optimizer pragma alone and in pairs). Wave 46
 * (agent g1, read with build/t's allocator trace of wave 44): the state pointer was merged into the
 * address temporary of states[i], which ranks above every declared local, so the state took r3
 * first; retail colours status, buttons, old, state and changed in that order, the state as a
 * declared local. With `#pragma opt_common_subs off` the state stays a local of its own, the
 * default case reads through it (`state->m_state`: the optimizer keeps all three loads and the
 * code generator's value numbering drops the two in the single-predecessor cases, which is
 * retail's lone reload), and the changed bits declared at the top of the function take the last
 * volatile register (probes/Game_SonicteamPadManager_W46g1*.py). */
#include <algorithm>

#include "Game/SonicteamPeripheral.h"
#include <dolphin/types.h>
#include "size_assert.h"

using namespace Sonicteam::System::Peripheral;

struct UnkPadManager_8040DC5C {
    UnkPadManager_8040DC5C();
    ~UnkPadManager_8040DC5C();

    /* 0x00 */ UnkPad_8040DB6C m_pads[4];
    /* 0xB0 */ u32 m_count;
    /* 0xB4 */ std::auto_ptr<IManagerImp> m_imp;
};
SIZE_ASSERT(UnkPadManager_8040DC5C, 0xB8);

extern "C" {
float fn_8000FEE4(float x); /* square root */
void fn_8040DE1C(s16 *x, s16 *y, s16 range, s16 deadZone);
void fn_8040DD60(UnkPadStick_8040DD24 *stick, s16 deadZone, s16 range);
u32 fn_8040DB78(UnkPadManager_8040DC5C *manager);
void fn_8040D9EC(UnkPadManager_8040DC5C *manager);
void fn_8040D8DC(UnkPadManager_8040DC5C *manager, std::auto_ptr<IManagerImp> &imp);
}

/* The most pads the manager reads. */
// lbl_805EDD38: max pads
static u32 lbl_805EDD38 = 4;

/* Takes the dead zone out of a stick's raw position and limits it to range (name inferred). */
void fn_8040DE1C(s16 *px, s16 *py, s16 range, s16 deadZone) {
    int x = *px;
    int y = *py;
    if (-deadZone < x && x < deadZone) {
        x = 0;
    } else if (x > 0) {
        x -= deadZone;
    } else {
        x += deadZone;
    }
    if (-deadZone < y && y < deadZone) {
        y = 0;
    } else if (y > 0) {
        y -= deadZone;
    } else {
        y += deadZone;
    }
    int lengthSq = x * x + y * y;
    if (range * range < lengthSq) {
        int length = fn_8000FEE4(lengthSq);
        x = x * range / length;
        y = y * range / length;
    }
    *px = x;
    *py = y;
}

/* Sets a stick's position from its raw one (name inferred). */
void fn_8040DD60(UnkPadStick_8040DD24 *stick, s16 deadZone, s16 range) {
    s16 x = stick->m_rawX;
    s16 y = stick->m_rawY;
    fn_8040DE1C(&x, &y, range, deadZone);
    stick->x = (float)x / (float)range;
    stick->y = (float)y / (float)range;
}

UnkPadState_8040DD24::UnkPadState_8040DD24() {
    m_down = 0;
    m_up = 0;
    m_pressed = 0;
    m_released = 0;
    m_stick.x = 0.0f;
    m_stick.y = 0.0f;
    m_stick.m_rawX = 0;
    m_stick.m_rawY = 0;
    m_subStick.x = 0.0f;
    m_subStick.y = 0.0f;
    m_subStick.m_rawX = 0;
    m_subStick.m_rawY = 0;
}

void UnkPadState_8040DD24::fn_8040DCE8() {
    m_down = m_up = m_pressed = m_released = 0;
    m_stick.x = m_stick.y = 0.0f;
    m_stick.m_rawX = m_stick.m_rawY = 0;
    m_subStick.x = m_subStick.y = 0.0f;
    m_subStick.m_rawX = m_subStick.m_rawY = 0;
}

UnkPadManager_8040DC5C::UnkPadManager_8040DC5C() : m_count(0) {}

UnkPadManager_8040DC5C::~UnkPadManager_8040DC5C() {}

/* The number of pads read (name inferred). */
u32 fn_8040DB78(UnkPadManager_8040DC5C *manager) {
    return manager->m_count;
}

/* A pad (name inferred). */
UnkPad_8040DB6C *fn_8040DB6C(void *object, u32 index) {
    UnkPadManager_8040DC5C *manager = (UnkPadManager_8040DC5C *)object;
    return &manager->m_pads[index];
}

/* Reads the pads (name inferred). */
#pragma opt_common_subs off
void fn_8040D9EC(UnkPadManager_8040DC5C *manager) {
    u32 changed;
    UnkPadState_80358938 states[4];
    UnkStickRange_80358908 range;
    if (manager->m_imp->vf_0x14(states, manager->m_count)) {
        for (u32 i = 0; i < manager->m_count; i++) {
            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            UnkPadState_80358938 *state = &states[i];
            s32 status = pad->m_status;
            switch (state->m_state) {
            case 0: {
                pad->m_status = state->m_state;
                u32 buttons = state->m_buttons;
                u32 old = pad->m_state.m_down;
                pad->m_state.m_down = buttons;
                pad->m_state.m_up = ~buttons;
                if (status != 0) {
                    pad->m_state.m_released = 0;
                    pad->m_state.m_pressed = 0;
                } else {
                    changed = old ^ buttons;
                    pad->m_state.m_pressed = buttons & changed;
                    pad->m_state.m_released = old & changed;
                }
                pad->m_state.m_stick.m_rawX = state->m_stick[0];
                pad->m_state.m_stick.m_rawY = state->m_stick[1];
                pad->m_state.m_subStick.m_rawX = state->m_substick[0];
                pad->m_state.m_subStick.m_rawY = state->m_substick[1];
                manager->m_imp->fn_80358908(i, &range);
                fn_8040DD60(&pad->m_state.m_stick, range.m_deadZone[0], range.m_range[0]);
                fn_8040DD60(&pad->m_state.m_subStick, range.m_deadZone[1], range.m_range[1]);
                break;
            }
            case 2:
                pad->m_status = 0;
                break;
            case 3:
                pad->m_status = state->m_state;
                pad->m_state.m_released = 0;
                pad->m_state.m_pressed = 0;
                break;
            default:
                pad->m_status = state->m_state;
                pad->m_state.fn_8040DCE8();
                break;
            }
        }
    }
}

#pragma opt_common_subs reset
/* Installs the implementation and counts its pads (name inferred). */
void fn_8040D8DC(UnkPadManager_8040DC5C *manager, std::auto_ptr<IManagerImp> &imp) {
    manager->m_imp = imp;
    if (manager->m_imp.get() != 0) {
        u32 count = manager->m_imp->fn_80358AE8();
        manager->m_count = std::min(count, lbl_805EDD38);
    } else {
        manager->m_count = 0;
    }
}
