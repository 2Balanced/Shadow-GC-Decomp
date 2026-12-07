/* PJSCamera::CameraModeGeneral (class name and bases from RTTI; mode 10 of the camera factory): the
 * camera that follows the player around the stage. The mode itself only holds its work object
 * (UnkGeneralCamera_801C4594, class name unknown), which keeps a point above the player to look at
 * and places the eye at a distance and height from it (five parameters, from the mode's arguments
 * or the defaults below). Each frame the work object follows the player's movement, turns around
 * walls the line of sight hits, pulls the eye in when it collides with the stage, reacts to the
 * camera stick and offsets the view on the screen; the mode then copies its placement. File name
 * from the class; other names are inferred. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). */
#include "Game/CameraModeGeneral.h"
#include "Game/CameraModeFixLookChar.h"
#include "Game/CameraState.h"
#include "Game/CharInfo.h"
#include "Game/MathTypes.h"
#include "Game/PJSCameraMode.h"
#include "Game/PJSCameraTargetInfo.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using PJSCamera::CameraModeGeneral;
using PJSCamera::PJSCameraMode;
using PJSCamera::PJSCameraTargetInfo;
using SonicteamUSA::System::Camera::CameraMode;

namespace Player {
class Player;
}

namespace SonicteamUSA {
namespace System {
namespace Collision {
/* CollisionResult (class name from the RTTI of its shared_ptr control block): the first hit of a
 * line test (fn_801C7C70); the object hit is at 0x14. It is deleted through its out-of-line
 * destructor (fn_800265A4). */
class CollisionResult {
  public:
    /* 0x00 */ u8 field_0x0[0x14];
    /* 0x14 */ void *m_object;
};

/* CollisionResultList (class name from the RTTI of its shared_ptr control block; see
 * MeteorsHolder.cpp): the hits of a sweep or a line, the first one at 0x8. */
class CollisionResultList {
  public:
    /* 0x00 */ u8 field_0x0[0x8];
    /* 0x08 */ CollisionResult *m_first;
};
} // namespace Collision
} // namespace System
} // namespace SonicteamUSA

using SonicteamUSA::System::Collision::CollisionResult;
using SonicteamUSA::System::Collision::CollisionResultList;

/* The arguments a camera mode is made with (Game/CameraState.h); a mode receives them as its
 * owner. */
inline const UnkCameraModeArgs_8000EBB0 *ModeArgs(const UnkCameraOwner_8000E9BC *owner) {
    return reinterpret_cast<const UnkCameraModeArgs_8000EBB0 *>(owner);
}

/* The switch argument; the flags and fn_8000EC44 are used (layout as in
 * Game/CameraModeFixLookChar.cpp). */
class UnkCameraSwitchArg_8000996C {
  public:
    /* 0x00 */ u8 field_0x0[0x14];
    /* 0x14 */ u32 m_flags; /* bit 0: move the camera behind the player at once */
};

/* The RenderWare camera (see Game/ScreenHolder.h): its near clip plane. */
struct UnkScreen_8000DCC0 {
    /* 0x00 */ u8 field_0x0[0x80];
    /* 0x80 */ float m_nearPlane;
};

/* The game's screen (see Game/ScreenHolder.h; a reduced view as in Game/ScreenViewport.cpp). */
class UnkScreenHolder_8000DCC0 {
  public:
    /* 0x00 */ UnkScreen_8000DCC0 *m_camera;
};

extern "C" int fn_80271D8C__24UnkScreenHolder_8000DCC0Fi(const UnkScreenHolder_8000DCC0 *holder,
                                                         int player);

/* A sphere and a line for the collision queries (see Game/EggMecaCtrlUnit.cpp). */
struct UnkSphere_80021C04 {
    /* 0x00 */ float center[3];
    /* 0x0C */ float radius;
};

struct UnkLine_80020A20 {
    u8 field_0x0[0x18];
};

/* An iterator over the hits (layout from fn_8001EDFC, its out-of-line constructor; see
 * Game/BlockChange.cpp). */
struct UnkHitIter_8001EDFC;
extern "C" void fn_8001EDFC(UnkHitIter_8001EDFC *it, CollisionResult *node);

struct UnkHitIter_8001EDFC {
    UnkHitIter_8001EDFC(CollisionResult *node) {
        fn_8001EDFC(this, node);
    }

    CollisionResult *m_node;
};

/* The camera manager (class name unknown; see Game/CameraManagerUnit.h). */
class UnkCameraManager_80009548;

extern "C" u32 *fn_8000AAEC(u32 *flags, u32 value);

/* A 32-bit flag word set up through its out-of-line constructor (fn_8000AAEC; name inferred). */
struct UnkFlags_8000AAEC {
    UnkFlags_8000AAEC(u32 value) {
        fn_8000AAEC(&m_bits, value);
    }

    u32 m_bits;
};

/* The filter a collision query calls for each candidate (see Game/MeteorsHolder.cpp). */
typedef bool (*UnkCollisionFilter_80021934)(void *candidate);

namespace boost {
/* boost 1.32's static_pointer_cast, which the trimmed shared_ptr.hpp leaves out; the instance for
 * Player::Player is Game/TornadoCollision.cpp's (0x800DFAD4). */
template <class T, class U> shared_ptr<T> static_pointer_cast(shared_ptr<U> const &r);
} // namespace boost

