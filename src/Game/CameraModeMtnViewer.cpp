/* SonicteamUSA::System::Camera::CameraModeMtnViewer (class name and base from RTTI; mode -0x3FF): a
 * debug camera that orbits the point it looks at with the first pad's sticks, raises and lowers
 * itself with two buttons and zooms with two more (meaning of the buttons inferred). As the first
 * game unit of the link it also holds the copies the link keeps of the vector class's inline
 * functions (Game/Vector3.h): the component constructor behind OnSwitch, and the product with a
 * float, the assignment and the copy constructor behind Update, in the reverse of the order Update
 * first uses them. Nothing defines them here: the compiler writes a weak copy of each behind the
 * function that needs it, which is where retail has them (0x80008E1C, 0x800091A4, 0x800091D0,
 * 0x800091EC). The pad manager's accessor, which many units call, follows them. File name from the
 * class; other names are inferred. Definitions are in reverse address order (deferred inlining
 * emits functions last-defined first). */
#include "Game/CameraModeUser.h"
#include "Game/CameraState.h"
#include "Game/MathConstants.h"
#include "Game/MathTypes.h"
#include "Game/Vector3.h"
#include "size_assert.h"

using SonicteamUSA::System::Camera::CameraMode;

/* A stick of a pad (struct name unknown; see Game/GamePeripheralTask.cpp). */
struct UnkPadStick_8040DD24 {
    /* 0x0 */ float x;
    /* 0x4 */ float y;
    /* 0x8 */ float field_0x8;
};

/* A pad of the pad manager (struct name unknown; see Game/GamePeripheralTask.cpp). */
struct UnkPad_8040DB6C {
    /* 0x00 */ u32 m_down;
    /* 0x04 */ u32 m_up;
    /* 0x08 */ u32 m_pressed;
    /* 0x0C */ u32 m_released;
    /* 0x10 */ UnkPadStick_8040DD24 m_stick;
    /* 0x1C */ UnkPadStick_8040DD24 m_subStick;
};

extern "C" {
/* The pad manager's constructor and destructor, and one of its pads (behaviour inferred). */
void *__ct__22UnkPadManager_8040DC5CFv(void *object);
void __dt__22UnkPadManager_8040DC5CFv(void *object, int flags);
UnkPad_8040DB6C *fn_8040DB6C(void *manager, u32 index);
void *__register_global_object(void *object, void *destructor, void *record);

/* Vector and matrix routines (see Game/MathTypes.h). */
Vector3 fn_8040CDD0(const Vector3 *a, const Vector3 *b);
Vector3 fn_8040B67C(const Mtx34f *matrix, const Vector3 *point);
void fn_8040CFF8(Vector3 *vector, const Vector3 *value);
void fn_8003B9E8(const Vector3 *direction, float *pitch, float *yaw);
}

/* fn_8040CD74 called as returning a - b by value (see Game/BKTank.cpp). */
typedef Vector3 (*VectorSubtractFn)(const Vector3 *a, const Vector3 *b);

/* fn_8040CDA8 called on the class (see Game/Vector3.h). */
typedef Vector3 (*VectorScaleFn)(const Vector3 *vector, float scale);

/* vector += value (an inline wrapper, name inferred: retail calls the product it is given out of
 * line, which is what an argument of an inline call gets). */
inline void AddVector(Vector3 &vector, const Vector3 &value) {
    fn_8040CFF8(&vector, &value);
}

/* A vector of the class as the routines declared with Vec3f take it. */
#define V(v) reinterpret_cast<const Vec3f *>(&(v))

namespace SonicteamUSA {
namespace System {
namespace Camera {

class CameraModeMtnViewer : public CameraMode {
  public:
    CameraModeMtnViewer(UnkCameraOwner_8000E9BC *owner, int screen) : CameraMode(owner, screen) {}

    static CameraMode *fn_80008D4C(UnkCameraOwner_8000E9BC *owner, int screen);

    virtual int vf_0x08() {
        return -0x3FF;
    }
    virtual void vf_0x0C(float dt, UnkCameraUpdateArg_800099B8 *arg);
    virtual void vf_0x10(UnkCameraSwitchArg_8000996C *arg);
    virtual void vf_0x14(UnkCameraArg_800098E4 *arg);
    virtual ~CameraModeMtnViewer();
};
SIZE_ASSERT(CameraModeMtnViewer, 0xAC);

} // namespace Camera
} // namespace System
} // namespace SonicteamUSA

using SonicteamUSA::System::Camera::CameraModeMtnViewer;

/* The unit's .sbss (0x805EDF80..0x805EDFA0), the first of the link: the instance pointers of
 * game-wide objects that other units create on first use (the default debug listener of
 * Game/DebugListener.cpp, the object of Game/StageManager.cpp's fn_80177D1C, the mouse of
 * Game/GamePeripheralTask.cpp), then the pad manager's pointer and function-local static, then the
 * camera manager's (Game/CameraModeStop.cpp's fn_80009548). The link keeps this unit's copies;
 * here they are defined in its place (wave 51). Names other than the listener's are unknown. */
