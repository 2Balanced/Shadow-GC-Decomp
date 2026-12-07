#ifndef GAME_CAMERAMANAGERUNIT_H
#define GAME_CAMERAMANAGERUNIT_H

/* Units that include this header define MSL_LIST_ACCESSORS before it (see <list>). */
#include <list>

#include "Game/CameraModeUser.h"
#include "Game/CameraState.h"
#include "Game/CameraTargetInfo.h"
#include "Game/MathTypes.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* The camera manager (class name unknown; fn_80009548 returns it). Its first member is the camera
 * factory (see SonicteamUSA::System::Camera::CameraFactory below). */
class UnkCameraManager_80009548;

/* A 3x4 matrix member copied from another by fn_8040C148. */
struct UnkCameraMtx_8040C148 {
    UnkCameraMtx_8040C148(const Mtx34f &m) {
        fn_8040C148(&value, &m);
    }

    Mtx34f value;
};

namespace SonicteamUSA {
namespace System {
namespace Camera {

class CameraAdjust;

/* CameraFactory (class name from RTTI; vtable 0x8051C520; PJSCamera::PJSCameraFactory derives
 * from it): the camera manager's first member. Slot 0x08 makes a camera unit's target (a
 * CameraTargetInfo, Game/CameraTargetInfo.h; name inferred). It keeps the makers of the camera
 * modes by kind and of the adjusts by type, with their names, in two containers (layout unknown);
 * the constructor (0x8000BD6C) registers the camera's own modes, the destructor is 0x8000BB44, and
 * AddMode and AddAdjust (0x8000B904, 0x8000B76C) register a maker (names inferred; see
 * Game/PJSCameraFactory.cpp). */
class CameraFactory {
  public:
    /* Makers of a camera mode and of an adjust (as the modes' and adjusts' Create). */
    typedef CameraMode *(*CreateModeFn)(UnkCameraOwner_8000E9BC *owner, int number);
    typedef CameraAdjust *(*CreateAdjustFn)(const UnkCameraBlend_8000B2C0 &blend);

    CameraFactory();
    /* Pure: the slot is empty in CameraFactory's vtable. */
    virtual CameraTargetInfo *fn_801D03FC() = 0;
    virtual ~CameraFactory();
    void fn_8000B904(int kind, const char *name, CreateModeFn create, int arg);
    void fn_8000B76C(int type, const char *name, CreateAdjustFn create);

#ifdef CAMERAFACTORY_MAPS
    /* A mode's maker, its name and the third word AddMode is given (struct name unknown; only
     * Game/CameraFactory.cpp, which instantiates the maps, declares the members with their types). */
    struct UnkModeEntry_8000B904 {
        UnkModeEntry_8000B904(const char *name, CreateModeFn create, int arg)
            : m_name(name), m_create(create), m_arg(arg) {}
        ~UnkModeEntry_8000B904() {}

        /* 0x0 */ const char *m_name;
        /* 0x4 */ CreateModeFn m_create;
        /* 0x8 */ int m_arg;
    };
    /* An adjust's maker and its name (struct name unknown). */
    struct UnkAdjustEntry_8000B76C {
        UnkAdjustEntry_8000B76C(const char *name, CreateAdjustFn create) : m_name(name), m_create(create) {}
        ~UnkAdjustEntry_8000B76C() {}

        /* 0x0 */ const char *m_name;
        /* 0x4 */ CreateAdjustFn m_create;
    };
    typedef std::map<int, UnkModeEntry_8000B904> ModeMap;
    typedef std::map<int, UnkAdjustEntry_8000B76C> AdjustMap;

    /* 0x04 */ ModeMap m_modes;
    /* 0x14 */ AdjustMap m_adjusts;
#else
    /* 0x04 */ u8 m_modes[0x10];
    /* 0x14 */ u8 m_adjusts[0x10];
#endif
};
SIZE_ASSERT(CameraFactory, 0x24);

/* CameraShake (class name from the RTTI of its shared_ptr control block): a camera unit's shake
 * (contents unknown). */
class CameraShake;

/* CameraRequest (class name from the RTTI of its shared_ptr control block,
 * sp_counted_base_impl<CameraRequest *, void (*)(CameraRequest *)>): a request that a camera mode
 * drive one camera unit. Its constructor (0x8000ED58) takes the mode by value; its destructor is
 * out of line (0x8000ECDC). Field names are inferred. */
class CameraRequest {
  public:
    CameraRequest(boost::shared_ptr<CameraMode> mode, int arg1, int arg2, int arg3, int arg4);
    ~CameraRequest();

    /* The mode (out of line where used: Game/StageCameraManager.cpp). */
    boost::shared_ptr<CameraMode> fn_801CA8B0() {
        return m_mode;
    }

    /* 0x00 */ boost::shared_ptr<CameraMode> m_mode;
    /* 0x08 */ s32 m_priority;
    /* 0x0C */ u32 field_0xC;
    /* 0x10 */ void *m_blend;
    /* 0x14 */ u32 m_flags; /* bit 1: stays active behind another request (meaning inferred) */
};
SIZE_ASSERT(CameraRequest, 0x18);

/* CameraManagerUnit (class name from the RTTI of its shared_ptr control block): the camera of one
 * screen (fn_8000D0F0 returns the one of an index). It keeps the camera modes made for it and the
 * requests on it, the first request's mode placing the camera (meaning of most members inferred;
 * Game/CameraManagerUnit.cpp defines its members). */
class CameraManagerUnit {
  public:
    CameraManagerUnit(int index);
    ~CameraManagerUnit();

    bool fn_80270920() {
        return !m_requests.empty();
    }
    void fn_8026FEC8(CameraRequest *request);
    void fn_802701A4(boost::shared_ptr<CameraRequest> request);
    void fn_8027041C();
    void fn_802704F4(boost::shared_ptr<CameraMode> mode);
    void fn_80270618(float dt);
    boost::shared_ptr<CameraRequest> fn_80270950();
    boost::shared_ptr<CameraMode> fn_802709D8();

    /* 0x000 */ u8 field_0x0;
    /* 0x004 */ int m_index;
    /* 0x008 */ UnkCameraState_8000AA70 m_state;
    /* 0x03C */ UnkCameraMtx_8040C148 m_viewMtx;
    /* 0x06C */ UnkCameraMtx_8040C148 m_worldMtx;
    /* 0x09C */ UnkCameraState_8000AA70 m_state2;
    /* 0x0D0 */ u32 field_0xD0;
    /* 0x0D4 */ std::list<boost::weak_ptr<CameraMode> > m_modes;
    /* 0x0E0 */ std::list<boost::weak_ptr<CameraRequest> > m_requests;
    /* 0x0EC */ boost::shared_ptr<CameraShake> m_shake;
    /* 0x0F4 */ CameraTargetInfo *m_target;
    /* 0x0F8 */ UnkCameraState_80359164 m_lastState; /* with the velocity and target position */
};
SIZE_ASSERT(CameraManagerUnit, 0x144);

} // namespace Camera
} // namespace System
} // namespace SonicteamUSA

#endif