extern "C" {
/* The camera manager, the target a screen's camera follows and the placement of a screen's camera
 * (behaviour inferred). */
UnkCameraManager_80009548 *fn_80009548(void);
const PJSCameraTargetInfo *fn_801C0B98(UnkCameraManager_80009548 *manager, int index);
const UnkCameraState_8000AA70 *fn_80009370(UnkCameraManager_80009548 *manager, int index);
UnkScreenHolder_8000DCC0 *fn_8000DCC0(void);

/* The character of a screen (behaviour inferred). */
boost::weak_ptr<CharInfo> fn_800A8C54(UnkCharaList_80074194 *list, int index);

/* A 32-bit flag word: set up, clear all, set, test and clear bit, copy (see Game/ArkCannon.cpp). */
void fn_80014E10(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
void fn_8000B21C(u32 *flags, const u32 *source);
/* A bit of a word array (see Game/PlayerPostManager.cpp). */
bool fn_8006CD78(const u32 *bits, int bit);

/* A camera placement's look vector (target - eye), setting its eye and point looked at, moving
 * both, putting the point looked at at a distance or at eye + look, its up vector, its side and up
 * axes (behaviour inferred from their bodies). */
Vec3f fn_8000A3BC(const UnkCameraState_8000AA70 *state);
void fn_8000A5D4(CameraMode *mode, const Vec3f *eye, const Vec3f *target);
void fn_8000A508(UnkCameraState_8000AA70 *state, const Vec3f *offset);
void fn_8000A430(UnkCameraState_8000AA70 *state, float distance);
void fn_8000A49C(UnkCameraState_8000AA70 *state, const Vec3f *look);
Vec3f fn_8000A770(const UnkCameraState_8000AA70 *state);
Vec3f fn_8000A7B8(const UnkCameraState_8000AA70 *state);
/* Whether two points are about the same (behaviour from its body). */
bool fn_8000AD08(const Vec3f *a, const Vec3f *b);
/* A point's screen position as seen by a camera placement in a viewport (behaviour inferred). */
Vec3f fn_8000F57C(const UnkCameraState_8000AA70 *state, const Vec3f *point, int viewport);
/* The scale of a viewport (see Game/ScreenViewport.cpp). */
void fn_80272DB0(UnkVec2f_8000A9E8 *scale, s32 viewport);
/* Cuts the blend into the mode (behaviour inferred). */
void fn_8000EC44(UnkCameraSwitchArg_8000996C *arg, int arg1, int arg2);

/* The tangent and the arc tangent (behaviour inferred). */
float fn_8000F3D4(float angle);
float fn_8000F3F8(float value);
/* value limited to [min, max], the larger and the smaller of two (behaviour from their bodies). */
const float &fn_80070460(const float &value, const float &min, const float &max);
const float &fn_80070494(const float &a, const float &b);
const float &fn_800704AC(const float &a, const float &b);

/* Vector routines (behaviour inferred). */
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);       /* a + b */
Vec3f fn_8040CDA8(const Vec3f *vector, float scale);     /* vector * scale */
Vec3f fn_800091A4(const Vec3f *vector, float scale);     /* vector * scale */
Vec3f fn_8040CFB8(const Vec3f *a, const Vec3f *b);       /* a x b */
void fn_8040CFF8(Vec3f *vector, const Vec3f *value);     /* vector += value */
void fn_8040CE38(Vec3f *vector, float scale);            /* vector *= scale */
float fn_8040CE74(Vec3f *vector);                        /* normalises */
void fn_8040CE60(Vec3f *vector);                         /* zero */
float fn_8040CF90(const Vec3f *a, const Vec3f *b);       /* a . b */
/* Splits vector into its parts along and across normal (see Game/AdjustCosRot.cpp). */
void fn_8040F990(Vec3f *along, Vec3f *across, const Vec3f *vector, const Vec3f *normal);
float fn_8040F8FC(const Vec3f *a, const Vec3f *b); /* the angle between */
/* Rotations about an axis, and a point transformed by a matrix. */
Mtx34f fn_8040FD8C(const Vec3f *axis, float angle);
Mtx34f fn_80049778(const Vec3f *axis, float angle);
void fn_800498A0(Mtx34f *matrix, const Vec3f *axis, float angle);
Vec3f fn_8040B67C(const Mtx34f *matrix, const Vec3f *point);
/* Two-float vectors: zero, a * scale, a - b and a += b. */
void fn_8040CC5C(UnkVec2f_8000A9E8 *vector);
UnkVec2f_8000A9E8 fn_80033934(const UnkVec2f_8000A9E8 *vector, float scale);
UnkVec2f_8000A9E8 fn_8040CBF8(const UnkVec2f_8000A9E8 *a, const UnkVec2f_8000A9E8 *b);
void fn_8040CD3C(UnkVec2f_8000A9E8 *vector, const UnkVec2f_8000A9E8 *value);

/* The collision world, a sphere, a line, a sweep of a sphere and the hits of a line (see
 * Game/VehicleColliMove.cpp and Game/EggMecaCtrlUnit.cpp). */
void *fn_80020D40(void);
void fn_80021C04(UnkSphere_80021C04 *sphere, const Vec3f *center, float radius);
void *fn_80020A20(UnkLine_80020A20 *line, const Vec3f *start, const Vec3f *end);
CollisionResultList *fn_80021934(void *world, const UnkSphere_80021C04 *sphere,
                                 const Vec3f *velocity, int arg3, int arg4, int arg5,
                                 UnkCollisionFilter_80021934 filter, void *data, int arg8);
CollisionResultList *fn_80021FE4(void *world, const UnkLine_80020A20 *line, int arg2, int arg3,
                                 UnkCollisionFilter_80021934 filter, int arg5);
/* The hits' first node, an iterator over them (see Game/BlockChange.cpp), and a hit object's
 * position and normal. */
CollisionResult *fn_8001EE04(CollisionResultList *hits);
const Vec3f *fn_8001E9BC(void *object);
const Vec3f *fn_800266D4(void *object);
/* shared_ptr<CollisionResultList>'s pointer, out of line (behaviour from its body). */
CollisionResultList *fn_800CFDE4(const boost::shared_ptr<CollisionResultList> *hits);
/* Releases a hit (CollisionResult's destructor; see checked_delete below). */
void fn_800265A4(CollisionResult *hit, int arg1);

/* The camera's collision tests (the unit after this one): a sphere moved from one point to
 * another, whether the way between two points is blocked, the first hit on a line, and the filters
 * of the queries (behaviour inferred). */
bool fn_801C72B8(const Vec3f *from, const Vec3f *to, Vec3f *result, float radius);
bool fn_801C7920(const Vec3f *from, const Vec3f *to, float radius);
CollisionResult *fn_801C7C70(const Vec3f *from, const Vec3f *to);
bool fn_801C7D04(void *candidate);
bool fn_801C7D20(void *candidate);
}

/* fn_8040CD74 called as returning a - b by value (see Game/ArkCannon.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* Degrees to radians (out of line in the game). */
float fn_8000AB90(float degrees);

extern const float lbl_805FAD38; /* pi */
/* A zero two-float vector (see Game/PJSCameraTargetInfo.cpp). */
extern UnkVec2f_8000A9E8 lbl_805F1358;

/* MSL's fabs for floats as the game has it: each level calls the next inline function, so (under
 * one-level deferred inlining) std::fabs and fabsf stay out of line (as in the stand-in <cmath>,
 * whose sqrtf statics this unit does not have). */
extern "C" inline double fabs(double x) {
    return __fabs(x);
}

extern "C" inline float fabsf(float x) {
    return (float)fabs((double)x);
}

namespace std {
inline float fabs(float x) {
    return fabsf(x);
}
} // namespace std

/* The tolerances of fn_8000A950 and fn_8000B044. */
extern const float lbl_805F1714;
extern const float lbl_805F1730;

/* Whether value is about zero (an inline function first emitted before this unit; it calls the
 * inline std::fabs, so it stays out of line). */
extern "C" inline bool fn_8000B044(float value) {
    return std::fabs(value) < lbl_805F1730;
}

/* Whether value is about zero (an inline function first emitted before this unit; it calls the
 * inline std::fabs, so it stays out of line). */
extern "C" inline bool fn_8000A950(float value) {
    return std::fabs(value) < lbl_805F1714;
}

/* Whether two floats are about equal (Game/DefenseShield.cpp and others call it by this name;
 * emitted here, out of line, after its first user). */
extern "C" inline bool fn_801C455C(float a, float b) {
    return fn_8000A950(a - b);
}

/* Retail releases a hit through its out-of-line destructor (as MeteorsHolder.cpp does with
 * fn_80026FB4). */
namespace boost {
template<> inline void checked_delete<CollisionResult>(CollisionResult *x) {
    fn_800265A4(x, 1);
}
} // namespace boost

/* The smaller and the larger of two floats. */
inline float MinFloat(float a, float b) {
    return a < b ? a : b;
}

inline float MaxFloat(float a, float b) {
    return a > b ? a : b;
}

/* Whether v is (nearly) the zero vector. */
inline bool IsNearZero(const Vec3f &v) {
    return v.x * v.x + v.y * v.y + v.z * v.z < 0.0001f;
}

/* A camera mode starts with its placement. */
inline UnkCameraState_8000AA70 *fn_8000DA1C(CameraMode *mode) {
    return reinterpret_cast<UnkCameraState_8000AA70 *>(mode);
}

inline CameraMode *AsMode(UnkCameraState_8000AA70 *state) {
    return reinterpret_cast<CameraMode *>(state);
}

/* The game sets these in __sinit rather than in .sdata, as an initializer that is not a constant
 * expression does; the inline call reproduces that (as in Game/PlayerBehaviorSuper.cpp). */
inline float DynamicFloat(float value) {
    return value;
}

