#ifndef GAME_CAMERAMODEUSER_H
#define GAME_CAMERAMODEUSER_H

#include <boost/function.hpp>

#include "Game/MathTypes.h"
#ifdef CAMERAMODE_MEMBERS
#include "Game/CameraState.h"
#endif
#include "boost/shared_ptr.hpp"
#include <dolphin/types.h>
#include "size_assert.h"

/* The arguments the camera manager passes to a mode's update, switch and third handler (class
 * names unknown; units that look inside them describe their layout themselves). */
class UnkCameraUpdateArg_800099B8;
class UnkCameraSwitchArg_8000996C;
class UnkCameraArg_800098E4;

/* What a camera mode is created with (class name unknown; see Game/PJSCameraMode.h). */
class UnkCameraOwner_8000E9BC;

namespace SonicteamUSA {
namespace System {
namespace Camera {

/* CameraMode (class name from RTTI): the base of the camera's modes, which the camera manager
 * stacks. The eye and the point looked at come first; the vtable pointer follows the data at
 * 0xA8, because the first virtual function is declared after the members (as the constructor,
 * 0x8000E9BC, and every mode's destructor store it). Members other than the eye and the point
 * looked at are known only by offset. Method names are inferred from the modes that override
 * them (CameraModeUser, PJSCamera::CameraModeFixLookChar). */
class CameraMode {
  public:
    /* (0x8000E9BC; Game/PJSCameraMode.cpp calls it: owner, when not null, is copied to 0x34, and
     * the second argument is kept at 0xA0.) */
    CameraMode(UnkCameraOwner_8000E9BC *owner, int screen);

#ifdef CAMERAMODE_MEMBERS
    /* Only Game/CameraMode.cpp, which constructs and destroys them, declares the members with
     * their types: the placement and the parameters the mode is made with (Game/CameraState.h). */
    /* 0x00 */ UnkCameraState_8000AA70 m_state;
    /* 0x34 */ UnkCameraModeArgs_8000EBB0 m_args;
#else
    /* 0x00 */ Vec3f m_eye;
    /* 0x0C */ Vec3f m_target;
    /* 0x18 */ u8 field_0x18[0x34 - 0x18];
    /* 0x34 */ u8 field_0x34[0x80 - 0x34]; /* set up by fn_8000EBB0 (layout unknown) */
    /* 0x80 */ float field_0x80;
    /* 0x84 */ float field_0x84;
    /* 0x88 */ u8 field_0x88[0xA0 - 0x88];
#endif
    /* 0xA0 */ int field_0xA0; /* the constructor's second argument */
    /* 0xA4 */ u32 field_0xA4;

    /* The screen whose camera unit the mode is for (inlined where used: Game/StageCameraList.cpp;
     * name inferred). */
    int GetScreen() const {
        return field_0xA0;
    }

    /* Slots 0x08 to 0x14 are pure (CameraMode's vtable at 0x8051C598 and PJSCamera::PJSCameraMode's
     * leave them empty). Slot 0x08: the mode's number (CameraModeUser -0x3FE,
     * CameraModeFixLookChar 14). */
    virtual int vf_0x08() = 0;
    /* Slot 0x0C: the frame update. */
    virtual void vf_0x0C(float dt, UnkCameraUpdateArg_800099B8 *arg) = 0;
    /* Slot 0x10: called when the mode is switched to (inferred from CameraModeUser, which raises
     * its switch event here). */
    virtual void vf_0x10(UnkCameraSwitchArg_8000996C *arg) = 0;
    virtual void vf_0x14(UnkCameraArg_800098E4 *arg) = 0;
    /* Slot 0x18: empty in CameraMode (0x80008D48). The stage camera passes it two flags
     * (0x801CAEC4); CameraModeGeneral reads them. */
#ifdef CAMERA_MODE_VF_0X18_EXTERN
    virtual void vf_0x18(int flags);
#else
    virtual void vf_0x18(int flags) {}
#endif
    virtual ~CameraMode(); /* the vtable pointer is at 0xA8 */
};

/* CameraModeUser (class name from RTTI; vtable at 0x8051C484): a camera mode whose owner places
 * the camera itself. Each frame it raises an update event, whose handler (at 0xC4; name inferred)
 * the owner sets; fn_8000A5D4 sets the eye and the point looked at, fn_8000ACE4 the up vector
 * (behaviour inferred from COASTER). shared_ptr<CameraModeUser>'s constructor, assignment and
 * destructor are shared weak instances (0x800096F4, 0x800A6D0C, 0x800096A4), as are
 * shared_ptr<CameraMode>'s destructor (0x80009844), the update handler's destructor (0x80009C14)
 * and list1<UpdateEventArgs &>::operator[](arg<1>) (0x800A62CC). */
class CameraModeUser : public CameraMode {
  public:
    /* UpdateEventArgs (class name from the RTTI of a bound callback): the update event. Its
     * contents are unknown. */
    struct UpdateEventArgs;
    /* SwitchEventArgs (class name from the RTTI of a bound callback, EggLastMech's camera): the
     * event raised when the mode is switched to (meaning inferred). Its contents are unknown. */
    struct SwitchEventArgs;

    typedef boost::function1<void, SwitchEventArgs &> SwitchCallback;
    typedef boost::function1<void, UpdateEventArgs &> UpdateCallback;

    /* (Game/CameraModeUser.cpp; the constructor 0x80009CC0, Create 0x80009894.) */
    CameraModeUser(UnkCameraOwner_8000E9BC *owner, int screen);
    static CameraMode *fn_80009894(UnkCameraOwner_8000E9BC *owner, int screen);

