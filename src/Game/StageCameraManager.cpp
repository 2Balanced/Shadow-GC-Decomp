/* PJSCamera::StageCameraManager (class name and base from RTTI; Game/StageCameraManager.h) and its
 * state (class name unknown): the camera of a player on the stage. The state keeps the camera
 * areas of the stage's set data (Game/SetCameraData.h), the external requests other code makes
 * (ExternalCameraRequest, newest first) and a slot with the default, area and external camera
 * modes; it is in one of five states (none, default, area, external, and one the stage action
 * state 9 forces) and requests the matching mode on the player's camera unit whenever the state
 * changes. While the camera stick is used it requests a general mode of its own over them
 * (UnkCameraHandle_801CF664). File name from the class; other names are inferred. Definitions are
 * in reverse address order (deferred inlining emits functions last-defined first).
 *
 * ChangeState's saved registers (wave 44; the unit links with them). Retail keeps the mode pointer
 * of the two handle tests in r26, the register of the request flags; written with the area's
 * flags as locals of the function it came out in r27 in every spelling of waves 39 to 43 (their
 * probe tables are probes/Game_StageCameraManager*.py). GC/2.7 colours the values that cross calls
 * in a fixed order (docs/research-notes.md, "How GC/2.7 colours saved registers"): the locals of
 * expanded inline functions first, then the results of expanded one-expression inline functions
 * (the mode pointer is one: shared_ptr's operator->), then the function's own locals in
 * declaration order, and each takes the lowest saved register that is free among those already
 * in use. For the pointer to find r26 in use, the area's flag word (r27) and the flags made from
 * it (r26) have to be coloured ahead of it, so they are an inline function's locals:
 * AreaRequestFlags, which the slot's GetFlags expands too. With that, case 1 declares its flags
 * ahead of the blend kind (the flags then take r26, the kind r27 and the blend r31). */
#define MSL_LIST_ACCESSORS
#define MSL_LIST_VIBRATION
#define MSL_FUNCTIONAL_BINDERS
#define MSL_LIST_PUSH_FRONT
#include <iterator>
#include <functional>
#include <list>

#include "Game/StageCameraManager.h"
#include "Game/CameraManagerUnit.h"
#include "Game/CameraModeUser.h"
#include "Game/CameraState.h"
#include "Game/CharInfo.h"
#include "Game/ExternalCameraRequest.h"
#include "Game/MathTypes.h"
#include "Game/PJSCameraTargetInfo.h"
#include "Game/PtrVector.h"
#include "Game/SetCameraData.h"
#include "Game/StageAction.h"
#include "Game/StageCameraList.h"
#include "Game/StageCameraPostProcess.h"
#include "Game/Task.h"
#include "boost/scoped_ptr.hpp"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

using PJSCamera::ExternalCameraRequest;
using PJSCamera::PJSCameraTargetInfo;
using PJSCamera::StageCameraManager;
using PJSCamera::StageCameraPostProcess;
using SonicteamUSA::System::Camera::CameraMode;
using SonicteamUSA::System::Camera::CameraRequest;

/* The camera manager (class name unknown; see Game/CameraManagerUnit.h). */
class UnkCameraManager_80009548;

/* The game state block in .bss (only the member used here; see Game/CityBombBig.cpp). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x125];
    /* 0x125 */ u8 field_0x125; /* selects the flag bit of the areas in play (meaning unknown) */
    /* 0x126 */ u8 field_0x126[0x150 - 0x126];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;