/* Set up and never read (meaning unknown). */
// lbl_805EF880: unused
static const float lbl_805EF880 = DynamicFloat(2.0f);
/* The defaults of the five parameters: the height of the point looked at above the player, the
 * distance below which the eye may come down, the distance, the height and the lowest height of
 * the eye (names inferred). */
// lbl_805EF884: look height
static const float lbl_805EF884 = DynamicFloat(7.0f);
// lbl_805EF888: low distance
static const float lbl_805EF888 = DynamicFloat(35.0f);
static const float lbl_805EF88C = DynamicFloat(60.0f);
// lbl_805EF890: height
static const float lbl_805EF890 = DynamicFloat(20.0f);
static const float lbl_805EF894 = DynamicFloat(0.0f);
/* The largest screen offset of the point looked at, and how fast it moves (names inferred). */
static const UnkVec2f_8000A9E8 lbl_805EF898(0.3f, 0.4f);
static const UnkVec2f_8000A9E8 lbl_805EF8A0(0.5f, 0.5f);
// lbl_805EF8A8: offset min speed
static const float lbl_805EF8A8 = DynamicFloat(0.0f);
// lbl_805EF8AC: offset max speed
static const float lbl_805EF8AC = DynamicFloat(250.0f);
/* The distance limits of the eye, the height limits and the speeds that move it (names inferred). */
// lbl_805EF8B0: min distance
static const float lbl_805EF8B0 = DynamicFloat(2.5f);
// lbl_805EF8B4: max distance
static const float lbl_805EF8B4 = DynamicFloat(140.0f);
// lbl_805EF8B8: stick min distance
static const float lbl_805EF8B8 = DynamicFloat(2.5f);
// lbl_805EF8BC: stick max distance
static const float lbl_805EF8BC = DynamicFloat(120.0f);
// lbl_805EF8C0: stick max height
static const float lbl_805EF8C0 = DynamicFloat(50.0f);
// lbl_805EF8C4: max height
static const float lbl_805EF8C4 = DynamicFloat(100.0f);
// lbl_805EF8C8: run min speed
static const float lbl_805EF8C8 = DynamicFloat(75.0f);
// lbl_805EF8CC: run max speed
static const float lbl_805EF8CC = DynamicFloat(250.0f);
// lbl_805EF8D0: run distance speed
static const float lbl_805EF8D0 = DynamicFloat(115.0f);
// lbl_805EF8D4: run height speed
static const float lbl_805EF8D4 = DynamicFloat(50.0f);
// lbl_805EF8D8: stick distance speed
static const float lbl_805EF8D8 = DynamicFloat(100.0f);
// lbl_805EF8DC: stick height speed
static const float lbl_805EF8DC = DynamicFloat(100.0f);
// lbl_805EF8E0: stick height speed 2
static const float lbl_805EF8E0 = DynamicFloat(50.0f);
// lbl_805EF8E4: still speed
static const float lbl_805EF8E4 = DynamicFloat(500.0f);
static const float lbl_805EF8E8 = DynamicFloat(2.5f);

/* The work object of CameraModeGeneral (class name unknown; names inferred). */
class UnkGeneralCamera_801C4594 {
  public:
    UnkGeneralCamera_801C4594(const UnkCameraOwner_8000E9BC *owner, CameraModeGeneral *mode,
                              int number);

    void fn_801C4344(UnkCameraSwitchArg_8000996C *arg);
    void ResetOffset();
    void fn_801C424C();
    void fn_801C4150();
    void fn_801C40EC();
    void fn_801C409C();
    void fn_801C4070();
    void fn_801C3F44(float dt);
    void fn_801C3AFC(float dt, Vec3f *eye, const Vec3f *from, const Vec3f *look);
    void fn_801C3994(float dt);
    void fn_801C36FC(float dt, Vec3f *eye);
    bool fn_801C3534(float minDistance, const Vec3f *offset, const Vec3f *center);
    bool fn_801C33CC();
    void fn_801C3314(float dt);
    void fn_801C2DC8(float dt);
    void fn_801C2C24(float dt);
    void fn_801C2BE8();
    void fn_801C4304();
    /* An unused out-of-line copy of IsNearZero (see its definition). */
    bool IsTurnAxisZero();
    void fn_801C282C(float dt);
    void fn_801C2510(float dt);
    void fn_801C21D8(float dt);
    void fn_801C21D4();

    void OnFlags(int flags) {
        if (flags & 1) {
            fn_80014E1C(&m_flags.m_bits, 1);
        }
        if (flags & 2) {
            fn_80014E1C(&m_flags.m_bits, 5);
            if (!fn_80014E34(&m_status.m_bits, 2)) {
                fn_80014E1C(&m_flags.m_bits, 6);
            }
        }
    }
    void OnArg(UnkCameraArg_800098E4 *arg) {}

    /* Stops turning around a wall. */
    void StopTurn() {
        m_turnSpeed = 0.0f;
        fn_8040CE60(&m_turnAxis);
        fn_8006127C(&m_status.m_bits, 0);
    }

    /* The vectors copied through the out-of-line copy constructor. */
    Vec3f &fn_800B7288() {
        return *reinterpret_cast<Vec3f *>(&m_lookAt);
    }
    Vec3f &FreeDirection() {
        return *reinterpret_cast<Vec3f *>(&m_freeDirection);
    }
    const Vec3f &Up() const {
        return m_target->field_0x30;
    }

    /* 0x000 */ const float *m_lookHeight;
    /* 0x004 */ const float *m_lowDistance;
    /* 0x008 */ const float *m_distanceParam;
    /* 0x00C */ const float *m_heightParam;
    /* 0x010 */ const float *m_lowHeight;
    /* 0x014 */ int m_number;
    /* 0x018 */ const PJSCameraTargetInfo *m_target;
    /* 0x01C */ PJSCameraTargetInfo m_lastTarget;
    /* 0x070 */ CameraMode *m_mode;
    /* 0x074 */ UnkCameraState_8000AA70 m_state;
    /* 0x0A8 */ UnkCameraState_8000AA70 m_lastState;
    /* 0x0DC */ UnkFlags_8000AAEC m_status;
    /* 0x0E0 */ UnkFlags_8000AAEC m_flags;
    /* 0x0E4 */ UnkFlags_8000AAEC m_lastFlags;
    /* 0x0E8 */ UnkCopiedVector m_lookAt;
    /* 0x0F4 */ float m_distance;
    /* 0x0F8 */ float m_height;
    /* 0x0FC */ float m_minHeight;
    /* 0x100 */ Vec3f m_turnAxis;
    /* 0x10C */ float m_turnSpeed;
    /* 0x110 */ float m_blockedTime;
    /* 0x114 */ float m_backTime;
    /* 0x118 */ UnkVec2f_8000A9E8 m_offsetGoal;
    /* 0x120 */ UnkVec2f_8000A9E8 m_offset;
    /* 0x128 */ UnkVec2f_8000A9E8 m_screenPos;
    /* 0x130 */ float m_stickY;
    /* 0x134 */ float m_stickX;
    /* 0x138 */ UnkVec2f_8000A9E8 m_stickRate;
    /* 0x140 */ UnkCopiedVector m_freeDirection;
    /* 0x14C */ float m_freeDistance;
};
SIZE_ASSERT(UnkGeneralCamera_801C4594, 0x150);

/* The horizontal distance and the height of point from center, about up (name inferred). */
// fn_801C4B18: split offset
static void fn_801C4B18(float *distance, float *height, const Vec3f *point, const Vec3f *center,
                        const Vec3f *up) {
    Vec3f across;
    Vec3f along;
    fn_8040F990(&along, &across, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(point, center),
                up);
    *distance = fn_8040CF50(&across);
    *height = fn_8040CF90(&along, up);
}