namespace Sonicteam {
namespace System {
template <class T> class CreateStatic;
template <class T, class Creator> class Singleton {
  public:
    static T *ms_instance;
};
namespace Diagnostics {
class DefaultDebugListener;
}
template <>
Diagnostics::DefaultDebugListener *
    Singleton<Diagnostics::DefaultDebugListener, CreateStatic<Diagnostics::DefaultDebugListener> >::ms_instance = 0;
} // namespace System
} // namespace Sonicteam
void *lbl_805EDF84;
void *lbl_805EDF88;
void *lbl_805EDF8C;
// lbl_805EDF90: pad manager initialized
static s8 lbl_805EDF90;
void *lbl_805EDF94;
s8 lbl_805EDF98;
// lbl_8056ED40: pad manager record
static u32 lbl_8056ED40[3];
// lbl_8056ED4C: pad manager object
static u32 lbl_8056ED4C[47];

/* A camera mode starts with a placement. */
inline UnkCameraState_8000AA70 *fn_8000DA1C(CameraMode *mode) {
    return reinterpret_cast<UnkCameraState_8000AA70 *>(mode);
}

CameraModeMtnViewer::~CameraModeMtnViewer() {}

extern "C" {

/* The pad manager (a function-local static object). */
void *fn_80009208(void) {
    if (lbl_805EDF8C == 0) {
        if (!lbl_805EDF90) {
            __register_global_object(__ct__22UnkPadManager_8040DC5CFv(lbl_8056ED4C), __dt__22UnkPadManager_8040DC5CFv,
                                     lbl_8056ED40);
            lbl_805EDF90 = 1;
        }
        lbl_805EDF8C = lbl_8056ED4C;
    }
    return lbl_805EDF8C;
}

} // extern "C"

void CameraModeMtnViewer::vf_0x0C(float dt, UnkCameraUpdateArg_800099B8 *arg) {
    UnkPad_8040DB6C *pad = fn_8040DB6C(fn_80009208(), 0);
    if (pad == 0 || (pad->m_down & 0x4000) == 0x4000 || (pad->m_down & 0x8000) == 0x8000) {
        return;
    }

    Mtx34f rotation;
    Mtx34f moveRotation;
    Vector3 direction;
    Vector3 eye(AsVector3(m_eye));
    Vector3 target(AsVector3(m_target));

    float turnX = pad->m_subStick.x;
    float turnY = pad->m_subStick.y;
    fn_8040C148(&rotation, &lbl_805E0720);
    direction = ((VectorSubtractFn)fn_8040CD74)(&eye, &target);
    Vec3f angles(0.0f, 0.0f, 0.0f);
    fn_8003B9E8(&direction, &angles.x, &angles.y);
    float turn = 2.0f * turnX * (lbl_805FAD38 / 180.0f);
    fn_8040B848(&rotation, angles.y + turn);
    fn_8040B884(&rotation, 2.0f * turnY * (lbl_805FAD38 / 180.0f));
    fn_8040B848(&rotation, -angles.y);
    eye = fn_8040CDD0(&fn_8040B67C(&rotation, &direction), &target);

    float speed = fn_8040CF50(V(((VectorSubtractFn)fn_8040CD74)(&eye, &target))) / 25.0f;
    float moveX = pad->m_stick.x;
    float moveY = pad->m_stick.y;
    fn_8040C148(&moveRotation, &lbl_805E0720);
    direction = ((VectorSubtractFn)fn_8040CD74)(&eye, &target);
    Vec3f moveAngles(0.0f, 0.0f, 0.0f);
    fn_8003B9E8(&direction, &moveAngles.x, &moveAngles.y);
    fn_8040B848(&moveRotation, moveAngles.y);
    direction = Vector3(moveX, 0.0f, moveY);
    direction = fn_8040B67C(&moveRotation, &direction);
    AddVector(eye, direction * speed);
    AddVector(target, direction * speed);

    if ((pad->m_down & 0x40) == 0x40) {
        eye.y += 0.5f * speed;
        target.y += 0.5f * speed;
    }
    if ((pad->m_down & 0x80) == 0x80) {
        eye.y -= 0.5f * speed;
        target.y -= 0.5f * speed;
    }

    float zoom = 1.0f;
    if ((pad->m_down & 0x1000) == 0x1000) {
        zoom += 0.03f;
    }
    if ((pad->m_down & 0x2000) == 0x2000) {
        zoom -= 0.03f;
    }
    if (fn_8040CF50(V(((VectorSubtractFn)fn_8040CD74)(&eye, &target))) > 0.1f || zoom > 1.0f) {
        eye = fn_8040CDD0(&((VectorScaleFn)fn_8040CDA8)(&((VectorSubtractFn)fn_8040CD74)(&eye, &target), zoom), &target);
    }
    fn_8000A5D4(this, V(eye), V(target));
}

/* Sets the eye and the point looked at (an inline wrapper, name inferred: retail builds each
 * constant vector through the out-of-line component constructor, which is what an argument of an
 * inline call gets). */
inline void SetLookAt(CameraMode *mode, const Vector3 &eye, const Vector3 &target) {
    fn_8000A5D4(mode, V(eye), V(target));
}

void CameraModeMtnViewer::vf_0x10(UnkCameraSwitchArg_8000996C *arg) {
    fn_8000DA1C(this)->m_fov = 0.0f;
    SetLookAt(this, Vector3(0.0f, 10.0f, 20.0f), *reinterpret_cast<const Vector3 *>(&m_target));
    SetLookAt(this, *reinterpret_cast<const Vector3 *>(&m_eye), Vector3(0.0f, 0.0f, 0.0f));
}

void CameraModeMtnViewer::vf_0x14(UnkCameraArg_800098E4 *arg) {}

CameraMode *CameraModeMtnViewer::fn_80008D4C(UnkCameraOwner_8000E9BC *owner, int screen) {
    return new CameraModeMtnViewer(owner, screen);
}