    virtual int vf_0x08();
    /* Each raises its event, when a handler is set: Update the update event, OnSwitch the switch
     * event and vf_0x14 the third (at 0xB8), which takes the same arguments. */
    virtual void vf_0x0C(float dt, UnkCameraUpdateArg_800099B8 *arg);
    virtual void vf_0x10(UnkCameraSwitchArg_8000996C *arg);
    virtual void vf_0x14(UnkCameraArg_800098E4 *arg);
    virtual ~CameraModeUser();

    /* The handlers are objects of a class around function1 (template name unknown: its
     * constructor and destructor are out of line, 0x80009D58 and 0x80009AD0 for the switch
     * handlers; member names inferred); only the unit that builds and destroys the mode declares
     * the members with that type (template instances renumber a unit's @N locals). Its implicit
     * assignment is the fn_800A673C and fn_800A6A24 below. */
    template <class Args> class UnkEvent_80009D58 {
      public:
        bool empty() const {
            return m_function.empty();
        }
        /* Calls the handler if one is set. */
        void Raise(Args &args) const {
            if (!m_function.empty()) {
                m_function(args);
            }
        }

        boost::function1<void, Args &> m_function;
    };
    typedef UnkEvent_80009D58<UpdateEventArgs> UpdateEvent;
    typedef UnkEvent_80009D58<SwitchEventArgs> SwitchEvent;

#ifdef CAMERAMODEUSER_EVENTS
    /* 0xAC */ SwitchEvent m_onSwitch;
    /* 0xB8 */ SwitchEvent field_0xB8;
    /* 0xC4 */ UpdateEvent m_onUpdate;
#else
    /* 0xAC */ SwitchCallback m_onSwitch;
    /* 0xB8 */ u8 field_0xB8[0xC4 - 0xAC - sizeof(SwitchCallback)];
    /* 0xC4 */ UpdateCallback m_onUpdate;
#endif
};

} // namespace Camera
} // namespace System
} // namespace SonicteamUSA

/* A camera mode change's blend (class name unknown; layout from its constructors, which store the
 * time twice and clear the rest, two 16-byte blocks with memset; meaning inferred). Its
 * constructors and destructor are out of line (0x8000B2C0, 0x8000B31C without a time,
 * 0x8000B228); its copy is implicit. */
struct UnkCameraBlend_8000B2C0 {
    UnkCameraBlend_8000B2C0();
    UnkCameraBlend_8000B2C0(float time);
    /* With the time and the value at 0x4 (0x8000B264; Game/PlayerEffect.cpp). */
    UnkCameraBlend_8000B2C0(float time, float value);
    ~UnkCameraBlend_8000B2C0();

    /* 0x00 */ float m_time;
    /* 0x04 */ float field_0x4;
    /* 0x08 */ u32 field_0x8;
    /* 0x0C */ u32 field_0xC[4];
    /* 0x1C */ u32 field_0x1C[4];
};
SIZE_ASSERT(UnkCameraBlend_8000B2C0, 0x2C);

/* A camera path of the resource files (struct name unknown; names inferred; fn_80012510 returns
 * one). */
struct UnkCameraData_80012510 {
    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ float m_startTime;
    /* 0x8 */ float m_endTime;
};

/* The camera manager (class name unknown): a function-local static object behind an accessor of
 * the player code (0x80099954). */
class UnkCameraManager_80099954;

extern "C" {
UnkCameraManager_80099954 *fn_80099954(void);
/* Pushes a camera mode with a blend, and removes it again (behaviour inferred; the meanings of the
 * integer arguments are unknown; Game/StageCameraList.cpp, which takes the mode by value). */
void fn_801CEA54(UnkCameraManager_80099954 *manager,
                 boost::shared_ptr<SonicteamUSA::System::Camera::CameraMode> mode, int arg2,
                 const UnkCameraBlend_8000B2C0 &blend, int arg4, int arg5);
void fn_801CE9F4(UnkCameraManager_80099954 *manager,
                 const boost::shared_ptr<SonicteamUSA::System::Camera::CameraMode> &mode);
/* Creates a user camera mode (behaviour inferred; the arguments' meanings are unknown). */
boost::shared_ptr<SonicteamUSA::System::Camera::CameraModeUser> fn_80009704(int arg0, int arg1);
/* Sets a user camera mode's eye and point looked at, and its up vector (behaviour inferred). */
void fn_8000A5D4(SonicteamUSA::System::Camera::CameraMode *mode, const Vec3f *eye,
                 const Vec3f *target);
void fn_8000ACE4(SonicteamUSA::System::Camera::CameraModeUser *mode, const Vec3f *up);
}

/* A handler is assigned through UnkEvent_80009D58's implicit copy assignment (weak instances in
 * Game/PlayerEffect.cpp: 0x800A673C for the update handler, 0x800A6A24 for the switch handler; they
 * call function1's own assignment). Units that keep the plain callback members assign a handler
 * with these two macros, which keep the functions' former names. */
#define fn_800A673C(callback, source) \
    (*reinterpret_cast<SonicteamUSA::System::Camera::CameraModeUser::UpdateEvent *>(callback) = \
         *reinterpret_cast<const SonicteamUSA::System::Camera::CameraModeUser::UpdateEvent *>(source))
#define fn_800A6A24(callback, source) \
    (*reinterpret_cast<SonicteamUSA::System::Camera::CameraModeUser::SwitchEvent *>(callback) = \
         *reinterpret_cast<const SonicteamUSA::System::Camera::CameraModeUser::SwitchEvent *>(source))

#endif