/* SplitOffset that also gives the horizontal part (name inferred). */
// fn_801C4AA4: split offset across
static void fn_801C4AA4(float *distance, float *height, Vec3f *across, const Vec3f *point,
                              const Vec3f *center, const Vec3f *up) {
    Vec3f along;
    fn_8040F990(&along, across, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(point, center),
                up);
    *distance = fn_8040CF50(across);
    *height = fn_8040CF90(&along, up);
}

/* Moves eye away from center by distance and up by height (name inferred). */
// fn_801C49E8: move eye
static void fn_801C49E8(Vec3f *eye, const Vec3f *center, const Vec3f *up, float distance,
                    float height) {
    Vec3f offset;
    fn_800091EC(&offset, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(center, eye));
    Vec3f across;
    fn_8040F990(0, &across, &offset, up);
    fn_8040CE74(&across);
    fn_8040CE38(&across, -distance);
    fn_800091D0(&offset, &(const Vec3f &)fn_8040CDD0(&across,
                                                    &(const Vec3f &)fn_8040CDA8(up, height)));
    fn_8040CFF8(eye, &offset);
}

/* Keeps eye within the largest distance and height from center (name inferred). */
// fn_801C4928: limit eye
static void fn_801C4928(Vec3f *eye, const Vec3f *center, const Vec3f *up) {
    float distance;
    float height;
    Vec3f across;
    fn_801C4AA4(&distance, &height, &across, eye, center, up);
    distance = fn_800704AC(distance, lbl_805EF8B4);
    height = fn_800704AC(height, lbl_805EF8C4);
    fn_8040CE74(&across);
    fn_8040CE38(&across, distance);
    fn_8040CFF8(&across, &(const Vec3f &)fn_800091A4(up, height));
    fn_800091D0(eye, &(const Vec3f &)fn_8040CDD0(center, &across));
}

/* The unit normal of the plane of a and b (name inferred). */
// fn_801C48D8: plane normal
static void fn_801C48D8(Vec3f *normal, const Vec3f *a, const Vec3f *b) {
    fn_800091D0(normal, &(const Vec3f &)fn_8040CFB8(b, a));
    fn_8040CE74(normal);
}

/* How far change goes towards the limit the stick pushes to (name inferred). */
// fn_801C47F4: stick rate
static float fn_801C47F4(float change, float current, float min, float max, float stick) {
    if (!fn_8000B044(change)) {
        if (stick < 0.0f) {
            float range = current - min;
            return !fn_8000B044(range) ? change / range : 0.0f;
        } else {
            float range = max - current;
            return !fn_8000B044(range) ? change / range : 0.0f;
        }
    }
    return 0.0f;
}

/* Whether point is in front of the camera and within limit of the screen's centre (name
 * inferred). */
// fn_801C4758: is on screen
static bool fn_801C4758(const UnkCameraState_8000AA70 *state, const Vec3f *point,
                       const UnkVec2f_8000A9E8 *limit, int viewport) {
    Vec3f screen;
    fn_800091EC(&screen, &(const Vec3f &)fn_8000F57C(state, point, viewport));
    UnkScreenHolder_8000DCC0 *holder = fn_8000DCC0();
    if (-screen.z > holder->m_camera->m_nearPlane && std::fabs(screen.x) < limit->x &&
        std::fabs(screen.y) < limit->y) {
        return true;
    }
    return false;
}

UnkGeneralCamera_801C4594::UnkGeneralCamera_801C4594(const UnkCameraOwner_8000E9BC *owner,
                                                     CameraModeGeneral *mode, int number)
    : m_lookHeight((ModeArgs(owner)->m_flags & 1) ? &lbl_805EF884 : &ModeArgs(owner)->m_distance),
      m_lowDistance((ModeArgs(owner)->m_flags & 1) ? &lbl_805EF888 : &ModeArgs(owner)->m_height),
      m_distanceParam((ModeArgs(owner)->m_flags & 1) ? &lbl_805EF88C : &ModeArgs(owner)->field_0x54),
      m_heightParam((ModeArgs(owner)->m_flags & 1) ? &lbl_805EF890 : &ModeArgs(owner)->field_0x58),
      m_lowHeight((ModeArgs(owner)->m_flags & 1) ? &lbl_805EF894 : &ModeArgs(owner)->field_0x5C),
      m_number(number), m_target(0), m_mode(mode), m_status(0), m_flags(0), m_lastFlags(0),
      m_lookAt(lbl_805E07A0), m_distance(0.0f), m_height(0.0f), m_minHeight(*m_lowHeight),
      m_turnAxis(0.0f, 1.0f, 0.0f), m_turnSpeed(0.0f), m_blockedTime(0.0f), m_backTime(0.0f),
      m_offsetGoal(lbl_805EF898), m_offset(lbl_805EF898), m_screenPos(lbl_805F1358), m_stickY(0.0f),
      m_stickX(0.0f), m_stickRate(lbl_805F1358), m_freeDirection(lbl_805E07A0),
      m_freeDistance(0.0f) {
    m_target = fn_801C0B98(fn_80009548(), m_number);
}

void UnkGeneralCamera_801C4594::fn_801C4344(UnkCameraSwitchArg_8000996C *arg) {
    m_lastTarget = *m_target;
    fn_801C4070();
    m_blockedTime = m_backTime = 0.0f;
    fn_801C4304();
    m_offset = m_offsetGoal = lbl_805EF898;
    fn_80014E10(&m_status.m_bits);
    fn_80014E10(&m_flags.m_bits);
    fn_801C40EC();
    fn_80014E1C(&m_flags.m_bits, 0);
    if (!(arg->m_flags & 1) || !fn_801C33CC()) {
        const UnkCameraState_8000AA70 *camera = fn_80009370(fn_80009548(), m_number);
        fn_8000A5D4(AsMode(&m_state), &camera->m_eye, &camera->m_target);
        fn_801C4B18(&m_distance, &m_height, &m_state.m_eye, &fn_800B7288(), &Up());
        if (m_distance < *m_lowDistance) {
            float rate = (m_distance - lbl_805EF8B0) / (*m_lowDistance - lbl_805EF8B0);
            m_minHeight = rate * *m_lowHeight;
        } else {
            m_minHeight = *m_lowHeight;
        }
        if (m_distance > lbl_805EF8BC || m_distance < lbl_805EF8B8) {
            Vec3f offset;
            fn_800091EC(&offset,
                        &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&m_state.m_eye, &fn_800B7288()));
            fn_801C3534(lbl_805EF8B0, &offset, &fn_800B7288());
        } else if (m_height > m_minHeight && m_height < lbl_805EF8C4) {
            if (fn_8040CF50(&m_target->field_0xC) < lbl_805EF8E4 &&
                fn_801C455C(m_state.m_fov, camera->m_fov) &&
                fn_8000AD08(&m_state.m_up, &camera->m_up)) {
                if (fn_801C4758(&m_state, &fn_800B7288(), &m_offset,
                               fn_80271D8C__24UnkScreenHolder_8000DCC0Fi(fn_8000DCC0(),
                                                                        m_number))) {
                    fn_8000EC44(arg, 0, 0);
                }
            }
        }
    }
}

// fn_801C4304: reset free
void UnkGeneralCamera_801C4594::fn_801C4304() {
    fn_800091D0(&FreeDirection(), &lbl_805E07A0);
    m_freeDistance = 0.0f;
}