extern "C" {
/* The camera manager, the target a screen's camera follows, the placement of a screen's camera
 * unit (its eye first) and a call whose meaning is unknown (behaviour inferred). */
UnkCameraManager_80009548 *fn_80009548(void);
const PJSCameraTargetInfo *fn_801C0B98(UnkCameraManager_80009548 *manager, int index);
const Vec3f *fn_80010244(UnkCameraManager_80009548 *manager, int index);
void fn_8000D534(UnkCameraManager_80009548 *manager, int arg1);

/* A player's character (see Game/VibrationManagerUnit.cpp). */
boost::weak_ptr<CharInfo> fn_800A8C54(UnkCharaList_80074194 *list, int player);

/* Camera modes and requests (see Game/CameraManagerUnit.cpp; the mode is passed by value here):
 * a mode of a kind with arguments for a screen, a request of a mode with a priority, a blend and
 * flags, and releasing either; a request's blend changed (behaviour inferred). */
boost::shared_ptr<CameraMode> fn_8026F6A4(int kind, const UnkCameraModeArgs_8000EBB0 *args,
                                          int player);
void fn_8026F684(boost::shared_ptr<CameraMode> *mode);
boost::shared_ptr<CameraRequest> fn_8026F464(boost::shared_ptr<CameraMode> mode, int priority,
                                             int blendKind, const UnkCameraBlend_8000B2C0 *blend,
                                             u32 flags);
void fn_8026F444(boost::shared_ptr<CameraRequest> *request);
void fn_8000EC44(CameraRequest *request, int blendKind, const UnkCameraBlend_8000B2C0 *blend);

/* A 32-bit flag word: set up, clear all, set, clear and test bit (see Game/ArkCannon.cpp). */
u32 *fn_8000AAEC(u32 *flags, u32 value);
void fn_80014E10(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_80014E34(const u32 *flags, int bit);
/* A bit of a word array (see Game/PlayerPostManager.cpp). */
bool fn_8006CD78(const u32 *bits, int bit);

/* A camera mode's look vector (its placement comes first; see Game/CameraModeGeneral.cpp) and the
 * angle between two vectors. */
Vec3f fn_8000A3BC(const CameraMode *mode);
float fn_8040F8FC(const Vec3f *a, const Vec3f *b);
}

extern const float lbl_805FAD38; /* pi */
/* A zero field of view and window (meaning inferred). */
extern const float lbl_805F1708;
extern UnkVec2f_8000A9E8 lbl_805EDFA8;

/* A 32-bit flag word set up through its out-of-line constructor (fn_8000AAEC; see
 * Game/CameraModeGeneral.cpp). */
struct UnkFlags_8000AAEC {
    UnkFlags_8000AAEC(u32 value) {
        fn_8000AAEC(&m_bits, value);
    }
    void Clear() {
        fn_80014E10(&m_bits);
    }
    void Set(int bit) {
        fn_80014E1C(&m_bits, bit);
    }
    void Reset(int bit) {
        fn_8006127C(&m_bits, bit);
    }
    bool Test(int bit) {
        return fn_80014E34(&m_bits, bit);
    }

    u32 m_bits;
};

/* Whether v is (nearly) the zero vector (as in Game/CameraModeGeneral.cpp). */
inline bool IsNearZero(const Vec3f &v) {
    return v.x * v.x + v.y * v.y + v.z * v.z < 0.0001f;
}

inline bool IsNearZero(const UnkVec2f_8000A9E8 &v) {
    return v.x * v.x + v.y * v.y < 0.0001f;
}

/* The request flags an area's flags stand for (name inferred): bit 5 gives 1, bit 7 gives 4 and
 * bit 8 gives 8. The slot's GetFlags and ChangeState both expand it; ChangeState's saved registers
 * (the flags' address above the flags, both above the mode pointers of the handle tests) only come
 * out as retail's when these two are an inline function's locals, see the header comment. The
 * bit test is called directly: through UnkSetCameraFlags_801C7E80::Test, itself inline, the function is not
 * expanded (-inline level=1). */
inline u32 AreaRequestFlags(const UnkSetCameraData_801C7D58 *data) {
    u32 flags = 0;
    const UnkSetCameraFlags_801C7E80 &areaFlags = data->m_flags;
    if (fn_80014E34(&areaFlags.m_bits, 5)) {
        flags |= 1;
    }
    if (fn_80014E34(&areaFlags.m_bits, 7)) {
        flags |= 4;
    }
    if (fn_80014E34(&areaFlags.m_bits, 8)) {
        flags |= 8;
    }
    return flags;
}

/* The camera modes a stage camera chooses from (class name unknown; 0x3C bytes, constructor
 * 0x801C9200): the default mode, the mode of the area the player is in and an external mode, each
 * with its blend and request flags. The state says which one is in use (0 default, 1 area, 2
 * external). */
class UnkStageCameraSlot_801C9200 {
  public:
    UnkStageCameraSlot_801C9200();
    ~UnkStageCameraSlot_801C9200();
    void fn_801C9110(const UnkSetCameraData_801C7D58 *data, int player);
    // fn_801C9018: set external
    void fn_801C9018(boost::shared_ptr<CameraMode> mode, int blendKind,
                     const UnkCameraBlend_8000B2C0 *blend, u32 flags, int option);
    void fn_801C8F9C();
    void fn_801C8F54();
    bool fn_801C8E9C(boost::shared_ptr<CameraMode> mode);
    // fn_801C8E14: set default
    void fn_801C8E14(const boost::shared_ptr<CameraMode> &mode, int blendKind,
                    const UnkCameraBlend_8000B2C0 *blend, u32 flags);
    boost::shared_ptr<CameraMode> fn_801C8DC4() const;
    int fn_801C8D94() const;
    const UnkCameraBlend_8000B2C0 *fn_801C8D64() const;
    u32 fn_801C8CC4() const;

    const UnkSetCameraData_801C7D58 *GetAreaData() const {
        return m_areaData;
    }
    void ClearExternal() {
        fn_8026F684(&m_externalMode);
        m_externalBlendKind = -1;
        if (m_externalBlend != 0) {
            delete m_externalBlend;
            m_externalBlend = 0;
        }
    }
    void ClearArea() {
        fn_8026F684(&m_areaMode);
        m_areaData = 0;
        if (m_state == 1) {
            m_state = 0;
        }
    }

    /* 0x00 */ s32 m_state;
    /* 0x04 */ boost::shared_ptr<CameraMode> m_defaultMode;
    /* 0x0C */ s32 m_defaultBlendKind;
    /* 0x10 */ const UnkCameraBlend_8000B2C0 *m_defaultBlend;
    /* 0x14 */ u32 m_defaultFlags;
    /* 0x18 */ boost::shared_ptr<CameraMode> m_areaMode;
    /* 0x20 */ const UnkSetCameraData_801C7D58 *m_areaData;
    /* 0x24 */ boost::shared_ptr<CameraMode> m_externalMode;
    /* 0x2C */ s32 m_externalBlendKind;
    /* 0x30 */ UnkCameraBlend_8000B2C0 *m_externalBlend; /* a copy the slot owns */
    /* 0x34 */ u32 m_externalFlags;
    /* 0x38 */ s32 m_externalOption; /* bit 0: the camera stick leaves the mode alone */
};
SIZE_ASSERT(UnkStageCameraSlot_801C9200, 0x3C);

/* The state of a stage camera (class name unknown; Game/StageCameraManager.h). The states are 0
 * none, 1 the slot's mode (default or area of order kind), 2 an area of priority kind, 3 the
 * newest external request and 4 the stage action state 9 forces. The flags at 0x70 are set for one
 * frame: bit 0 a state change, 1 to 3 the camera stick and the target's state bit 60, 4 the forced
 * state, 5 the stick let go; those at 0x74 keep the stick's state. */
class UnkStageCamera_801CBB30 {
  public:
    UnkStageCamera_801CBB30(int player);
    ~UnkStageCamera_801CBB30();
    void fn_801CB894();
    void fn_801CB804(boost::shared_ptr<ExternalCameraRequest> request);
    void fn_801CB580(boost::shared_ptr<ExternalCameraRequest> request);
    void fn_801CB408();
    void fn_801CB394(float dt, boost::shared_ptr<CharInfo> chara);
    void fn_801CB330(float dt, boost::shared_ptr<CharInfo> chara);
    void fn_801CB174(float dt, boost::shared_ptr<CharInfo> chara);
    void fn_801CB028(float dt, boost::shared_ptr<CharInfo> chara);
    void fn_801CAFA0(boost::shared_ptr<CameraMode> mode, int blendKind,
                         const UnkCameraBlend_8000B2C0 *blend, u32 flags, int option);
    void fn_801CAF2C(boost::shared_ptr<CameraMode> mode);
    void fn_801CABEC();
    void fn_801CA9D8(float dt, boost::shared_ptr<CharInfo> chara);
    void ResetTime();
    // fn_801CA918: select area
    bool fn_801CA918(boost::shared_ptr<CharInfo> chara, int priority, bool line,
                    ExternalCameraRequest *request);
    void fn_801C9EA4(int state, UnkSetCameraArea_801C88A8 *area, ExternalCameraRequest *request);
    UnkSetCameraArea_801C88A8 *fn_801C9DF0(boost::shared_ptr<CharInfo> chara, int priority, bool line);
    UnkSetCameraArea_801C88A8 *fn_801C9D38(boost::shared_ptr<CharInfo> chara, int order, bool line);
    void fn_801C9B00();
    void fn_801C98D8();

    /* 0x00 */ s32 m_player;
    /* 0x04 */ StageCameraManager *m_manager;
    /* 0x08 */ const PJSCameraTargetInfo *m_target;
    /* 0x0C */ StageCameraPostProcess *m_postProcess;
    /* 0x10 */ UnkCameraModeHolder_801CF3C0 m_general;
    /* 0x18 */ UnkStageCameraSlot_801C9200 m_slot;
    /* 0x54 */ UnkCameraHandle_801CF664 m_handle;
    /* 0x68 */ float m_time; /* since the stick's mode was requested */
    /* 0x6C */ s32 m_state;
    /* 0x70 */ UnkFlags_8000AAEC m_flags;
    /* 0x74 */ UnkFlags_8000AAEC m_input;
    /* 0x78 */ UnkSetCameraArea_801C88A8 *m_area;
    /* 0x7C */ boost::shared_ptr<CameraRequest> m_request;
    /* 0x84 */ std::list<boost::shared_ptr<ExternalCameraRequest> > m_requests;
    /* 0x90 */ std::vector<UnkSetCameraArea_801C88A8 *> m_priorityAreas; /* by priority, highest first */
    /* 0x9C */ std::vector<UnkSetCameraArea_801C88A8 *> m_orderAreas;    /* by order */
};
SIZE_ASSERT(UnkStageCamera_801CBB30, 0xA8);

/* Deletes the state (name inferred; see checked_delete below). */
inline void DeleteStageCamera(UnkStageCamera_801CBB30 *camera) {
    delete camera;
}

namespace boost {
/* boost/shared_ptr.hpp only declares shared_ptr::reset, which the game has out of line; this unit
 * emits the copy for CameraMode (boost 1.32's definition). */
template <> inline void shared_ptr<CameraMode>::reset() {
    this_type().swap(*this);
}

/* Retail keeps boost::checked_delete<UnkStageCamera_801CBB30> out of line and the destructor at its
 * own place; this specialization gives that under GC/2.7 (see docs/research-notes.md and
 * Game/EnergyCore.cpp). */
template <> inline void checked_delete<UnkStageCamera_801CBB30>(UnkStageCamera_801CBB30 *x) {
    DeleteStageCamera(x);
}
} // namespace boost

UnkStageCamera_801CBB30::UnkStageCamera_801CBB30(int player)
    : m_player(player), m_manager(0), m_target(0), m_postProcess(0), m_general(player),
      m_handle(player), m_time(0.0f), m_state(0), m_flags(0), m_input(0), m_area(0) {}

UnkStageCamera_801CBB30::~UnkStageCamera_801CBB30() {
    fn_801C98D8();
    fn_801CE760(fn_80099954(), m_manager);
}

void UnkStageCamera_801CBB30::fn_801CB894() {
    if (m_state != 3) {
        fn_8000D534(fn_80009548(), 0);
        fn_801C9EA4(0, 0, 0);
    }
}

void UnkStageCamera_801CBB30::fn_801CB804(boost::shared_ptr<ExternalCameraRequest> request) {
    m_requests.push_front(request);
    fn_801C9EA4(3, 0, 0);
}

void UnkStageCamera_801CBB30::fn_801CB580(boost::shared_ptr<ExternalCameraRequest> request) {
    m_requests.remove(request);
    if (m_requests.empty()) {
        boost::shared_ptr<CharInfo> chara = fn_800A8C54(fn_80074194(), m_player).lock();
        if (chara.get() != 0) {
            if (!fn_801CA918(chara, -1, false, request.get())) {
                fn_801C9EA4(1, 0, request.get());
            }
        } else {
            fn_801C9EA4(0, 0, request.get());
        }
    } else {
        fn_801C9EA4(3, 0, request.get());
    }
}

// fn_801CB408: check input
void UnkStageCamera_801CBB30::fn_801CB408() {
    if (fn_80074470()->m_prevState == 9) {
        if (m_state != 4) {
            m_flags.Set(4);
            fn_801C9EA4(4, 0, 0);
        }
        return;
    }
    if (fn_8006CD78(m_target->field_0x40.m_words, 60)) {
        m_flags.Set(1);
        m_flags.Set(3);
        if (!m_input.Test(0)) {
            if (m_handle.m_active) {
                m_input.Set(1);
            }
            m_input.Set(0);
        }
    } else if (!IsNearZero(m_target->field_0x4C)) {
        m_flags.Set(1);
        m_flags.Set(2);
        m_input.Reset(0);
    } else if (m_input.Test(0)) {
        if (!m_input.Test(1) && m_state != 4) {
            m_flags.Set(5);
        }
        m_input.Reset(0);
        m_input.Reset(1);
    }
}

// fn_801CB394: update none
void UnkStageCamera_801CBB30::fn_801CB394(float dt, boost::shared_ptr<CharInfo> chara) {
    if (!fn_801CA918(chara, -1, false, 0)) {
        fn_801C9EA4(1, 0, 0);
    }
}

// fn_801CB330: update external
void UnkStageCamera_801CBB30::fn_801CB330(float dt, boost::shared_ptr<CharInfo> chara) {
    fn_801CABEC();
    fn_801CA9D8(dt, chara);
}

// fn_801CB174: update default
void UnkStageCamera_801CBB30::fn_801CB174(float dt, boost::shared_ptr<CharInfo> chara) {
    if (m_slot.m_state == 1) {
        bool inside = false;
        if (m_area != 0) {
            inside = m_area->fn_801C88A8(chara, m_target, false);
        }
        if (inside) {
            fn_801CA918(chara, m_area->m_data->m_priority + 1, true, 0);
        } else if (!fn_801CA918(chara, -1, true, 0)) {
            if (fn_801C9D38(chara, 1, true)) {
                m_slot.fn_801C8F54();
                fn_801C9EA4(1, 0, 0);
            }
        }
    } else {
        fn_801CA918(chara, -1, true, 0);
    }
    fn_801CABEC();
    fn_801CA9D8(dt, chara);
}

// fn_801CB028: update area
void UnkStageCamera_801CBB30::fn_801CB028(float dt, boost::shared_ptr<CharInfo> chara) {
    bool inside;
    if (m_area->m_data->m_shape.m_kind != 4) {
        inside = m_area->fn_801C88A8(chara, m_target, false);
    } else {
        inside = true;
    }
    if (inside) {
        fn_801CA918(chara, m_area->m_data->m_priority + 1, true, 0);
    } else if (!fn_801CA918(chara, -1, true, 0)) {
        fn_801C9EA4(1, 0, 0);
    }
    fn_801CABEC();
    fn_801CA9D8(dt, chara);
}

void UnkStageCamera_801CBB30::fn_801CAFA0(boost::shared_ptr<CameraMode> mode, int blendKind,
                                              const UnkCameraBlend_8000B2C0 *blend, u32 flags,
                                              int option) {
    m_slot.fn_801C9018(mode, blendKind, blend, flags, option);
    if (m_state == 1) {
        fn_801C9EA4(1, 0, 0);
    }
}

void UnkStageCamera_801CBB30::fn_801CAF2C(boost::shared_ptr<CameraMode> mode) {
    if (m_slot.fn_801C8E9C(mode) && m_state == 1) {
        fn_801C9EA4(1, 0, 0);
    }
}

// fn_801CABEC: update handle
void UnkStageCamera_801CBB30::fn_801CABEC() {
    if (!m_flags.Test(1)) {
        return;
    }
    if (!m_handle.m_active) {
        switch (m_state) {
        case 2:
            if (m_area != 0) {
                if (m_area->m_data->m_flags.Test(3)) {
                    return;
                }
                if (m_area->m_data->m_modeKind == m_handle.m_mode->vf_0x08()) {
                    m_handle.m_active = true;
                } else {
                    m_handle.fn_801CF558();
                    m_flags.Set(0);
                }
            }
            break;
        case 1:
            if (m_slot.m_state == 1) {
                const UnkSetCameraData_801C7D58 *data = m_slot.GetAreaData();
                if (data->m_flags.Test(3)) {
                    return;
                }
                if (data->m_modeKind == m_handle.m_mode->vf_0x08()) {
                    m_handle.m_active = true;
                } else {
                    m_handle.fn_801CF558();
                    m_flags.Set(0);
                }
            }
            if (m_slot.m_state == 2 && (m_slot.m_externalOption & 1)) {
                return;
            }
            {
                boost::shared_ptr<CameraMode> mode = m_slot.fn_801C8DC4();
                if (mode->vf_0x08() == m_handle.m_mode->vf_0x08()) {
                    m_handle.m_active = true;
                } else {
                    m_handle.fn_801CF558();
                    m_flags.Set(0);
                }
            }
            break;
        case 3: {
            boost::shared_ptr<ExternalCameraRequest> top = m_requests.front();
            if (top.get() != 0 && (top->m_flags & 1)) {
                if (m_request->fn_801CA8B0()->vf_0x08() == m_handle.m_mode->vf_0x08()) {
                    m_handle.m_active = true;
                } else {
                    m_handle.fn_801CF558();
                    m_flags.Set(0);
                }
            }
            break;
        }
        }
    }
    if (m_handle.m_active) {
        u32 flags = 0;
        if (m_flags.Test(2)) {
            flags |= 1;
        }
        if (m_flags.Test(3)) {
            flags |= 2;
        }
        if (m_handle.fn_801CA8A0()) {
            m_handle.m_mode->vf_0x18(flags);
        } else {
            m_request->fn_801CA8B0()->vf_0x18(flags);
        }
        m_time = 0.0f;
    }
}

// fn_801CA9D8: update handle time
void UnkStageCamera_801CBB30::fn_801CA9D8(float dt, boost::shared_ptr<CharInfo> chara) {
    if (m_handle.m_active && m_time <= 2.0f) {
        m_time += dt;
    }
    if (m_handle.fn_801CA8A0() && !m_flags.Test(0)) {
        if (m_time > 2.0f && !IsNearZero(chara->field_0x18)) {
            Vec3f handleLook;
            fn_800091EC(&handleLook, &(const Vec3f &)fn_8000A3BC(m_handle.m_mode.get()));
            Vec3f requestLook;
            fn_800091EC(&requestLook, &(const Vec3f &)fn_8000A3BC(m_request->fn_801CA8B0().get()));
            Vec3f a;
            Vec3f b;
            fn_800091D0(&a, &handleLook);
            fn_800091D0(&b, &requestLook);
            a.x = 0.0f;
            b.x = 0.0f;
            float angleX = fn_8040F8FC(&a, &b);
            fn_800091D0(&a, &handleLook);
            fn_800091D0(&b, &requestLook);
            a.y = 0.0f;
            b.y = 0.0f;
            float angleY = fn_8040F8FC(&a, &b);
            if (angleX < 20.0f * (lbl_805FAD38 / 180.0f) &&
                angleY < 20.0f * (lbl_805FAD38 / 180.0f)) {
                UnkCameraBlend_8000B2C0 blend(2.0f);
                fn_8000EC44(m_request.get(), 2, &blend);
                m_handle.fn_801CF520();
                m_time = 0.0f;
                m_flags.Set(0);
                return;
            }
        }
        if (m_flags.Test(5)) {
            m_handle.fn_801CF520();
            m_time = 0.0f;
            m_flags.Set(0);
        }
    }
}

/* Never called (the linker drops it). The game's constant pool has 0.0f before UpdateHandleTime's
 * constants, so a function using it was compiled between UpdateHandleTime and ChangeState; name
 * and body are inferred. */
void UnkStageCamera_801CBB30::ResetTime() {
    m_time = 0.0f;
}

bool UnkStageCamera_801CBB30::fn_801CA918(boost::shared_ptr<CharInfo> chara, int priority,
                                         bool line, ExternalCameraRequest *request) {
    UnkSetCameraArea_801C88A8 *area = fn_801C9DF0(chara, priority, line);
    if (area != 0) {
        if (area != m_area) {
            if (area->m_data->m_priority == -1) {
                fn_801C9EA4(1, area, request);
            } else {
                fn_801C9EA4(2, area, request);
            }
        }
        return true;
    }
    return false;
}

void UnkStageCamera_801CBB30::fn_801C9EA4(int state, UnkSetCameraArea_801C88A8 *area,
                                          ExternalCameraRequest *request) {
    fn_8026F444(&m_request);
    switch (m_state) {
    case 3:
        if (request != 0 && (request->m_flags & 4)) {
            m_postProcess->m_enabled = true;
        }
        break;
    case 0:
        m_postProcess->m_enabled = true;
        break;
    }
    switch (state) {
    case 4:
        if (m_state == 3) {
            boost::shared_ptr<ExternalCameraRequest> top = m_requests.front();
            if (top->m_flags & 8) {
                boost::shared_ptr<CameraMode> mode =
                    fn_8026F6A4(lbl_805F5D18, &lbl_805812E4, m_player);
                m_request = fn_8026F464(mode, 0x15, 0, 0, 1);
                break;
            }
        }
        {
            UnkCameraModeArgs_8000EBB0 args(fn_80010244(fn_80009548(), m_player),
                                            &m_target->m_position, lbl_805F1708, &lbl_805EDFA8, 0);
            UnkCameraBlend_8000B2C0 blend(fn_8006CD78(m_target->field_0x40.m_words, 2) ? 1.0f
                                                                                       : 0.2f);
            boost::shared_ptr<CameraMode> mode = fn_8026F6A4(7, &args, m_player);
            m_request = fn_8026F464(mode, 0x15, 2, &blend, 0);
        }
        break;
    case 3: {
        boost::shared_ptr<ExternalCameraRequest> top = m_requests.front();
        if (top.get() != 0) {
            if (top->m_flags & 4) {
                m_postProcess->fn_801CCC7C();
            }
            m_request = fn_8026F464(top->fn_801CA8D0(), 0x13, top->m_blendKindIn, &top->m_blendIn, 0);
        }
        break;
    }
    case 0:
        m_slot.fn_801C8F9C();
        m_postProcess->fn_801CCC7C();
        break;
    case 1: {
        if (area != 0) {
            m_slot.fn_801C9110(area->m_data, m_player);
        }
        boost::shared_ptr<CameraMode> mode = m_slot.fn_801C8DC4();
        u32 flags = m_slot.fn_801C8CC4() | 2;
        int blendKind;
        const UnkCameraBlend_8000B2C0 *blend;
        if (m_state == 0) {
            m_request = fn_8026F464(mode, 1, 0, 0, flags | 1);
            break;
        }
        if (m_state == 3 && request != 0 && request->m_blendKindOut != -1) {
            flags |= request->m_requestFlags;
            m_request =
                fn_8026F464(mode, 1, request->m_blendKindOut, &request->m_blendOut, flags);
            break;
        }
        blendKind = m_slot.fn_801C8D94();
        blend = m_slot.fn_801C8D64();
        m_request = fn_8026F464(mode, 1, blendKind, blend, flags);
        break;
    }
    case 2: {
        boost::shared_ptr<CameraMode> mode =
            fn_8026F6A4(area->m_data->m_modeKind, &area->m_data->m_args, m_player);
        u32 flags = AreaRequestFlags(area->m_data);
        flags |= 2;
        if (m_state == 0) {
            m_request = fn_8026F464(mode, area->m_data->m_priority + 2, 0, 0, flags | 1);
            break;
        }
        if (m_state == 3 && request != 0 && request->m_blendKindOut != -1) {
            flags |= request->m_requestFlags;
            m_request = fn_8026F464(mode, area->m_data->m_priority + 2, request->m_blendKindOut,
                                    &request->m_blendOut, flags);
            break;
        }
        m_request = fn_8026F464(mode, area->m_data->m_priority + 2, area->m_data->m_blendKind,
                                &area->m_data->m_blend, flags);
        break;
    }
    }
    if (m_handle.m_active) {
        switch (state) {
        case 0:
            m_handle.fn_801CF520();
            break;
        case 3: {
            boost::shared_ptr<ExternalCameraRequest> top = m_requests.front();
            if (top.get() != 0 && m_request.get() != 0) {
                if (top->m_flags & 2) {
                    if (m_request->fn_801CA8B0()->vf_0x08() == m_handle.m_mode->vf_0x08()) {
                        if (m_handle.fn_801CA8A0()) {
                            m_handle.fn_801CF520();
                            m_handle.m_active = true;
                        }
                    } else if (!m_handle.fn_801CA8A0()) {
                        m_handle.fn_801CF558();
                    }
                } else {
                    m_handle.fn_801CF520();
                }
            }
            break;
        }
        case 2:
            if (area != 0) {
                if (area->m_data->m_flags.Test(3) || area->m_data->m_flags.Test(4)) {
                    m_handle.fn_801CF520();
                } else if (area->m_data->m_modeKind == m_handle.m_mode->vf_0x08()) {
                    if (m_handle.fn_801CA8A0()) {
                        m_handle.fn_801CF520();
                        m_handle.m_active = true;
                    }
                } else if (!m_handle.fn_801CA8A0()) {
                    m_handle.fn_801CF558();
                }
            }
            break;
        case 1:
            if (m_slot.m_state == 1) {
                const UnkSetCameraData_801C7D58 *data = m_slot.m_areaData;
                if (data->m_flags.Test(3) || data->m_flags.Test(4)) {
                    m_handle.fn_801CF520();
                } else if (data->m_modeKind == m_handle.m_mode->vf_0x08()) {
                    if (m_handle.fn_801CA8A0()) {
                        m_handle.fn_801CF520();
                        m_handle.m_active = true;
                    }
                } else if (!m_handle.fn_801CA8A0()) {
                    m_handle.fn_801CF558();
                }
            } else if (m_slot.m_state == 2 && (m_slot.m_externalOption & 1)) {
                m_handle.fn_801CF520();
            } else {
                boost::shared_ptr<CameraMode> mode = m_slot.fn_801C8DC4();
                if (mode->vf_0x08() == m_handle.m_mode->vf_0x08()) {
                    if (m_handle.fn_801CA8A0()) {
                        m_handle.fn_801CF520();
                        m_handle.m_active = true;
                    }
                } else if (!m_handle.fn_801CA8A0()) {
                    m_handle.fn_801CF558();
                }
            }
            break;
        }
    }
    m_area = area;
    m_state = state;
    m_flags.Set(0);
}

// fn_801C9DF0: find priority area
UnkSetCameraArea_801C88A8 *UnkStageCamera_801CBB30::fn_801C9DF0(boost::shared_ptr<CharInfo> chara,
                                                         int priority, bool line) {
    std::vector<UnkSetCameraArea_801C88A8 *>::iterator it = m_priorityAreas.begin();
    UnkSetCameraArea_801C88A8 *found = 0;
    for (; it != m_priorityAreas.end(); ++it) {
        UnkSetCameraArea_801C88A8 *area = *it;
        if (area->m_data->m_priority < priority) {
            break;
        }
        if (area->fn_801C88A8(chara, m_target, line)) {
            found = area;
            break;
        }
    }
    return found;
}

// fn_801C9D38: find order area
UnkSetCameraArea_801C88A8 *UnkStageCamera_801CBB30::fn_801C9D38(boost::shared_ptr<CharInfo> chara,
                                                      int order, bool line) {
    std::vector<UnkSetCameraArea_801C88A8 *>::iterator it = m_orderAreas.begin();
    UnkSetCameraArea_801C88A8 *found = 0;
    for (; it != m_orderAreas.end(); ++it) {
        UnkSetCameraArea_801C88A8 *area = *it;
        if (area->m_data->m_order < order) {
            continue;
        }
        if (area->m_data->m_order > order) {
            break;
        }
        if (area->fn_801C88A8(chara, m_target, line)) {
            found = area;
            break;
        }
    }
    return found;
}

// fn_801C9B00: setup areas
void UnkStageCamera_801CBB30::fn_801C9B00() {
    m_requests.clear();
    SetCameraDataManager *data = fn_80099954()->GetSetCameraData();
    int num = data->fn_801C9D14();
    m_priorityAreas.clear();
    m_orderAreas.clear();
    if (num > 0) {
        int bit = lbl_8057D6A0.field_0x125 ? 1 : 0;
        UnkSetCameraData_801C7D58 **it;
        UnkSetCameraData_801C7D58 **begin = data->fn_801C9CF0();
        UnkSetCameraData_801C7D58 **end = data->fn_801C9CCC();
        int priorityCount = 0;
        int orderCount = 0;
        for (it = begin; it != end; ++it) {
            if ((*it)->m_flags.Test(bit)) {
                if ((*it)->m_modeKind == 0) {
                    orderCount++;
                } else {
                    priorityCount++;
                }
            }
        }
        m_priorityAreas.reserve(priorityCount);
        m_orderAreas.reserve(orderCount);
        for (it = begin; it != end; ++it) {
            if ((*it)->m_flags.Test(bit)) {
                UnkSetCameraArea_801C88A8 *area = new UnkSetCameraArea_801C88A8(*it);
                if (area->m_data->m_modeKind == 0) {
                    m_orderAreas.push_back(area);
                } else {
                    m_priorityAreas.push_back(area);
                }
            }
        }
    }
}

// fn_801C98D8: clear areas
void UnkStageCamera_801CBB30::fn_801C98D8() {
    fn_8026F444(&m_request);
    m_area = 0;
    m_state = 0;
    std::vector<UnkSetCameraArea_801C88A8 *>::iterator it;
    for (it = m_priorityAreas.begin(); it != m_priorityAreas.end(); ++it) {
        delete *it;
    }
    m_priorityAreas.clear();
    for (it = m_orderAreas.begin(); it != m_orderAreas.end(); ++it) {
        delete *it;
    }
    m_orderAreas.clear();
    m_requests.clear();
}

const char *StageCameraManager::lbl_805E8790 = "StageCameraManager";

StageCameraManager::StageCameraManager(Task *parent, int player)
    : Task(parent), m_impl(new UnkStageCamera_801CBB30(player)), field_0x2C(0) {
    m_name = lbl_805E8790;
    m_impl->m_manager = this;
    m_impl->m_postProcess = new StageCameraPostProcess(fn_800D51EC()->m_postTask, this);
    m_impl->m_postProcess->fn_801CCC7C();
    m_impl->m_target = fn_801C0B98(fn_80009548(), player);
    m_impl->fn_801C9B00();
    m_impl->m_slot.fn_801C8E14(m_impl->m_general.fn_801C98B8(), lbl_805E87D8, &lbl_8058135C, 0);
}

StageCameraManager::~StageCameraManager() {
    if (field_0x2C != 0) {
        delete field_0x2C;
        field_0x2C = 0;
    }
}

void StageCameraManager::Tick(float dt) {
    boost::shared_ptr<CharInfo> chara = fn_800A8C54(fn_80074194(), m_impl->m_player).lock();
    if (chara.get() == 0) {
        return;
    }
    m_impl->fn_801CB408();
    switch (m_impl->m_state) {
    case 0:
        m_impl->fn_801CB394(dt, chara);
        break;
    case 1:
        m_impl->fn_801CB174(dt, chara);
        break;
    case 2:
        m_impl->fn_801CB028(dt, chara);
        break;
    case 3:
        m_impl->fn_801CB330(dt, chara);
        break;
    }
    m_impl->m_flags.Clear();
}

void StageCameraManager::fn_801C94E0() {
    m_impl->fn_801CB894();
}

int StageCameraManager::fn_801C94D4() {
    return m_impl->m_player;
}

void StageCameraManager::fn_801C948C(boost::shared_ptr<ExternalCameraRequest> request) {
    m_impl->fn_801CB804(request);
}

void StageCameraManager::fn_801C93B4(boost::shared_ptr<ExternalCameraRequest> request) {
    m_impl->fn_801CB580(request);
}

void StageCameraManager::fn_801C934C(boost::shared_ptr<CameraMode> mode, int blendKind,
                                         const UnkCameraBlend_8000B2C0 *blend, u32 flags,
                                         int arg) {
    m_impl->fn_801CAFA0(mode, blendKind, blend, flags, arg);
}

void StageCameraManager::fn_801C9304(boost::shared_ptr<CameraMode> mode) {
    m_impl->fn_801CAF2C(mode);
}

UnkStageCameraSlot_801C9200::UnkStageCameraSlot_801C9200()
    : m_state(0), m_defaultBlendKind(-1), m_defaultBlend(0), m_defaultFlags(0), m_areaData(0),
      m_externalBlendKind(-1), m_externalBlend(0), m_externalFlags(0), m_externalOption(0) {
    m_defaultMode.reset();
    m_areaMode.reset();
    m_externalMode.reset();
}

UnkStageCameraSlot_801C9200::~UnkStageCameraSlot_801C9200() {
    fn_8026F684(&m_externalMode);
    fn_8026F684(&m_areaMode);
    fn_8026F684(&m_defaultMode);
}

// fn_801C9110: set area
void UnkStageCameraSlot_801C9200::fn_801C9110(const UnkSetCameraData_801C7D58 *data, int player) {
    m_areaMode = fn_8026F6A4(data->m_modeKind, &data->m_args, player);
    m_areaData = data;
    if (m_state == 0) {
        m_state = 1;
    }
}

void UnkStageCameraSlot_801C9200::fn_801C9018(boost::shared_ptr<CameraMode> mode, int blendKind,
                                              const UnkCameraBlend_8000B2C0 *blend, u32 flags,
                                              int option) {
    if (m_state == 2) {
        fn_801C8E9C(m_externalMode);
    }
    m_externalMode = mode;
    m_externalBlendKind = blendKind;
    m_externalBlend = new UnkCameraBlend_8000B2C0(*blend);
    m_externalFlags = flags;
    m_externalOption = option;
    m_state = 2;
}

void UnkStageCameraSlot_801C9200::fn_801C8F9C() {
    ClearExternal();
    ClearArea();
    m_state = 0;
}

// fn_801C8F54: release area
void UnkStageCameraSlot_801C9200::fn_801C8F54() {
    ClearArea();
}

// fn_801C8E9C: release external
bool UnkStageCameraSlot_801C9200::fn_801C8E9C(boost::shared_ptr<CameraMode> mode) {
    if (m_externalMode.get() != 0 && mode == m_externalMode) {
        ClearExternal();
        if (m_areaMode.get() != 0) {
            m_state = 1;
        } else {
            m_state = 0;
        }
        return true;
    }
    return false;
}

void UnkStageCameraSlot_801C9200::fn_801C8E14(const boost::shared_ptr<CameraMode> &mode,
                                             int blendKind, const UnkCameraBlend_8000B2C0 *blend,
                                             u32 flags) {
    m_defaultMode = mode;
    m_defaultBlendKind = blendKind;
    m_defaultBlend = blend;
    m_defaultFlags = flags;
}

boost::shared_ptr<CameraMode> UnkStageCameraSlot_801C9200::fn_801C8DC4() const {
    if (m_state == 2) {
        return m_externalMode;
    }
    if (m_state == 1) {
        return m_areaMode;
    }
    return m_defaultMode;
}

// fn_801C8D94: get blend kind
int UnkStageCameraSlot_801C9200::fn_801C8D94() const {
    if (m_state == 2) {
        return m_externalBlendKind;
    }
    if (m_state == 1) {
        return m_areaData->m_blendKind;
    }
    return m_defaultBlendKind;
}

// fn_801C8D64: get blend
const UnkCameraBlend_8000B2C0 *UnkStageCameraSlot_801C9200::fn_801C8D64() const {
    if (m_state == 2) {
        return m_externalBlend;
    }
    if (m_state == 1) {
        return &m_areaData->m_blend;
    }
    return m_defaultBlend;
}

u32 UnkStageCameraSlot_801C9200::fn_801C8CC4() const {
    if (m_state == 2) {
        return m_externalFlags;
    }
    if (m_state == 1) {
        return AreaRequestFlags(m_areaData);
    }
    return m_defaultFlags;
}

ExternalCameraRequest::ExternalCameraRequest(boost::shared_ptr<CameraMode> mode, u32 flags,
                                             int blendKindIn,
                                             const UnkCameraBlend_8000B2C0 *blendIn,
                                             int blendKindOut,
                                             const UnkCameraBlend_8000B2C0 *blendOut,
                                             u32 requestFlags)
    : m_mode(mode), m_flags(flags), m_blendKindIn(blendKindIn), m_blendKindOut(blendKindOut),
      m_requestFlags(requestFlags) {
    if (blendIn != 0) {
        m_blendIn = *blendIn;
    }
    if (blendOut != 0) {
        m_blendOut = *blendOut;
    }
}

ExternalCameraRequest::~ExternalCameraRequest() {
    fn_8026F684(&m_mode);
}