// fn_801C424C: read stick
void UnkGeneralCamera_801C4594::fn_801C424C() {
    m_stickY = m_target->field_0x4C.y;
    m_stickX = m_target->field_0x4C.x;
    if (fn_80014E34(&m_flags.m_bits, 6)) {
        fn_80014E1C(&m_status.m_bits, 2);
        fn_801C4304();
    } else if (fn_80014E34(&m_status.m_bits, 2) && !fn_80014E34(&m_flags.m_bits, 5)) {
        fn_80014E1C(&m_flags.m_bits, 7);
        fn_8006127C(&m_status.m_bits, 2);
        m_blockedTime = m_backTime = 0.0f;
    }
}

void UnkGeneralCamera_801C4594::fn_801C4150() {
    m_lastTarget = *m_target;
    fn_8000B21C(&m_lastFlags.m_bits, &m_flags.m_bits);
    fn_80014E10(&m_flags.m_bits);
}

// fn_801C40EC: update look at
void UnkGeneralCamera_801C4594::fn_801C40EC() {
    Vec3f up;
    fn_800091EC(&up, &Up());
    fn_8040CE38(&up, *m_lookHeight);
    fn_800091D0(&fn_800B7288(), &(const Vec3f &)fn_8040CDD0(&m_target->m_position, &up));
}

// fn_801C409C: check up
void UnkGeneralCamera_801C4594::fn_801C409C() {
    if (!fn_8000AD08(&Up(), &m_lastTarget.field_0x30)) {
        fn_801C4070();
        fn_801C33CC();
    }
}

// fn_801C4070: set up
void UnkGeneralCamera_801C4594::fn_801C4070() {
    fn_8000ACE4(reinterpret_cast<SonicteamUSA::System::Camera::CameraModeUser *>(&m_state), &Up());
}

void UnkGeneralCamera_801C4594::fn_801C3F44(float dt) {
    fn_801C409C();
    CameraMode *mode = m_mode;
    Vec3f eye;
    fn_801C3AFC(dt, &eye, &mode->m_eye, &(const Vec3f &)fn_8000A3BC(fn_8000DA1C(mode)));
    if (!fn_80014E34(&m_flags.m_bits, 0)) {
        Vec3f to;
        fn_800091EC(&to, &eye);
        if (fn_801C72B8(&m_mode->m_eye, &to, &eye, lbl_805EF8E8)) {
            fn_80014E1C(&m_flags.m_bits, 2);
        }
    }
    Vec3f move;
    fn_800091EC(&move, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&eye, &m_mode->m_eye));
    Vec3f toCenter;
    fn_800091EC(&toCenter, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&fn_800B7288(), &eye));
    fn_8000A508(&m_state, &move);
    fn_8000A430(&m_state, fn_8040CF50(&toCenter));
    fn_801C4B18(&m_distance, &m_height, &m_state.m_eye, &fn_800B7288(), &Up());
    m_lastState = m_state;
}

// fn_801C3AFC: follow eye
void UnkGeneralCamera_801C4594::fn_801C3AFC(float dt, Vec3f *eye, const Vec3f *from,
                                          const Vec3f *look) {
    fn_800091D0(eye, from);
    Vec3f move;
    fn_800091EC(&move, &(const Vec3f &)fn_8040CDA8(&m_target->field_0xC, dt));
    if (!IsNearZero(move)) {
        Vec3f moveAcross;
        fn_8040F990(0, &moveAcross, &move, &Up());
        Vec3f lookAcross;
        fn_8040F990(0, &lookAcross, look, &Up());
        float angle = fn_8040F8FC(&moveAcross, &lookAcross);
        if (angle > 125.0f * (lbl_805FAD38 / 180.0f)) {
            float rate =
                (angle - 125.0f * (lbl_805FAD38 / 180.0f)) / (40.0f * (lbl_805FAD38 / 180.0f));
            rate = fn_80070460(rate, 0.0f, 1.0f);
            fn_8040CFF8(eye, &(const Vec3f &)fn_800091A4(&moveAcross, rate));
        }
    }
    float distance;
    float height;
    Vec3f across;
    fn_801C4AA4(&distance, &height, &across, eye, &fn_800B7288(), &Up());
    float maxDistance;
    if (m_distance > lbl_805EF8B4) {
        maxDistance = lbl_805EF8B4;
    } else if (m_distance > *m_distanceParam) {
        maxDistance = m_distance;
    } else {
        maxDistance = *m_distanceParam;
    }
    float minDistance;
    if (m_distance < lbl_805EF8B0) {
        minDistance = lbl_805EF8B0;
    } else if (m_distance < *m_lowDistance) {
        minDistance = m_distance;
    } else {
        minDistance = *m_lowDistance;
    }
    if (distance > maxDistance) {
        distance = maxDistance;
    } else if (distance < minDistance) {
        distance = minDistance;
    }
    float maxHeight;
    if (m_height > lbl_805EF8C4) {
        maxHeight = lbl_805EF8C4;
    } else if (m_height > *m_heightParam) {
        maxHeight = m_height;
    } else {
        maxHeight = *m_heightParam;
    }
    if (distance < *m_lowDistance) {
        float low = (distance - lbl_805EF8B0) / (*m_lowDistance - lbl_805EF8B0);
        m_minHeight = low * *m_lowHeight;
    } else {
        m_minHeight = *m_lowHeight;
    }
    if (height > maxHeight) {
        height = maxHeight;
    } else if (height < m_minHeight) {
        height = m_minHeight;
    }
    float speed = fn_8040CF50(&m_target->field_0xC);
    if (speed > lbl_805EF8C8 && fn_8006CD78(m_target->field_0x40.m_words, 2)) {
        float run = (speed - lbl_805EF8C8) / (lbl_805EF8CC - lbl_805EF8C8);
        run = fn_800704AC(run, 1.0f);
        if (distance > *m_distanceParam) {
            float excess = distance - *m_distanceParam;
            float step = dt * (lbl_805EF8D0 * run);
            excess = excess - step;
            excess = fn_80070494(excess, 0.0f);
            distance = excess + *m_distanceParam;
        } else if (distance < *m_distanceParam) {
            float lack = *m_distanceParam - distance;
            float step = dt * (lbl_805EF8D0 * run);
            lack = lack - step;
            lack = fn_80070494(lack, 0.0f);
            distance = *m_distanceParam - lack;
        }
        float step = dt * (lbl_805EF8D4 * run);
        float rise = height - *m_heightParam;
        if (rise > 0.0f) {
            rise = rise - step;
            rise = fn_80070494(rise, 0.0f);
        } else {
            rise = rise + step;
            rise = fn_800704AC(rise, 0.0f);
        }
        height = rise + *m_heightParam;
    }
    fn_8040CE74(&across);
    fn_8040CE38(&across, distance);
    fn_8040CFF8(&across, &(const Vec3f &)fn_800091A4(&Up(), height));
    fn_800091D0(eye, &(const Vec3f &)fn_8040CDD0(&fn_800B7288(), &across));
}

void UnkGeneralCamera_801C4594::fn_801C3994(float dt) {
    if (fn_80014E34(&m_flags.m_bits, 1)) {
        Vec3f eye;
        fn_800091EC(&eye, &m_state.m_eye);
        fn_801C36FC(dt, &eye);
        Vec3f to;
        fn_800091EC(&to, &eye);
        fn_801C72B8(&m_state.m_eye, &to, &eye, lbl_805EF8E8);
        float distance;
        float height;
        fn_801C4B18(&distance, &height, &eye, &fn_800B7288(), &Up());
        if (lbl_805EF8B8 < distance && distance < lbl_805EF8BC &&
            m_minHeight < height && height < lbl_805EF8C0) {
            float distanceChange = distance - m_distance;
            float heightChange = height - m_height;
            m_stickRate.x = fn_801C47F4(distanceChange, m_distance, lbl_805EF8B8,
                                      lbl_805EF8BC, m_stickY);
            m_stickRate.y = fn_801C47F4(heightChange, m_height, m_minHeight, lbl_805EF8C0,
                                      m_stickY);
            fn_8000A5D4(AsMode(&m_state), &eye, &m_state.m_target);
            fn_801C4B18(&m_distance, &m_height, &m_state.m_eye, &fn_800B7288(), &Up());
            return;
        }
        fn_80014E1C(&m_flags.m_bits, 4);
    }
    m_stickRate = lbl_805F1358;
}

// fn_801C36FC: stick eye
void UnkGeneralCamera_801C4594::fn_801C36FC(float dt, Vec3f *eye) {
    if (!fn_8000B044(m_stickY)) {
        Vec3f start;
        fn_800091EC(&start, eye);
        float rise;
        float distance = m_distance + dt * (m_stickY * lbl_805EF8D8);
        distance = fn_80070460(distance, lbl_805EF8B8, lbl_805EF8BC);
        float change = distance - m_distance;
        m_stickRate.x =
            fn_801C47F4(change, m_distance, lbl_805EF8B8, lbl_805EF8BC, m_stickY);
        if (!fn_8000B044(m_stickRate.x)) {
            rise = m_stickRate.x < 0.0f ? m_stickRate.x * (m_height - m_minHeight)
                                        : m_stickRate.x * (lbl_805EF8C0 - m_height);
            rise = fn_80070460(rise, -lbl_805EF8DC * dt, lbl_805EF8DC * dt);
        } else {
            rise = dt * (m_stickY * lbl_805EF8E0);
        }
        float height = rise + m_height;
        height = fn_80070460(height, m_minHeight, lbl_805EF8C0);
        rise = height - m_height;
        m_stickRate.y = fn_801C47F4(rise, m_height, m_minHeight, lbl_805EF8C0, m_stickY);
        if (lbl_805EF8B8 < distance && distance < lbl_805EF8BC &&
            m_minHeight < height && height < lbl_805EF8C0) {
            fn_801C49E8(eye, &fn_800B7288(), &Up(), change, rise);
        } else {
            fn_8040CC5C(&m_stickRate);
        }
    }
    if (!fn_8000B044(m_stickX)) {
        Vec3f offset;
        fn_800091EC(&offset, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(eye, &fn_800B7288()));
        float turn = dt * (150.0f * m_stickX);
        Mtx34f rotation;
        fn_8040C148(&rotation,
                    &(const Mtx34f &)fn_8040FD8C(&Up(), turn * (lbl_805FAD38 / 180.0f)));
        fn_800091D0(&offset, &(const Vec3f &)fn_8040B67C(&rotation, &offset));
        fn_800091D0(eye, &(const Vec3f &)fn_8040CDD0(&offset, &fn_800B7288()));
    }
}

// fn_801C3534: move behind
bool UnkGeneralCamera_801C4594::fn_801C3534(float minDistance, const Vec3f *offset,
                                           const Vec3f *center) {
    Vec3f direction;
    fn_800091EC(&direction, offset);
    fn_8040F990(0, &direction, &direction, &Up());
    fn_8040CE74(&direction);
    fn_8040CE38(&direction, *m_distanceParam);
    fn_8040CFF8(&direction, &(const Vec3f &)fn_800091A4(&Up(), *m_heightParam));
    Vec3f eye;
    fn_800091EC(&eye, &(const Vec3f &)fn_8040CDD0(center, &direction));
    UnkSphere_80021C04 sphere;
    fn_80021C04(&sphere, center, lbl_805EF8E8);
    Vec3f move;
    fn_800091EC(&move, &direction);
    boost::shared_ptr<CollisionResultList> hits(
        fn_80021934(fn_80020D40(), &sphere, &move, 3, 0xD, 0, fn_801C7D20, 0, 0));
    if (hits.get() != 0) {
        fn_8001EE04(fn_800CFDE4(&hits));
        fn_800091D0(&eye, &(const Vec3f &)fn_8040CDD0(center, &move));
        float distance;
        float height;
        fn_801C4B18(&distance, &height, &eye, center, &Up());
        if (distance < minDistance) {
            return false;
        }
    }
    fn_8000A5D4(AsMode(&m_state), &eye, &m_state.m_target);
    fn_8000A5D4(AsMode(&m_state), &m_state.m_eye, center);
    fn_80014E1C(&m_flags.m_bits, 0);
    fn_80014E1C(&m_flags.m_bits, 3);
    return true;
}

// fn_801C33CC: turn behind
bool UnkGeneralCamera_801C4594::fn_801C33CC() {
    Vec3f front;
    fn_800091EC(&front, &m_target->field_0x24);
    Vec3f back;
    fn_800091EC(&back, &(const Vec3f &)fn_8040CDA8(&front, -1.0f));
    if (fn_801C3534(lbl_805EF8B0, &back, &fn_800B7288())) {
        return true;
    }
    float step = 30.0f * (lbl_805FAD38 / 180.0f);
    for (float angle = step; angle < lbl_805FAD38; angle += step) {
        for (int i = 0; i < 2; i++) {
            Mtx34f rotation;
            fn_8040C148(&rotation, &(const Mtx34f &)fn_8040FD8C(
                                       &Up(), angle * (i == 0 ? 1.0f : -1.0f)));
            Vec3f direction;
            fn_800091EC(&direction, &(const Vec3f &)fn_8040B67C(&rotation, &back));
            if (fn_801C3534(lbl_805EF8B0, &direction, &fn_800B7288())) {
                return true;
            }
        }
    }
    return fn_801C3534(lbl_805EF8B0, &front, &fn_800B7288());
}

// fn_801C3314: turn around
void UnkGeneralCamera_801C4594::fn_801C3314(float dt) {
    Vec3f last;
    fn_800091EC(&last, &m_state.m_eye);
    fn_801C2DC8(dt);
    if (fn_801C7920(&last, &m_state.m_eye, lbl_805EF8E8)) {
        Vec3f offset;
        fn_800091EC(&offset,
                    &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&m_state.m_eye, &fn_800B7288()));
        fn_801C3534(0.0f, &offset, &fn_800B7288());
        StopTurn();
    }
}

// fn_801C2DC8: turn sight
void UnkGeneralCamera_801C4594::fn_801C2DC8(float dt) {
    Vec3f *eye = &m_state.m_eye;
    const PJSCameraTargetInfo *target = m_target;
    Vec3f sight;
    fn_800091EC(&sight, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(eye, &target->m_position));
    UnkLine_80020A20 line;
    fn_80020A20(&line, eye, &target->m_position);
    boost::shared_ptr<CollisionResultList> hits(
        fn_80021FE4(fn_80020D40(), &line, 1, 0xD, fn_801C7D04, 0));
    if (hits.get() != 0) {
        UnkHitIter_8001EDFC(fn_8001EE04(fn_800CFDE4(&hits)));
        void *object = hits.get()->m_first->m_object;
        Vec3f point;
        fn_800091EC(&point, fn_8001E9BC(object));
        const Vec3f *normal = fn_800266D4(object);
        if (fn_80014E34(&m_flags.m_bits, 1)) {
            Vec3f offset;
            fn_800091EC(&offset, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&m_state.m_eye, &fn_800B7288()));
            if (!fn_801C3534(lbl_805EF8B8, &offset, &fn_800B7288())) {
                m_state = m_lastState;
                StopTurn();
            } else {
                StopTurn();
            }
        } else {
            if (fn_80014E34(&m_status.m_bits, 0) && !fn_80014E34(&m_status.m_bits, 1)) {
                Vec3f axis;
                fn_801C48D8(&axis, &sight, normal);
                if (fn_8040F8FC(&axis, &m_turnAxis) > 105.0f * (lbl_805FAD38 / 180.0f)) {
                    StopTurn();
                    Vec3f offset;
                    fn_800091EC(&offset,
                                &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&m_state.m_eye, &fn_800B7288()));
                    if (!fn_801C3534(lbl_805EF8B0, &offset, &fn_800B7288())) {
                        fn_800091D0(&offset, &m_target->field_0x24);
                        fn_8040CE38(&offset, -1.0f);
                        fn_801C3534(0.0f, &offset, &fn_800B7288());
                    }
                }
            } else if (!fn_80014E34(&m_status.m_bits, 0)) {
                fn_801C48D8(&m_turnAxis, &sight, normal);
                fn_80014E1C(&m_status.m_bits, 0);
            }
            if (fn_80014E34(&m_status.m_bits, 0)) {
                m_turnSpeed = 900.0f * dt + m_turnSpeed;
                m_turnSpeed = m_turnSpeed < 240.0f ? m_turnSpeed : 240.0f;
            }
        }
        fn_80014E1C(&m_status.m_bits, 1);
    } else {
        fn_8006127C(&m_status.m_bits, 1);
        m_turnSpeed = m_turnSpeed - 540.0f * dt;
        if (m_turnSpeed < 0.0f || fn_8000B044(m_turnSpeed)) {
            StopTurn();
        }
    }
    if (fn_80014E34(&m_status.m_bits, 0)) {
        Mtx34f rotation;
        fn_8040C148(&rotation,
                    &(const Mtx34f &)fn_80049778(&m_turnAxis, -fn_8000AB90(m_turnSpeed * dt)));
        Vec3f newEye;
        fn_800091EC(&newEye, &(const Vec3f &)fn_8040CDD0(
                                 &(const Vec3f &)fn_8040B67C(&rotation, &sight),
                                 &target->m_position));
        fn_801C4928(&newEye, &fn_800B7288(), &Up());
        float height;
        float distance;
        fn_801C4B18(&distance, &height, eye, &fn_800B7288(), &Up());
        if (height < *m_heightParam) {
            float newHeight;
            float newDistance;
            fn_801C4B18(&newDistance, &newHeight, &newEye, &fn_800B7288(), &Up());
            fn_8040CFF8(&newEye, &(const Vec3f &)fn_800091A4(&Up(), -(newHeight - height)));
        }
        fn_8000A5D4(AsMode(&m_state), &newEye, &m_state.m_target);
    }
}

// fn_801C2C24: recover
void UnkGeneralCamera_801C4594::fn_801C2C24(float dt) {
    if (fn_80014E34(&m_flags.m_bits, 2)) {
        m_blockedTime += dt;
        float distance;
        float height;
        fn_801C4B18(&distance, &height, &m_state.m_eye, &fn_800B7288(), &Up());
        if (distance > lbl_805EF8B4 || height > lbl_805EF8C4) {
            Vec3f offset;
            fn_800091EC(&offset,
                        &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&m_state.m_eye, &fn_800B7288()));
            if (fn_801C3534(lbl_805EF8B0, &offset, &fn_800B7288())) {
                m_blockedTime = 0.0f;
            }
        }
    } else {
        m_blockedTime = 0.0f;
    }
    if (fn_80014E34(&m_status.m_bits, 1)) {
        m_backTime += dt;
        if (m_backTime > 1.0f) {
            Vec3f offset;
            fn_800091EC(&offset,
                        &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&m_state.m_eye, &fn_800B7288()));
            if (fn_801C3534(lbl_805EF8B0, &offset, &fn_800B7288())) {
                m_backTime = 0.0f;
            } else {
                fn_800091D0(&offset, &m_target->field_0x24);
                fn_8040CE38(&offset, -1.0f);
                if (fn_801C3534(lbl_805EF8B0, &offset, &fn_800B7288())) {
                    m_backTime = 0.0f;
                }
            }
        }
    } else {
        m_backTime = 0.0f;
    }
}

// fn_801C2BE8: measure
void UnkGeneralCamera_801C4594::fn_801C2BE8() {
    fn_801C4B18(&m_distance, &m_height, &m_state.m_eye, &fn_800B7288(), &Up());
}

void UnkGeneralCamera_801C4594::fn_801C282C(float dt) {
    m_state = *fn_8000DA1C(m_mode);
    if (fn_80014E34(&m_flags.m_bits, 6)) {
        Vec3f eye;
        fn_800091EC(&eye, &m_state.m_eye);
        fn_8040CFF8(&eye, &(const Vec3f &)fn_800091A4(&m_target->field_0xC, dt));
        fn_800091D0(&FreeDirection(),
                    &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&eye, &fn_800B7288()));
        m_freeDistance = fn_8040CF50(&FreeDirection());
        fn_8040CE74(&FreeDirection());
    }
    Vec3f eye;
    fn_800091EC(&eye, &(const Vec3f &)fn_8040CDD0(
                          &fn_800B7288(), &(const Vec3f &)fn_8040CDA8(&FreeDirection(), m_freeDistance)));
    Vec3f move;
    fn_800091EC(&move, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&eye, &m_state.m_eye));
    fn_8000A508(&m_state, &move);
    Vec3f direction;
    fn_800091EC(&direction,
                &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&m_state.m_eye, &fn_800B7288()));
    fn_8040CE74(&direction);
    {
        boost::shared_ptr<CollisionResult> hit(fn_801C7C70(
            &fn_800B7288(), &(const Vec3f &)fn_8040CDD0(
                           &m_state.m_eye, &(const Vec3f &)fn_8040CDA8(&direction, lbl_805EF8E8))));
        if (hit.get() != 0) {
            Vec3f point;
            fn_800091EC(&point, fn_8001E9BC(hit->m_object));
            fn_8040CFF8(&point, &(const Vec3f &)fn_800091A4(&direction, -lbl_805EF8E8));
            Vec3f back;
            fn_800091EC(&back, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&point,
                                                                               &m_state.m_eye));
            fn_8000A508(&m_state, &back);
            fn_80014E1C(&m_flags.m_bits, 2);
        }
    }
    fn_800091D0(&FreeDirection(),
                &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&m_state.m_eye, &fn_800B7288()));
    fn_8040CE74(&FreeDirection());
    m_lastState = m_state;
}

/* a - b for two-float vectors (Game/CameraScreenSet.cpp calls it by this name). */
extern "C" UnkVec2f_8000A9E8 fn_801C2800(const UnkVec2f_8000A9E8 *a, const UnkVec2f_8000A9E8 *b) {
    return fn_8040CBF8(a, b);
}

// fn_801C2510: screen offset
void UnkGeneralCamera_801C4594::fn_801C2510(float dt) {
    float speed = fn_8040CF50(&m_target->field_0xC);
    if (m_distance < lbl_805EF8B0) {
        fn_8040CC5C(&m_offsetGoal);
        fn_8040CC5C(&m_offset);
    } else {
        if (m_distance < lbl_805EF8B8) {
            m_offsetGoal = fn_80033934(&lbl_805EF898, (m_distance - lbl_805EF8B0) /
                                                         (lbl_805EF8B8 - lbl_805EF8B0));
        } else if (speed < lbl_805EF8A8 || !fn_8006CD78(m_target->field_0x40.m_words, 2)) {
            m_offsetGoal = lbl_805EF898;
        } else if (speed < lbl_805EF8AC) {
            m_offsetGoal = fn_80033934(&lbl_805EF898, 1.0f - (speed - lbl_805EF8A8) /
                                                                (lbl_805EF8AC - lbl_805EF8A8));
        } else {
            fn_8040CC5C(&m_offsetGoal);
        }
        UnkVec2f_8000A9E8 change(fn_801C2800(&m_offsetGoal, &m_offset));
        UnkVec2f_8000A9E8 limit(fn_80033934(&lbl_805EF8A0, dt));
        change.x = fn_80070460(change.x, -limit.x, limit.x);
        change.y = fn_80070460(change.y, -limit.y, limit.y);
        fn_8040CD3C(&m_offset, &change);
    }
    if (fn_80014E34(&m_flags.m_bits, 1) && m_stickY < 0.0f) {
        Vec3f screen;
        fn_800091EC(&screen, &(const Vec3f &)fn_8000F57C(&m_state, &fn_800B7288(),
                                                         fn_80271D8C__24UnkScreenHolder_8000DCC0Fi(
                                                             fn_8000DCC0(), m_number)));
        float scale = 0.0f;
        if (m_stickRate.x < scale && m_stickRate.y < scale) {
            scale = fn_80070494(m_stickRate.x, m_stickRate.y);
        } else if (fn_8000B044(m_stickRate.x) || m_stickRate.x > 0.0f) {
            scale = m_stickRate.y;
        } else if (fn_8000B044(m_stickRate.y) || m_stickRate.y > 0.0f) {
            scale = m_stickRate.x;
        }
        scale = 1.0f + scale;
        m_offset.x = fn_800704AC(scale * std::fabs(screen.x), m_offset.x);
        m_offset.y = fn_800704AC(scale * std::fabs(screen.y), m_offset.y);
    }
}

/* Not called anywhere: the linker strips it from the game. The original pools IsNearZero's float
 * literal right after those of Frame, which is what compiling an out-of-line function that inlines
 * it at this point of the file does (inferred from the order of the literals; see
 * docs/research-notes.md). */
bool UnkGeneralCamera_801C4594::IsTurnAxisZero() {
    return IsNearZero(m_turnAxis);
}

/* A camera placement's view window (Game/CameraScreenSet.cpp calls it by this name). */
extern "C" const UnkVec2f_8000A9E8 *fn_801C2508(const UnkCameraState_8000AA70 *state) {
    return reinterpret_cast<const UnkVec2f_8000A9E8 *>(state->field_0x1C);
}

// fn_801C21D8: frame
void UnkGeneralCamera_801C4594::fn_801C21D8(float dt) {
    int viewport = fn_80271D8C__24UnkScreenHolder_8000DCC0Fi(fn_8000DCC0(), m_number);
    Vec3f screen;
    fn_800091EC(&screen, &(const Vec3f &)fn_8000F57C(&m_state, &fn_800B7288(), viewport));
    UnkVec2f_8000A9E8 position(screen.x, screen.y);
    if (fn_8000B044(m_offset.x) && fn_8000B044(m_offset.y)) {
        fn_8000A5D4(AsMode(&m_state), &m_state.m_eye, &fn_800B7288());
        fn_8040CC5C(&position);
    } else {
        UnkScreenHolder_8000DCC0 *holder = fn_8000DCC0();
        if (-screen.z < holder->m_camera->m_nearPlane) {
            fn_8000A5D4(AsMode(&m_state), &m_state.m_eye, &fn_800B7288());
            fn_8040CC5C(&position);
        } else {
            const UnkVec2f_8000A9E8 *view = fn_801C2508(&m_state);
            float windowX = view->x;
            float windowY = view->y;
            UnkVec2f_8000A9E8 scale;
            fn_80272DB0(&scale, viewport);
            windowX *= scale.x;
            windowY *= scale.y;
            Vec3f look;
            fn_800091EC(&look, &(const Vec3f &)fn_8000A3BC(&m_state));
            float length = fn_8040CF50(&look);
            UnkVec2f_8000A9E8 delta(0.0f, 0.0f);
            if (std::fabs(screen.x) > m_offset.x) {
                position.x = MinFloat(position.x, m_offset.x);
                position.x = MaxFloat(position.x, -m_offset.x);
                delta.x = screen.x - position.x;
            }
            if (std::fabs(screen.y) > m_offset.y) {
                position.y = MinFloat(position.y, m_offset.y);
                position.y = MaxFloat(position.y, -m_offset.y);
                delta.y = screen.y - position.y;
            }
            if (!fn_8000B044(delta.x)) {
                float side = length * fn_8000F3D4(0.5f * windowX);
                delta.x *= side;
                delta.x = -fn_8000F3F8(delta.x / length);
                Mtx34f rotation;
                fn_800498A0(&rotation, &(const Vec3f &)fn_8000A7B8(&m_state), delta.x);
                fn_800091D0(&look, &(const Vec3f &)fn_8040B67C(&rotation, &look));
                fn_8000A49C(&m_state, &look);
            }
            if (!fn_8000B044(delta.y)) {
                float side = length * fn_8000F3D4(0.5f * windowY);
                delta.y *= side;
                delta.y = fn_8000F3F8(delta.y / length);
                Mtx34f rotation;
                fn_800498A0(&rotation, &(const Vec3f &)fn_8000A770(&m_state), delta.y);
                fn_800091D0(&look, &(const Vec3f &)fn_8040B67C(&rotation, &look));
                fn_8000A49C(&m_state, &look);
            }

        }
    }
    m_screenPos = position;
}

void UnkGeneralCamera_801C4594::fn_801C21D4() {}

namespace PJSCamera {

CameraModeGeneral::CameraModeGeneral(UnkCameraOwner_8000E9BC *owner, int number)
    : PJSCameraMode(owner, number), m_impl(new UnkGeneralCamera_801C4594(owner, this, number)) {}

CameraModeGeneral::~CameraModeGeneral() {}

CameraMode *CameraModeGeneral::fn_801C200C(UnkCameraOwner_8000E9BC *owner, int number) {
    return new CameraModeGeneral(owner, number);
}

void CameraModeGeneral::vf_0x0C(float dt, UnkCameraUpdateArg_800099B8 *arg) {
    boost::shared_ptr<CharInfo> chara(fn_800A8C54(fn_80074194(), field_0xA0).lock());
    boost::shared_ptr<Player::Player> player(boost::static_pointer_cast<Player::Player>(chara));
    if (player.get() == 0) {
        return;
    }
    m_impl->fn_801C424C();
    m_impl->fn_801C40EC();
    if (fn_80014E34(&m_impl->m_status.m_bits, 2)) {
        m_impl->fn_801C282C(dt);
    } else {
        m_impl->fn_801C3F44(dt);
        m_impl->fn_801C3994(dt);
        m_impl->fn_801C3314(dt);
        m_impl->fn_801C2C24(dt);
    }
    m_impl->fn_801C2BE8();
    m_impl->fn_801C2510(dt);
    m_impl->fn_801C21D8(dt);
    m_impl->fn_801C21D4();
    m_impl->fn_801C4150();
    *fn_8000DA1C(this) = m_impl->m_state;
}

void CameraModeGeneral::vf_0x10(UnkCameraSwitchArg_8000996C *arg) {
    m_impl->fn_801C4344(arg);
    *fn_8000DA1C(this) = m_impl->m_state;
}

void CameraModeGeneral::vf_0x14(UnkCameraArg_800098E4 *arg) {
    m_impl->OnArg(arg);
}

void CameraModeGeneral::vf_0x18(int flags) {
    m_impl->OnFlags(flags);
}

int CameraModeGeneral::vf_0x08() {
    return 10;
}

} // namespace PJSCamera
