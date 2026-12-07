/* FleetHolder (class name from RTTI): the EggFleet gadget, Eggman's airship fleet (EGGFLEET.BIN):
 * a battleship ("0:BATTLE") with three cannons or the mother ship ("1:MOTHER") with eight, moving
 * back and forth along its axis ("MOVE_LENGHT m", "MOVE_SPEED m/s"). Its EggFleet (class name
 * from RTTI) keeps the ship's model and the EggCannons (class name from the RTTI of their shared_ptr
 * control block); each cannon turns towards the nearest character within "RANGE_R m" and
 * "RANGE_HEIGHT m" and every "FIRE_TIMING s" one of them fires an EggCannonBullet (class name from
 * RTTI), a task flying straight at the character's position until it hits something. The cannons'
 * health lives in the owner's adapter state, an EggFleetData (class name from RTTI), so that it
 * survives the gadget. Also here: Gadget's empty slot 0x14 (0x800CBC1C, which the gadget vtables
 * share) and the label function most parameter tables use (fn_800CBC20).
 *
 * Status: Matching (wave 50): 255/255 functions, links. The unit was cut in wave 48 (text
 * 0x800CBC1C-0x800D216C, see config/GUPE8P/splits.txt). Member and method names are inferred.
 * Definitions are in reverse address order (deferred inlining emits functions last-defined first).
 *
 * Wave 49 wrote EggCannonBullet::Tick, the EggCannon constructor (its two attack callbacks),
 * EggCannon::Update (blinking and firing), EggFleet::ShowDebug, and gave the instances retail's
 * shape: checked_delete<EggFleet>/<EggCannon> out of line (EnergyCore specialization),
 * shared_ptr::reset, the vector<shared_ptr<EggCannon> > of MSL_VECTOR_MIDDLE/AT_OUTLINE/
 * DESTROY_ALL_LATE+FIRST+OUTLINE, the std::vector<u32> that MSL builds on vector<void *>
 * (Game/PtrVector.h, PTRVECTOR_ULONG; this unit has the game's copies of its functions, which
 * Game/RollCircle.cpp and Game/PoleHolder.cpp call, and of vector<void *>::reserve,
 * PTRVECTOR_RESERVE), and the shared std::swap of boost::function's any_pointer. fn_800D0B64 (the
 * collision callback's assignment), fn_800CC978 (shared_ptr<GiMissionTarget>::reset) and
 * fn_800CFDE4 (the result list's operator->) are extern "C" inline functions: other units call
 * them by those names.
 *
 * Wave 50 closed the rest: pi is read as a const object (EggCannon::AimBarrel's loads no longer wait
 * behind the angle's store); the two type templates are separate objects, so the static initializer
 * references three objects of .data and pools them through one base, as retail does;
 * MSL_NEW_INLINE_BAD_ALLOC gives the weak std::bad_alloc vtable, RTTI and names retail's .data and
 * .rodata hold; an unused function pools 100.0f where retail has it (.sdata2). The forward
 * declarations of __vec_base and then vector before every include order the template members at the
 * end of the unit: __vec_base::at behind the control blocks' virtuals and the vector strings in
 * retail's order (at, insert, reserve). Retail's code then has copy<void **, void **> and
 * vector<void *>::reserve ahead of the storage's members, where GC/2.7 emits them behind those
 * members (reserve, which creates the reserve string, cannot come first without the strings
 * changing order), so
 * configure.py's tail_code step moves reserve and every function after it, the static initializer
 * included, behind copy (the shape of out-of-line copies in sections of their own).
 */
/* The weak copies of std::bad_alloc's vtable and RTTI are in retail's .data (as in Game/Bomb.cpp). */
#define MSL_NEW_INLINE_BAD_ALLOC
#define MSL_VECTOR_MIDDLE
#define MSL_VECTOR_BACK
#define MSL_VECTOR_AT
#define MSL_VECTOR_AT_OUTLINE
#define MSL_VECTOR_ERASE_ONE
#define MSL_ALGORITHM_COPY
#define PTRVECTOR_RESERVE
#define PTRVECTOR_ULONG
#define MSL_VECTOR_DESTROY_ALL_LATE
#define MSL_VECTOR_DESTROY_ALL_FIRST
#define MSL_VECTOR_DESTROY_ALL_OUTLINE
/* GadgetCollision.h declares fn_800D0B64 as returning nothing; this unit has the game's copy,
 * which returns its first argument, and declares it below. */
#define fn_800D0B64 fn_800D0B64_GadgetCollision
/* GadgetUtil.h declares pi without const; this unit reads it as the const object of
 * Game/MathConstants.h, so its loads are not held behind stores (EggCannon::AimBarrel). */
#define lbl_805FAD38 lbl_805FAD38_GadgetUtil

/* This unit's .data and .rodata are kept whole (its code reaches them through pooled base
 * addresses), with an unreferenced constant block of the original headers in .rodata (as in
 * Game/BkLarva.cpp): seven zero words before the CharaColliBase names, and a zero vector after the
 * TNumEdit names. Game/CharaColliBaseCharInfo.h and Game/TNumEdit.h supply the RTTI base lists the
 * .data starts with; the order of the casts sets their order. */
// lbl_804B6728: zeros
static const float lbl_804B6728[7] = {0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f};
#include "Game/CharaColliBaseCharInfo.h"
#include "Game/TNumEdit.h"
static const float lbl_804C88DC[3] = {0.0f, 0.0f, 0.0f};
/* Declared first, in this order: the order of the template members at the end of the unit. */
namespace std {
template <class T, class A> class __vec_base;
template <class T, class A> class vector;
}
#include <algorithm>
#include <boost/function/function_base.hpp>

/* std::swap for boost::function's functor pointer. The game has one shared copy of that instance
 * (0x80019164); this overload, declared but not defined here (as in Game/Bomb.cpp), makes
 * boost::function's swap call the shared one. */
namespace std {
void swap(boost::detail::function::any_pointer &a, boost::detail::function::any_pointer &b);
} // namespace std

#include <boost/bind.hpp>
#include <boost/function.hpp>

#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/Vector3.h"
#include "Game/CharaColliAttack.h"
#include "Game/DebugDraw.h"
#include "Game/Gadget.h"
#include "Game/GadgetCharInfo.h"
#include "Game/GadgetClassDesc.h"
#include "Game/GadgetCollision.h"
#include "Game/GadgetDebris.h"
#include "Game/GadgetModelInfo.h"
#include "Game/GadgetParticle.h"
#include "Game/GadgetSound.h"
#include "Game/GadgetUtil.h"

#include "Game/Mission.h"
#include "Game/SetAdapterState.h"
#include "Game/Vibration.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"
#include <vector>
#include "Game/PtrVector.h"
#undef fn_800D0B64
#undef lbl_805FAD38
extern const float lbl_805FAD38; /* pi */

namespace boost {
/* boost/shared_ptr.hpp only declares shared_ptr::reset, which the game has out of line (boost
 * 1.32's definition). */
template <class T> inline void shared_ptr<T>::reset() {
    this_type().swap(*this);
}
} // namespace boost

using SonicteamUSA::System::CharaColli::AttackCallback;
using SonicteamUSA::System::CharaColli::AttackCallbackParam;
using SonicteamUSA::System::CharaColli::CharaColliAttack;

class FleetHolder;
class EggFleet;
class EggCannon;
class GiMissionTarget;
struct _stMtnPlayWork;


namespace SonicteamUSA {
namespace System {
namespace Collision {
/* The hits of a collision query (class name from the RTTI of its shared_ptr control block). */
class CollisionResultList;
} // namespace Collision
} // namespace System
} // namespace SonicteamUSA

/* Target (class name from RTTI): a point characters aim at (see Spring.cpp). */
class Target {
  public:
    /* Moves the target to position (name inferred). Inline: this unit emits the copy the game
     * links (0x800CCE38). */
    void fn_800CCE38(const Vec3f *position) {
        AsVector3(m_position) = AsVector3(*position);
    }
    /* Sets bits in the flags (name inferred; an inline function: retail calls the shared_ptr's
     * operator-> out of line before it). */
    void SetFlags(u32 bits) {
        m_flags |= bits;
    }

    /* 0x00 */ u8 field_0x0[0x8];
    /* 0x08 */ Vec3f m_position;
    /* 0x14 */ u8 field_0x14[0x30 - 0x14];
    /* 0x30 */ u32 m_flags;
};

/* A debug line on the caller's stack (layout unknown). */
struct UnkDebugLine_80020A20 {
    /* 0x00 */ u8 field_0x0[0x18];
};

extern "C" {
/* A 32-bit flag word (see Game/BASwitch.cpp). */
void fn_80014E04(u32 *flags);
void fn_80014E10(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);
void fn_800C9930(UnkPlacement_800C9CD0 *owner, SetAdapterState *state);

/* The file queue (see Game/FileQueue.h). */
void fn_8006B474(const char *fileName, int arg1);

/* GadgetModelInfo methods not declared in its header (see Game/ArkCannon.cpp). */
bool fn_80161FC8(GadgetModelInfo *model, int variant, const boost::weak_ptr<CharInfo> &info);
boost::weak_ptr<CharaColliAttack> fn_80161428(GadgetModelInfo *model, int variant);
boost::weak_ptr<CharaColliAttack> fn_80161334(GadgetModelInfo *model, const char *node);
boost::weak_ptr<SonicteamUSA::System::CharaColli::CharaColliBase> fn_80161518(GadgetModelInfo *model,
                                                                             const char *node);
boost::weak_ptr<_stMtnPlayWork> fn_801602B4(GadgetModelInfo *model, int index);
void fn_80161230(GadgetModelInfo *model, int index, int arg2);
void fn_80162790(GadgetModelInfo *model);
void fn_8016271C(GadgetModelInfo *model);
void fn_8016198C(GadgetModelInfo *model, const char *node);
bool fn_801629D8(GadgetModelInfo *model, const char *name, int arg2);
bool fn_80169EF0(Mtx34f *matrix, boost::shared_ptr<GadgetModelInfo> model, int arg2, int id);
void fn_8015FA78(GadgetModelInfo *model, void *(*callback)(void *part, void *data), void *data);
void *fn_80169D00(void *part, void *data);
boost::shared_ptr<GadgetModelInfo> fn_8015F800(int arg0, const char *fileName);
void fn_80096B64(CharaColliAttack *attack, int arg1, const AttackCallback &callback);

/* Particles (see Game/EscapePlane.cpp). */
boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> fn_80166AF4(void);
void fn_80167010(GadgetParticle::GadgetParticleCtrl *ctrl, int id);
void fn_80167448(GadgetParticle::GadgetParticleCtrl *ctrl, int id);
void fn_8016761C(GadgetParticle::GadgetParticleCtrl *ctrl, float dt);
void fn_80166F88(GadgetParticle::GadgetParticleCtrl *ctrl);

/* Targets and the mission targets (see Game/ArkCannon.cpp and Game/EscapePlane.cpp). */
boost::shared_ptr<Target> fn_801E72DC(int flags);
boost::shared_ptr<Target> fn_801E7128(const boost::weak_ptr<CharInfo> &owner, int flags);
boost::shared_ptr<GiMissionTarget> fn_802B4254(int kind, int type);
void fn_802B4498(GiMissionTarget *target, float radius);
void fn_802B4510(GiMissionTarget *target, u8 flag);
void fn_802B44C8(GiMissionTarget *target, const Vec3f *position);

/* Sounds and the rumble (see Game/GadgetSound.h). */
void fn_801D54F4(void *manager, int id, void *source, int arg3, int arg4);
UnkSoundHandle_801D3DC8 fn_801D3EF0(int soundId, EggFleet *owner);
boost::weak_ptr<Vibration::RequestHandle> fn_8034DE74(int arg0, int arg1, float strength);
boost::weak_ptr<Vibration::RequestHandle> fn_8034DF48(int arg0, int arg1);
void *fn_80009548(void);
void fn_8000D664(void *camera, int arg1, float a, float b, float c);

/* The attacker of an attack, and its reward (see Game/ArkCannon.cpp). */
boost::shared_ptr<CharInfo> fn_8015D570(AttackCallbackParam &param);
void fn_8020642C(const boost::shared_ptr<CharInfo> &attacker, int reward);



/* The owner (Game/SetAdapterState.cpp). */
void fn_800C9B04(UnkPlacement_800C9CD0 *owner);

/* The mission (behaviour inferred). */
void *fn_8006D6A8(void);
boost::weak_ptr<Mission::Mission> fn_800740E4(void *manager, int arg1);

/* Debris (see Game/GadgetDebris.h) and the model loader (see Game/BreakObj.cpp). */
void *fn_800122D4(void);
s32 fn_80012700(void *manager, int arg1, const char *fileName);

/* The motion (see Game/MotionSequenceModule.h). */
int fn_80416F28(_stMtnPlayWork *work, int arg1, int arg2, int arg3);

/* Vector and matrix helpers (see Game/ArkCannon.cpp). */
void fn_8040CE04(Vec3f *vector, const Vec3f *value);
float fn_8040CE74(Vec3f *vector);
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);
Vec3f fn_8040CDA8(const Vec3f *vector, float scale);
void fn_8040CFF8(Vec3f *vector, const Vec3f *value);
Vec3f fn_8040CFB8(const Vec3f *a, const Vec3f *b);
float fn_8040F8FC(const Vec3f *a, const Vec3f *b);
Vec3f fn_8040D044(const Vec3f *vector, float angle);
Vec3f fn_8040D0AC(const Vec3f *vector, float angle);
Vec3f fn_8040D118(const Vec3f *vector, float angle);
Mtx34f fn_8040BEF8(const Mtx34f *matrix);
Vec3f fn_8040B618(const Mtx34f *matrix, const Vec3f *point);
Mtx34f fn_8001E044(const Mtx34f *a, const Mtx34f *b);
Mtx34f fn_80049778(const Vec3f *axis, float angle);
void fn_80049690(void *frame, const Mtx34f *matrix);
void fn_800493C4(void *frame, const Mtx34f *matrix);
const float &fn_80070460(const float &value, const float &lowest, const float &highest);
/* Debug view: a line on the caller's stack, drawn in a colour, and a cylinder (see
 * Game/BalloonGenerator.cpp). */
void fn_802E0AA0(UnkDebugLine_80020A20 *line, const UnkDrawColor_802E0E84 *color, float width);
void fn_802E0C60(const Vec3f *position, const Vec3f &rotation, int arg2, float halfHeight, float radius);
/* The direction of a vector, and the Euler angles of a direction (behaviour inferred). */
UnkVec2f_8000A9E8 fn_8040F760(const Vec3f &direction);
Vec3f fn_800576CC(const UnkVec2f_8000A9E8 &angles);
}

/* A 32-bit flag word (struct name unknown; see Game/BASwitch.cpp). */
struct UnkFlags_80014E04 {
    UnkFlags_80014E04() {
        fn_80014E04(&m_bits);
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

extern "C" {
/* vector += value (behaviour inferred). */
void fn_8040CFF8(Vec3f *vector, const Vec3f *value);
/* A random number below n (behaviour inferred). */
u32 fn_8040EA90(u32 n);
}

/* A node of a collision result's contact list: the contact's collider at 0xC, whose attribute
 * bits are at 0x1C (names inferred; see Game/MeteorsHolder.cpp). */
struct UnkColliContactCollider_8021E520 {
    /* 0x00 */ u8 field_0x0[0x1C];
    /* 0x1C */ u32 m_attributes;
};
struct UnkColliContactNode_800587A0 {
    /* 0x00 */ u8 field_0x0[0xC];
    /* 0x0C */ UnkColliContactCollider_8021E520 *m_collider;
};

/* An iterator over a contact list (layout from fn_8001EDFC; see Game/MeteorsHolder.cpp). */
struct UnkColliContactIter_8001EDFC {
    UnkColliContactIter_8001EDFC(UnkColliContactNode_800587A0 *node) : m_node(node) {}

    UnkColliContactNode_800587A0 *m_node;
};

/* A sphere: centre and radius (built by fn_80021C04). */
struct UnkSphere_80021C04 {
    /* 0x00 */ float center[3];
    /* 0x0C */ float radius;
};

extern "C" {
/* The contact list of a collision result: its first and end nodes, the iterator's
 * post-increment, and a contact's collider (see Game/MeteorsHolder.cpp and Game/ThrowBomb.cpp). */
UnkColliContactNode_800587A0 *fn_8001EE04(SonicteamUSA::System::Collision::CollisionResultList *list);
UnkColliContactNode_800587A0 *fn_8001EDEC(SonicteamUSA::System::Collision::CollisionResultList *list);
UnkColliContactIter_8001EDFC fn_80027374(UnkColliContactIter_8001EDFC *it, int);
boost::weak_ptr<SonicteamUSA::System::CharaColli::CharaColliBase> fn_800587A0(UnkColliContactNode_800587A0 *node);
/* The collision world, a sphere from a centre and a radius, the sweep of a sphere through the
 * world, and the release of its result (see Game/MeteorsHolder.cpp). */
void *fn_80020D40(void);
void fn_80021C04(UnkSphere_80021C04 *sphere, const Vec3f *center, float radius);
SonicteamUSA::System::Collision::CollisionResultList *fn_80021934(void *world, const UnkSphere_80021C04 *sphere,
                                                                  const Vec3f *velocity, int arg3, int arg4,
                                                                  int arg5, void *filter, void *self, int arg8);
void fn_80026FB4(SonicteamUSA::System::Collision::CollisionResultList *list, int arg1);
/* Shakes the camera around a character info (see Game/MeteorsHolder.cpp). */
void fn_801DD0BC(GadgetCharInfo *charInfo, int arg1, float arg2, int arg3);
}

/* Retail releases a collision result list through its out-of-line release (fn_80026FB4; see
 * Game/MeteorsHolder.cpp). */
namespace boost {
template <> inline void checked_delete<SonicteamUSA::System::Collision::CollisionResultList>(
    SonicteamUSA::System::Collision::CollisionResultList *x) {
    fn_80026FB4(x, 1);
}
} // namespace boost

/* The result list a shared_ptr holds: its operator->, an inline function whose out-of-line copy
 * other units call by address. */
extern "C" inline SonicteamUSA::System::Collision::CollisionResultList *
fn_800CFDE4(const boost::shared_ptr<SonicteamUSA::System::Collision::CollisionResultList> *hits) {
    return hits->operator->();
}

/* The halfword at 0x4 of a collider (meaning unknown; see CharaColliBase::GetType). */
inline u16 ColliType(SonicteamUSA::System::CharaColli::CharaColliBase *colli) {
    return *reinterpret_cast<const u16 *>(reinterpret_cast<const u8 *>(colli) + 4);
}

/* Degrees to radians. */
inline float fn_8000AB90(float degrees) {
    return degrees * (lbl_805FAD38 / 180.0f);
}

/* fn_8040CD74 called as returning a - b by value (see Game/ArkCannon.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* Calls slot 0x24 of the mission (behaviour inferred). */
inline void CallVirtual24(Mission::Mission *mission, int arg1, int arg2) {
    (*(void (**)(void *, int, int))(*(u8 **)mission + 0x24))(mission, arg1, arg2);
}

/* vector += value through the library's function. */
inline void AddVector(Vec3f &vector, const Vec3f &value) {
    fn_8040CFF8(&vector, &value);
}

/* The game state (struct name unknown; as far as it is used here). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x90];
    /* 0x090 */ u32 m_frame; /* (meaning inferred) */
    /* 0x094 */ u8 field_0x94[0x150 - 0x94];
};
extern UnkGameState_8057D6A0 lbl_8057D6A0;


/* What a fleet type is made of (struct name unknown; names inferred). */
struct EggFleetType {
    /* 0x00 */ const float &m_health;     /* of each cannon */
    /* 0x04 */ float m_height;            /* of the ship's centre above its placement */
    /* 0x08 */ u32 m_cannonCount;
    /* 0x0C */ const u32 *m_cannonNodes;  /* the model node of each cannon */
    /* 0x10 */ const s32 *m_cannonSmoke;  /* the smoke of each cannon's wreck */
    /* 0x14 */ u8 m_smokes;
    /* 0x18 */ s32 m_smoke;
    /* 0x1C */ s32 m_reward;
    /* 0x20 */ u16 m_sounds[3];
    /* 0x28 */ const Vec3f *m_targetOffset;
    /* 0x2C */ float m_targetRadius;
    /* 0x30 */ s32 m_targetType;
};
SIZE_ASSERT(EggFleetType, 0x34);

/* The cannons' model nodes and their smokes. */
// lbl_804B67F4: battle nodes
static const u32 lbl_804B67F4[3] = {0xFDF5C, 0xFDF5D, 0xFDF5E};
// lbl_804B6800: battle smoke
static const s32 lbl_804B6800[3] = {1, 2, 3};
// lbl_804B680C: mother nodes
static const u32 lbl_804B680C[8] = {0xFDF62, 0xFDF63, 0xFDF64, 0xFDF65,
                                     0xFDF66, 0xFDF67, 0xFDF68, 0xFDF69};
// lbl_804B682C: mother smoke
static const s32 lbl_804B682C[8] = {1, 2, 3, 4, 5, 6, 7, 8};

/* MSL's std::fabs for floats, which the game calls out of line (as in BlackBullCtrlUnit.cpp). */
namespace std {
float fabs(float x);
}

/* A value. As a call it is not a constant expression, so the constants below are stored by the
 * static initializer, as in retail. */
inline float DynamicFloat(float value) {
    return value;
}

// lbl_805EE70C: battle height
static const float lbl_805EE70C = DynamicFloat(500.0f);
// lbl_805EE710: mother height
static const float lbl_805EE710 = DynamicFloat(1250.0f);
static Vec3f lbl_8057D7F0(0.0f, 200.0f, -600.0f);
static Vec3f lbl_8057D7FC(0.0f, -200.0f, -1400.0f);
// lbl_805EE714: battle radius
static const float lbl_805EE714 = std::fabs(lbl_8057D7F0.z) + 1000.0f;
// lbl_805EE718: mother radius
static const float lbl_805EE718 = std::fabs(lbl_8057D7FC.z) + 1000.0f;
// lbl_805EE71C: shot offset
static const float lbl_805EE71C = DynamicFloat(100.0f);
// lbl_805EE720: shot radius
static const float lbl_805EE720 = DynamicFloat(15.0f);
// lbl_805EE724: shot speed
static const float lbl_805EE724 = DynamicFloat(250.0f);
// lbl_805EE728: shot near
static const float lbl_805EE728 = DynamicFloat(10.0f);
// lbl_805EE72C: shot range
static const float lbl_805EE72C = DynamicFloat(10000.0f);

/* The health of each fleet type's cannons (the type records refer to them). */
// lbl_805F30F8: health
static const float lbl_805F30F8[2] = {80.0f, 120.0f};

static EggFleetType s_battleType = {lbl_805F30F8[0], lbl_805EE70C, 3, lbl_804B67F4, lbl_804B6800, 1, 5, 0x43,
                                    {0x7346, 0x7347, 0x7348}, &lbl_8057D7F0, lbl_805EE714, 0};
static EggFleetType s_motherType = {lbl_805F30F8[1], lbl_805EE710, 8, lbl_804B680C, lbl_804B682C, 0, -2, 0x44,
                                    {0x7346, 0x7347, 0x7348}, &lbl_8057D7FC, lbl_805EE718, 1};
// lbl_80522CC8: types
static EggFleetType lbl_80522CC8[2] = {s_battleType, s_motherType};

/* The parameters of the owner record. */
struct FleetHolderParams {
    /* 0x00 */ u32 type; /* 0 battleship, 1 mother ship */
    /* 0x04 */ float range;
    /* 0x08 */ float height;
    /* 0x0C */ float moveLength;
    /* 0x10 */ float moveSpeed;
    /* 0x14 */ float fireTiming;
};

/* EggFleetData (class name from RTTI): the owner's adapter state, the health of each cannon. */
class EggFleetData : public SetAdapterState {
  public:
    EggFleetData() {}

    /* 0x04 */ float m_health;
    /* 0x08 */ float m_cannonHealth[8];
};
SIZE_ASSERT(EggFleetData, 0x28);

class FleetHolder : public Gadget {
  public:
    FleetHolder(Task *parent, UnkPlacement_800C9CD0 *owner);
    virtual ~FleetHolder();
    virtual void vf_0x10(float dt);
    virtual void vf_0x18(UnkPlacement_800C9CD0 *owner);

    static void fn_800CBFC8(UnkPlacement_800C9CD0 *owner);
    void fn_800CBC38(UnkPlacement_800C9CD0 *owner);
    void fn_800CBD58(UnkPlacement_800C9CD0 *owner);

    static const char *lbl_805E4DFC;

    /* 0x30 */ boost::shared_ptr<EggFleet> m_fleet;
    /* 0x38 */ FleetHolderParams m_params;
};
SIZE_ASSERT(FleetHolder, 0x50);

class EggFleet {
  public:
    EggFleet(FleetHolder *holder, UnkPlacement_800C9CD0 *owner);
    ~EggFleet();

    void fn_800CCE5C(UnkPlacement_800C9CD0 *owner);
    void fn_800CCEB4();
    void fn_800CCF30(float dt);
    void fn_800CCCF8();
    bool fn_800CCBBC();
    void fn_800CCB48(AttackCallbackParam &param);
    void fn_800CCA64(const boost::shared_ptr<CharInfo> &attacker, float damage);
    void fn_800CC814();
    void fn_800CC4C4();
    void fn_800CC130();
    void fn_800CC260(u32 index);
    void fn_800CC330(u32 index);
    bool fn_800CC39C(u32 index);

    /* 0x00 */ EggFleetType *m_type;
    /* 0x04 */ FleetHolder *m_holder;
    /* 0x08 */ UnkPlacement_800C9CD0 *m_owner;
    /* 0x0C */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x14 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x1C */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_smoke;
    /* 0x24 */ boost::shared_ptr<Target> m_target;
    /* 0x2C */ boost::shared_ptr<GiMissionTarget> m_missionTarget;
    /* 0x34 */ s32 m_state; /* 0 waiting, 1 sailing, 2 sunk */
    /* 0x38 */ UnkFlags_80014E04 m_flags;
    /* 0x3C */ float m_travel;
    /* 0x40 */ float m_fireTime;
    /* 0x44 */ float m_hitTime;
    /* 0x48 */ std::vector<boost::shared_ptr<EggCannon> > m_cannons;
    /* 0x54 */ std::vector<u32> m_deadCannons;
    /* 0x60 */ UnkSoundHandle_801D3DC8 m_sound;
};
SIZE_ASSERT(EggFleet, 0x7C);

class EggCannon {
  public:
    EggCannon(u32 index, EggFleet *fleet);
    ~EggCannon();

    void fn_800CECCC(float dt);
    void fn_800CEC68();
    void fn_800CE6BC();
    void fn_800CEB20(boost::shared_ptr<CharInfo> enemy, float dt);
    void fn_800CE900(boost::shared_ptr<CharInfo> enemy, float dt);
    void fn_800CEA8C();
    void fn_800CEBE8();
    void fn_800CE858();
    void fn_800CE9E8();
    void fn_800CE5E4(AttackCallbackParam &param);
    /* Asks the cannon to fire (name inferred). */
    void Fire() {
        fn_80014E1C(&m_flags.m_bits, 0);
    }

    /* 0x00 */ u32 m_index;
    /* 0x04 */ EggFleet *m_fleet;
    /* 0x08 */ UnkFlags_80014E04 m_flags; /* bit 0: fire */
    /* 0x0C */ boost::shared_ptr<GadgetCharInfo> m_baseChara;
    /* 0x14 */ boost::shared_ptr<GadgetCharInfo> m_barrelChara;
    /* 0x1C */ boost::shared_ptr<GadgetModelInfo> m_base;
    /* 0x24 */ boost::shared_ptr<GadgetModelInfo> m_barrel;
    /* 0x2C */ boost::shared_ptr<Target> m_target;
    /* 0x34 */ float m_baseAngle;
    /* 0x38 */ float m_barrelAngle;
    /* 0x3C */ Mtx34f m_baseMatrix;
    /* 0x6C */ Mtx34f m_barrelMatrix;
};
SIZE_ASSERT(EggCannon, 0x9C);

class EggCannonBullet : public Task {
  public:
    EggCannonBullet(Task *parent, const Vec3f &position, const Vec3f &direction, const Vec3f &goal);
    virtual ~EggCannonBullet();
    virtual void Tick(float dt);

    void fn_800CF874();
    void fn_800CF85C(ColliDetectArgs &args);
    void fn_800CF83C(AttackCallbackParam &param);

    static const char *lbl_805E4DC8;

    /* 0x28 */ boost::shared_ptr<GadgetCharInfo> m_chara;
    /* 0x30 */ boost::shared_ptr<GadgetModelInfo> m_model;
    /* 0x38 */ boost::shared_ptr<Target> m_target;
    /* 0x40 */ boost::shared_ptr<GadgetParticle::GadgetParticleCtrl> m_smoke;
    /* 0x48 */ s32 m_state; /* 0 flying, 1 flying on, 2 hit */
    /* 0x4C */ Vector3 m_goal;
    /* 0x58 */ Vector3 m_direction;
    /* 0x64 */ float m_distance;
    /* 0x68 */ float m_spin;
    /* 0x6C */ u32 field_0x6C;
};
SIZE_ASSERT(EggCannonBullet, 0x70);

/* Retail keeps boost::checked_delete<EggFleet> and <EggCannon> out of line and the destructors at
 * their own places; these specializations give that under GC/2.7 (see docs/research-notes.md,
 * EnergyCore). */
inline void DeleteFleet(EggFleet *fleet) {
    delete fleet;
}
inline void DeleteCannon(EggCannon *cannon) {
    delete cannon;
}
namespace boost {
template <> inline void checked_delete<EggFleet>(EggFleet *x) {
    DeleteFleet(x);
}
template <> inline void checked_delete<EggCannon>(EggCannon *x) {
    DeleteCannon(x);
}
} // namespace boost

/* The model's collision callback (the class whose assignment this is is not known): assigns
 * callback and returns the callback assigned to. An inline function whose out-of-line copy other
 * units call by address (they declare it through Game/GadgetCollision.h). */
extern "C" inline boost::function1<void, ColliDetectArgs &> *
fn_800D0B64(boost::function1<void, ColliDetectArgs &> *target, const boost::function1<void, ColliDetectArgs &> &callback) {
    *target = callback;
    return target;
}

/* shared_ptr<GiMissionTarget>::reset, written out: an inline function whose out-of-line copy
 * other units call by address. */
extern "C" inline void fn_800CC978(boost::shared_ptr<GiMissionTarget> *target) {
    boost::shared_ptr<GiMissionTarget>().swap(*target);
}

/* The label function most parameter tables use: the label of the row asked for. */
struct UnkLabelQuery_800CBC20 {
    /* 0x0 */ GadgetParamDesc *m_table;
    /* 0x4 */ s32 m_index;
};

const char *EggCannonBullet::lbl_805E4DC8 = "EggCannonBullet";

EggCannonBullet::EggCannonBullet(Task *parent, const Vec3f &position, const Vec3f &direction,
                                 const Vec3f &goal)
    : Task(parent), m_state(0), m_goal(AsVector3(goal)), m_direction(AsVector3(direction)) {
    m_distance = 0.0f;
    m_spin = 0.0f;
    m_name = lbl_805E4DC8;
    fn_8040CE74(AsVec3f(m_direction));
    m_chara = fn_8015CD90(0x31, 4);
    fn_800091D0(&m_chara->m_position, &position);
    m_chara->m_rotation = fn_800576CC(fn_8040F760(reinterpret_cast<const Vec3f &>(m_direction)));
    m_model = fn_8015F800(1, "EGGFLEET.BIN");
    fn_801629D8(m_model.get(), "CannonBullet", 0);
    m_model->fn_80161F08("CannonBulletColli", m_chara);
    fn_800D0B64(reinterpret_cast<boost::function1<void, ColliDetectArgs &> *>(m_model->field_0x4),
                boost::function1<void, ColliDetectArgs &>(boost::bind(&EggCannonBullet::fn_800CF85C, this, _1)));
    {
        boost::shared_ptr<SonicteamUSA::System::CharaColli::CharaColliBase> colli =
            fn_80161518(m_model.get(), "CannonBulletColli").lock();
        if (colli.get() != 0) {
            colli->vf_0x58(0x100100, -1);
        }
        boost::shared_ptr<CharaColliAttack> attack = fn_80161334(m_model.get(), "CannonBulletColli").lock();
        if (attack.get() != 0) {
            fn_80096B64(attack.get(), 1, boost::bind(&EggCannonBullet::fn_800CF83C, this, _1));
        }
    }
    m_target = fn_801E7128(m_chara, 0x2800);
    m_target->SetFlags(1);
    fn_800CF874();
    m_smoke = fn_80166AF4();
    UnkParticleAttach_80169D00 attach;
    attach.ctrl = m_smoke;
    fn_8015FA78(m_model.get(), fn_80169D00, &attach);
    fn_80167448(m_smoke.get(), -1);
    fn_80167010(m_smoke.get(), -1);
}

EggCannonBullet::~EggCannonBullet() {}

void EggCannonBullet::Tick(float dt) {
    switch (m_state) {
    case 0: {
        Mtx34f turn;
        Vector3 direction(m_direction);
        Vector3 toGoal = AsVector3(((VectorSubtractFn)fn_8040CD74)(AsVec3f(m_goal), &m_chara->m_position));
        fn_8040CE74(AsVec3f(toGoal));
        fn_8040CE74(AsVec3f(direction));
        float angle = fn_8040F8FC(AsVec3f(direction), AsVec3f(toGoal));
        Vector3 axis = AsVector3(fn_8040CFB8(AsVec3f(direction), AsVec3f(toGoal)));
        float step = dt * fn_8000AB90(150.0f);
        fn_8040C148(&turn, &(const Mtx34f &)fn_80049778(AsVec3f(axis), angle < step ? angle : step));
        fn_800091D0(AsVec3f(m_direction), &(const Vec3f &)fn_8040B67C(&turn, AsVec3f(m_direction)));
        AsVector3(m_chara->field_0x18) = m_direction * (lbl_805EE724 * dt);
        Vector3 flat = AsVector3(((VectorSubtractFn)fn_8040CD74)(AsVec3f(m_goal), &m_chara->m_position));
        flat.y = 0.0f;
        if (fn_8040CF50(AsVec3f(flat)) < lbl_805EE728) {
            m_state = 1;
        }
        m_spin += dt * fn_8000AB90(720.0f);
        break;
    }
    case 1:
        AsVector3(m_chara->field_0x18) = m_direction * (lbl_805EE724 * dt);
        m_spin += dt * fn_8000AB90(720.0f);
        break;
    case 2:
        fn_8016198C(m_model.get(), "CannonBulletColli");
        fn_801DD0BC(m_chara.get(), 1, 3.0f, 7);
        fn_80166F88(m_smoke.get());
        m_flags |= 1;
        return;
    }
    AddVector(m_chara->m_position, m_chara->field_0x18);
    m_chara->m_rotation = fn_800576CC(fn_8040F760(reinterpret_cast<const Vec3f &>(m_direction)));
    m_chara->m_rotation.z = m_spin;
    m_distance += fn_8040CF50(&m_chara->field_0x18);
    fn_800CF874();
    m_model->fn_80162FB0(dt);
    if (m_smoke.get() != 0) {
        fn_8016761C(m_smoke.get(), dt);
    }
    if (m_distance > lbl_805EE72C) {
        m_state = 2;
        return;
    }
    boost::shared_ptr<SonicteamUSA::System::CharaColli::CharaColliBase> colli =
        fn_80161518(m_model.get(), "CannonBulletColli").lock();
    if (colli.get() != 0) {
        UnkSphere_80021C04 sphere;
        fn_80021C04(&sphere, &m_chara.get()->m_position, lbl_805EE720);
        Vector3 velocity(AsVector3(m_chara.get()->field_0x18));
        boost::shared_ptr<SonicteamUSA::System::Collision::CollisionResultList> hits(
            fn_80021934(fn_80020D40(), &sphere, AsVec3f(velocity), 3, ColliType(colli.get()), 0, 0, 0, 0));
        if (hits.get() != 0) {
            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(fn_800CFDE4(&hits))); it.m_node != fn_8001EDEC(fn_800CFDE4(&hits));
                 fn_80027374(&it, 0)) {
                if ((it.m_node->m_collider->m_attributes & 0x40018) == 0) {
                    boost::shared_ptr<SonicteamUSA::System::CharaColli::CharaColliBase> other =
                        fn_800587A0(it.m_node).lock();
                    if (other.get() != 0 && other == colli) {
                        continue;
                    }
                    m_state = 2;
                    return;
                }
            }
        }
    }
}

void EggCannonBullet::fn_800CF874() {
    if (m_model.get() != 0) {
        Mtx34f matrix;
        fn_8040C148(&matrix, &lbl_805E0720);
        fn_8040B59C(&matrix, &m_chara->m_position);
        fn_8040B848(&matrix, m_chara->m_rotation.y);
        fn_8040B884(&matrix, m_chara->m_rotation.x);
        fn_8040B80C(&matrix, m_chara->m_rotation.z);
        m_model->fn_801633DC(&matrix);
    }
    if (m_target.get() != 0) {
        m_target->fn_800CCE38(&m_chara->m_position);
    }
}

void EggCannonBullet::fn_800CF85C(ColliDetectArgs &args) {
    if (m_state != 2) {
        m_state = 2;
    }
}

void EggCannonBullet::fn_800CF83C(AttackCallbackParam &param) {
    param.m_result = 3;
    if (m_state != 2) {
        m_state = 2;
    }
}

/* Unused (the linker drops it): retail pools the shot offset's 100.0f between the constants of
 * EggCannon::AimBarrel and EggCannonBullet::Tick, where this function puts it (name invented). */
float EggCannonShotOffsetOutOfLine() {
    return DynamicFloat(100.0f);
}

EggCannon::EggCannon(u32 index, EggFleet *fleet) : m_index(index), m_fleet(fleet) {
    m_baseAngle = 0.0f;
    m_barrelAngle = 0.0f;
    m_baseChara = fn_8015CD90(0x31, 4);
    m_baseChara->field_0x30 = 1;
    m_barrelChara = fn_8015CD90(0x31, 4);
    m_barrelChara->field_0x30 = 1;
    m_base = fn_8015F800(1, "EGGFLEET.BIN");
    fn_801629D8(m_base.get(), "CannonBase", 0);
    m_barrel = fn_8015F800(1, "EGGFLEET.BIN");
    fn_801629D8(m_barrel.get(), "CannonBarrel", 0);
    m_base->fn_80161F08("CannonBaseColli", m_baseChara);
    m_barrel->fn_80161F08("CannonBarrelColli", m_barrelChara);
    {
    boost::shared_ptr<CharaColliAttack> baseAttack = fn_80161334(m_base.get(), "CannonBaseColli").lock();
    boost::shared_ptr<CharaColliAttack> barrelAttack = fn_80161334(m_barrel.get(), "CannonBarrelColli").lock();
    if (baseAttack.get() != 0) {
        baseAttack->field_0x54 = 0;
        baseAttack->field_0x55 = 1;
        baseAttack->m_attackCallback = AttackCallback(boost::bind(&EggCannon::fn_800CE5E4, this, _1));
    }
    if (barrelAttack.get() != 0) {
        barrelAttack->field_0x54 = 0;
        barrelAttack->field_0x55 = 1;
        barrelAttack->m_attackCallback = AttackCallback(boost::bind(&EggCannon::fn_800CE5E4, this, _1));
    }
    }
    m_target = fn_801E7128(m_baseChara, 0x2800);
    m_target->SetFlags(1);
    fn_800CEBE8();
    fn_800CEA8C();
    fn_800CE9E8();
    fn_800CE858();
}

EggCannon::~EggCannon() {}

void EggCannon::fn_800CECCC(float dt) {
    boost::shared_ptr<CharInfo> enemy = fn_800A8A7C(fn_80074194(), &m_baseChara->m_position).lock();
    fn_800CEBE8();
    if (enemy.get() != 0) {
        fn_800CEB20(enemy, dt);
    }
    fn_800CEA8C();
    fn_800CE9E8();
    if (enemy.get() != 0) {
        fn_800CE900(enemy, dt);
    }
    fn_800CE858();
    m_base->fn_80162FB0(dt);
    m_barrel->fn_80162FB0(dt);
    if (m_fleet->m_flags.Test(3)) {
        if (lbl_8057D6A0.m_frame & 2) {
            fn_80162790(m_base.get());
            fn_80162790(m_barrel.get());
        } else {
            fn_8016271C(m_base.get());
            fn_8016271C(m_barrel.get());
        }
    } else if (m_fleet->m_flags.Test(4)) {
        fn_8016271C(m_base.get());
        fn_8016271C(m_barrel.get());
    }
    if (m_flags.Test(0)) {
        Vector3 direction(0.0f, 1.0f, 0.0f);
        fn_800091D0(AsVec3f(direction), &(const Vec3f &)fn_8040B67C(&m_barrelMatrix, AsVec3f(direction)));
        fn_800091D0(AsVec3f(direction),
                    &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(AsVec3f(direction), &m_barrelChara->m_position));
        fn_8040CE74(AsVec3f(direction));
        Vector3 start = AsVector3(fn_8040CDD0(&m_barrelChara->m_position, &(const Vec3f &)(direction * lbl_805EE71C)));
        new EggCannonBullet(fn_801EB304(fn_8001C4F8(), 11), *AsVec3f(start), *AsVec3f(direction), enemy->m_position);
        fn_801D54F4(fn_80053164(), m_fleet->m_type->m_sounds[1], m_barrelChara.get(), 0, 1);
        m_flags.Reset(0);
    }
}

void EggCannon::fn_800CEC68() {
    fn_800CEBE8();
    fn_800CEA8C();
    fn_800CE9E8();
    fn_800CE858();
    m_base->fn_80162EF4();
    m_base->fn_8016108C();
    m_barrel->fn_80162EF4();
    m_barrel->fn_8016108C();
}

// fn_800CEBE8: find base
void EggCannon::fn_800CEBE8() {
    if (m_base.get() != 0) {
        u32 node = m_fleet->m_type->m_cannonNodes[m_index];
        fn_80169EF0(&m_baseMatrix, m_fleet->m_model, m_fleet->m_holder->m_params.type, node);
    }
}

// fn_800CEB20: aim base
void EggCannon::fn_800CEB20(boost::shared_ptr<CharInfo> enemy, float dt) {
    Mtx34f matrix;
    fn_8040C148(&matrix, &(const Mtx34f &)fn_8040BEF8(&m_baseMatrix));
    Vector3 local(AsVector3(fn_8040B67C(&matrix, &enemy->m_position)));
    Vector3 forward(0.0f, 0.0f, 1.0f);
    local.y = 0.0f;
    fn_8040CE74(AsVec3f(local));
    Vector3 side(AsVector3(fn_8040CFB8(AsVec3f(forward), AsVec3f(local))));
    m_baseAngle = fn_8040F8FC(AsVec3f(forward), AsVec3f(local));
    if (side.y < 0.0f) {
        m_baseAngle = -m_baseAngle;
    }
}

// fn_800CEA8C: place base
void EggCannon::fn_800CEA8C() {
    if (m_base.get() != 0) {
        Mtx34f turn;
        fn_8040C148(&turn, &lbl_805E0720);
        fn_8040B848(&turn, m_baseAngle);
        fn_8040C148(&m_baseMatrix, &(const Mtx34f &)fn_8001E044(&m_baseMatrix, &turn));
        fn_80049690(m_baseChara.get(), &m_baseMatrix);
        fn_800493C4(&m_baseChara->m_rotation, &m_baseMatrix);
        m_base->fn_801633DC(&m_baseMatrix);
    }
}

// fn_800CE9E8: find barrel
void EggCannon::fn_800CE9E8() {
    if (m_barrel.get() != 0) {
        fn_80169EF0(&m_barrelMatrix, m_base, 2, 0xFDF60);
    }
}

// fn_800CE900: aim barrel
void EggCannon::fn_800CE900(boost::shared_ptr<CharInfo> enemy, float dt) {
    Mtx34f matrix;
    fn_8040C148(&matrix, &(const Mtx34f &)fn_8040BEF8(&m_barrelMatrix));
    Vector3 local(AsVector3(fn_8040B67C(&matrix, &enemy->m_position)));
    Vector3 forward(0.0f, 1.0f, 0.0f);
    local.x = 0.0f;
    fn_8040CE74(AsVec3f(local));
    Vector3 side(AsVector3(fn_8040CFB8(AsVec3f(forward), AsVec3f(local))));
    m_barrelAngle = fn_8040F8FC(AsVec3f(forward), AsVec3f(local));
    m_barrelAngle = fn_80070460(m_barrelAngle, fn_8000AB90(0.0f), fn_8000AB90(60.0f));
}

// fn_800CE858: place barrel
void EggCannon::fn_800CE858() {
    if (m_barrel.get() != 0) {
        Mtx34f turn;
        fn_8040C148(&turn, &lbl_805E0720);
        fn_8040B884(&turn, m_barrelAngle);
        fn_8040C148(&m_barrelMatrix, &(const Mtx34f &)fn_8001E044(&m_barrelMatrix, &turn));
        fn_80049690(m_barrelChara.get(), &m_barrelMatrix);
        fn_800493C4(&m_barrelChara->m_rotation, &m_barrelMatrix);
        m_barrel->fn_801633DC(&m_barrelMatrix);
    }
    if (m_target.get() != 0) {
        m_target->fn_800CCE38(&m_barrelChara->m_position);
    }
}

void EggCannon::fn_800CE6BC() {
    if (!m_fleet->m_flags.Test(1)) {
        if (m_fleet->m_smoke.get() != 0) {
            fn_80167010(m_fleet->m_smoke.get(), m_fleet->m_type->m_cannonSmoke[m_index]);
        }
        fn_8034DF48(8, -2);
    }
    {
        UnkDebrisParam_8015F0B8 debris(boost::shared_ptr<CharInfo>(m_baseChara), 0);
        debris.model = fn_80012700(fn_800122D4(), 1, "CN0402EGGCANONBASEBRK.DFF");
        *(float *)&debris.field_0x38[0x40 - 0x38] = m_baseChara->m_position.y;
        debris.scale = 1.0f;
        ((u8 *)&debris.field_0x48)[2] = 0;
        debris.field_0x54 = 1;
        fn_8015D93C(&debris);
    }
    {
        UnkDebrisParam_8015F0B8 debris(boost::shared_ptr<CharInfo>(m_barrelChara), 0);
        debris.model = fn_80012700(fn_800122D4(), 1, "CN0402EGGCANONBRLBRK.DFF");
        *(float *)&debris.field_0x38[0x40 - 0x38] = m_baseChara->m_position.y;
        debris.scale = 1.0f;
        ((u8 *)&debris.field_0x48)[2] = 0;
        debris.field_0x54 = 1;
        fn_8015D93C(&debris);
    }
}

void EggCannon::fn_800CE5E4(AttackCallbackParam &param) {
    EggFleetData *data = dynamic_cast<EggFleetData *>(m_fleet->m_owner->m_adapterState);
    data->m_cannonHealth[m_index] -= param.m_damage;
    param.m_result = 1;
    if (data->m_cannonHealth[m_index] < 0.0001f) {
        if (!m_fleet->fn_800CC39C(m_index)) {
            m_fleet->fn_800CCA64(fn_8015D570(param), 12.0f);
            m_fleet->fn_800CC330(m_index);
        }
        param.m_result = 3;
    }
}

EggFleet::EggFleet(FleetHolder *holder, UnkPlacement_800C9CD0 *owner)
    : m_holder(holder), m_owner(owner), m_state(0), m_travel(0.0f), m_hitTime(0.0f) {
    m_type = &lbl_80522CC8[m_holder->m_params.type];
    m_chara = fn_8015CD90(0x30, 4);
    m_chara->field_0x30 = 1;
    fn_800CCE5C(owner);
    if (owner->m_adapterState == 0) {
        EggFleetData *data = new EggFleetData;
        fn_800C9930(owner, data);
        data->m_health = m_type->m_health;
        for (u32 i = 0; i < m_type->m_cannonCount; i++) {
            data->m_cannonHealth[i] = 4.0f;
        }
    }
    m_model = fn_8015F800(1, "EGGFLEET.BIN");
    m_model->fn_80162A68(m_holder->m_params.type, 0);
    fn_80161FC8(m_model.get(), m_holder->m_params.type, m_chara);
    {
        boost::shared_ptr<CharaColliAttack> collision =
            fn_80161428(m_model.get(), m_holder->m_params.type).lock();
        if (collision.get() != 0) {
            collision->field_0x54 = 0;
            collision->field_0x55 = 1;
            collision->m_attackCallback = AttackCallback(boost::bind(&EggFleet::fn_800CCB48, this, _1));
        }
    }
    m_target = fn_801E72DC(0x800);
    m_target->SetFlags(1);
    m_missionTarget = fn_802B4254(0, m_type->m_targetType);
    fn_802B4498(m_missionTarget.get(), m_type->m_targetRadius);
    fn_802B4510(m_missionTarget.get(), 1);
    fn_800CCCF8();
    m_smoke = fn_80166AF4();
    {
        UnkParticleAttach_80169D00 attach;
        attach.ctrl = m_smoke;
        fn_8015FA78(m_model.get(), fn_80169D00, &attach);
        if (m_type->m_smokes) {
            fn_80167010(m_smoke.get(), m_type->m_smoke);
        }
    }
    m_cannons.clear();
    m_deadCannons.clear();
    m_cannons.reserve(m_type->m_cannonCount);
    m_deadCannons.reserve(m_type->m_cannonCount);
    for (u32 i = 0; i < m_type->m_cannonCount; i++) {
        m_cannons.push_back(boost::shared_ptr<EggCannon>(new EggCannon(i, this)));
    }
}

EggFleet::~EggFleet() {
    m_sound.fn_801D455C();
}

#pragma opt_propagation off
void EggFleet::fn_800CCF30(float dt) {
    if (!m_deadCannons.empty()) {
        for (std::vector<u32>::iterator it = m_deadCannons.begin(); it != m_deadCannons.end(); ++it) {
            fn_800CC260(*it);
        }
        m_deadCannons.clear();
    }
    switch (m_state) {
    case 0:
        if (m_flags.Test(0)) {
            m_sound = fn_801D3EF0(m_type->m_sounds[0], this);
            m_fireTime = m_holder->m_params.fireTiming;
            m_state = 1;
            m_flags.Reset(0);
        }
        break;
    case 1:
        if (m_flags.Test(1)) {
            fn_800CC814();
            fn_800CC4C4();
            m_flags.Reset(1);
        }
        break;
    case 2:
        if (m_flags.Test(2)) {
            m_smoke = fn_80166AF4();
            UnkParticleAttach_80169D00 attach;
            attach.ctrl = m_smoke;
            fn_8015FA78(m_model.get(), fn_80169D00, &attach);
            fn_80167448(m_smoke.get(), -1);
            fn_80167010(m_smoke.get(), -1);
            m_flags.Reset(2);
        }
        break;
    }
    switch (m_state) {
    case 0:
        if (fn_800CCBBC()) {
            m_flags.Set(0);
        }
        break;
    case 1:
        if (m_travel < m_holder->m_params.moveLength) {
            Vec3f step(0.0f, 0.0f, 1.0f);
            float distance = dt * m_holder->m_params.moveSpeed;
            m_travel += distance;
            if (m_travel > m_holder->m_params.moveLength) {
                float over = m_travel - m_holder->m_params.moveLength;
                m_travel = m_holder->m_params.moveLength;
                distance -= over;
            }
            fn_800091D0(&step, &(const Vec3f &)fn_8040D044(&step, m_chara->m_rotation.z));
            fn_800091D0(&step, &(const Vec3f &)fn_8040D118(&step, m_chara->m_rotation.x));
            fn_800091D0(&step, &(const Vec3f &)fn_8040D0AC(&step, m_chara->m_rotation.y));
            fn_8040CE38(&step, distance);
            AddVector(m_chara->m_position, step);
        }
        if (!m_cannons.empty()) {
            m_fireTime -= dt;
            if (m_fireTime < 0.0f) {
                u32 index = fn_8040EA90(m_cannons.size());
                m_cannons.at(index)->Fire();
                m_fireTime = m_holder->m_params.fireTiming;
            }
        }
        break;
    case 2:
        if (m_holder->m_params.type == 0) {
            boost::shared_ptr<_stMtnPlayWork> work = fn_801602B4(m_model.get(), 0).lock();
            if (work.get() != 0 && fn_80416F28(work.get(), 0, 3, 1) != 0) {
                m_holder->m_flags |= 1;
            }
        }
        break;
    }
    fn_800CCCF8();
    m_model->fn_80162FB0(dt);
    if (m_smoke.get() != 0) {
        fn_8016761C(m_smoke.get(), dt);
    }
    if (m_flags.Test(3)) {
        m_hitTime -= dt;
        if (m_hitTime < 0.0f) {
            fn_8016271C(m_model.get());
            m_flags.Set(4);
            m_flags.Reset(3);
        } else if (lbl_8057D6A0.m_frame & 2) {
            fn_80162790(m_model.get());
        } else {
            fn_8016271C(m_model.get());
        }
    } else {
        m_flags.Reset(4);
    }
    for (boost::shared_ptr<EggCannon> *it = m_cannons.begin(); it != m_cannons.end(); ++it) {
        (*it)->fn_800CECCC(dt);
    }
}
#pragma opt_propagation reset

void EggFleet::fn_800CCEB4() {
    fn_800CCE5C(m_owner);
    fn_800CCCF8();
    m_model->fn_80162EF4();
    m_model->fn_8016108C();
    fn_800CC130();
    for (boost::shared_ptr<EggCannon> *it = m_cannons.begin(); it != m_cannons.end(); ++it) {
        (*it)->fn_800CEC68();
    }
}

void EggFleet::fn_800CCE5C(UnkPlacement_800C9CD0 *owner) {
    fn_800C9F14(owner, &m_chara->m_position);
    fn_800C9ED4(owner, &m_chara->m_rotation);
    m_state = 0;
    m_travel = 0.0f;
}

/* Moves the sound to position (declared in Game/GadgetSound.h). */
extern "C" inline void fn_800CCE14(UnkSoundHandle_801D3DC8 *sound, const Vec3f *position) {
    AsVector3(sound->m_position) = AsVector3(*position);
}

void EggFleet::fn_800CCCF8() {
    Vector3 position(AsVector3(m_chara->m_position));
    position.z -= m_type->m_height;
    Mtx34f matrix;
    fn_8040C148(&matrix, &lbl_805E0720);
    fn_8040B59C(&matrix, &m_chara->m_position);
    fn_8040B80C(&matrix, m_chara->m_rotation.z);
    fn_8040B884(&matrix, m_chara->m_rotation.x);
    fn_8040B848(&matrix, m_chara->m_rotation.y);
    if (m_model.get() != 0) {
        m_model->fn_801633DC(&matrix);
    }
    if (m_target.get() != 0) {
        m_target->fn_800CCE38(AsVec3f(position));
    }
    if (m_missionTarget.get() != 0) {
        Vector3 offset(AsVector3(fn_8040B618(&matrix, m_type->m_targetOffset)));
        const Vec3f &at = fn_8040CDD0(AsVec3f(offset), &m_chara->m_position);
        fn_802B44C8(m_missionTarget.get(), &at);
    }
    if (m_sound.m_id != 0) {
        fn_800CCE14(&m_sound, AsVec3f(position));
    }
}

bool EggFleet::fn_800CCBBC() {
    boost::shared_ptr<CharInfo> enemy = fn_800A8A7C(fn_80074194(), &m_chara->m_position).lock();
    if (enemy.get() == 0) {
        return false;
    }
    Vector3 here(AsVector3(m_chara->m_position));
    Vector3 there(AsVector3(enemy->m_position));
    here.y = 0.0f;
    there.y = 0.0f;
    Vector3 offset(AsVector3(((VectorSubtractFn)fn_8040CD74)(AsVec3f(there), AsVec3f(here))));
    if (fn_8040CF50(AsVec3f(offset)) > m_holder->m_params.range) {
        return false;
    }
    if (enemy->m_position.y - m_chara->m_position.y > m_holder->m_params.height) {
        return false;
    }
    return true;
}

void EggFleet::fn_800CCB48(AttackCallbackParam &param) {
    param.m_result = 1;
    fn_800CCA64(fn_8015D570(param), param.m_damage);
    if (m_flags.Test(1)) {
        param.m_result = 3;
    }
}

void EggFleet::fn_800CCA64(const boost::shared_ptr<CharInfo> &attacker, float damage) {
    if (!m_flags.Test(1) && m_state != 2) {
        EggFleetData *data = dynamic_cast<EggFleetData *>(m_owner->m_adapterState);
        data->m_health -= damage;
        if (data->m_health < 0.0001f) {
            m_flags.Set(1);
            m_flags.Reset(3);
            if (attacker.get() != 0) {
                fn_8020642C(attacker, m_type->m_reward);
            }
        } else {
            m_flags.Set(3);
            m_hitTime = 0.5f;
        }
    }
}

// fn_800CC814: sink
void EggFleet::fn_800CC814() {
    m_sound.fn_801D455C();
    Vector3 position(AsVector3(m_chara->m_position));
    position.z -= m_type->m_height;
    fn_801D54F4(fn_80053164(), m_type->m_sounds[2], &position, 0, 1);
    for (boost::shared_ptr<EggCannon> *it = m_cannons.begin(); it != m_cannons.end(); ++it) {
        (*it)->fn_800CE6BC();
    }
    m_cannons.clear();
    fn_8000D664(fn_80009548(), 0, 2.0f, 1.0f, 20.0f);
    fn_8034DE74(7, -2, 2.0f);
    fn_800C9B04(m_owner);
    {
        boost::shared_ptr<Mission::Mission> mission = fn_800740E4(fn_8006D6A8(), 0).lock();
        Mission::Mission *target = mission.get();
        if (target != 0) {
            target->AddCount(1, 0);
        }
    }
    fn_800CC978(&m_missionTarget);
    m_state = 2;
}

// fn_800CC4C4: wreck
void EggFleet::fn_800CC4C4() {
    if (m_holder->m_params.type == 0) {
        m_smoke.reset();
        m_model->fn_80162804();
        m_model->fn_80162A68(5, 0);
        m_model->fn_80160C28(0);
        m_model->fn_80160B18(0);
        fn_800CCCF8();
        m_flags.Set(2);
        fn_80161230(m_model.get(), m_holder->m_params.type, -1);
    } else {
        fn_80162790(m_model.get());
        fn_80161230(m_model.get(), m_holder->m_params.type, -1);
        m_smoke.reset();
        m_smoke = fn_80166AF4();
        {
            UnkParticleAttach_80169D00 attach;
            attach.ctrl = m_smoke;
            fn_8015FA78(m_model.get(), fn_80169D00, &attach);
        }
        fn_80167448(m_smoke.get(), 9);
    }
    m_target.reset();
}

// fn_800CC39C: is cannon dead
bool EggFleet::fn_800CC39C(u32 index) {
    if (!m_deadCannons.empty()) {
        for (std::vector<u32>::iterator it = m_deadCannons.begin(); it != m_deadCannons.end(); ++it) {
            if (*it == index) {
                return true;
            }
        }
    }
    return false;
}

// fn_800CC330: add dead cannon
void EggFleet::fn_800CC330(u32 index) {
    m_deadCannons.push_back(index);
}

// fn_800CC260: remove cannon
void EggFleet::fn_800CC260(u32 index) {
    for (boost::shared_ptr<EggCannon> *it = m_cannons.begin(); it != m_cannons.end(); ++it) {
        if (index == (*it)->m_index) {
            (*it)->fn_800CE6BC();
            m_cannons.erase(it);
            return;
        }
    }
}

// fn_800CC130: show debug
void EggFleet::fn_800CC130() {
    UnkDebugLine_80020A20 segment;
    Vec3f position;
    Vec3f rotation(0.0f, 0.0f, 0.0f);
    fn_800C9F14(m_owner, &position);
    fn_800C9ED4(m_owner, &rotation);
    fn_802E0C60(&position, Vec3f(0.5f * lbl_805FAD38, 0.0f, 0.0f), 0, m_holder->m_params.height,
                m_holder->m_params.range);
    Vec3f direction(0.0f, 0.0f, 1.0f);
    fn_800091D0(&direction, &(const Vec3f &)fn_8040D044(&direction, rotation.z));
    fn_800091D0(&direction, &(const Vec3f &)fn_8040D118(&direction, rotation.x));
    fn_800091D0(&direction, &(const Vec3f &)fn_8040D0AC(&direction, rotation.y));
    fn_8040CE38(&direction, m_holder->m_params.moveLength);
    fn_80020A20(&segment, &position, &(const Vec3f &)fn_8040CDD0(&position, &direction));
    fn_802E0AA0(&segment, &lbl_805F06D8, 5.0f);
}

FleetHolder::FleetHolder(Task *parent, UnkPlacement_800C9CD0 *owner) : Gadget(parent, owner) {
    m_name = lbl_805E4DFC;
    fn_800CBC38(owner);
}

FleetHolder::~FleetHolder() {}

extern "C" void fn_800CC030(void) {
    fn_8006B474("EGGFLEET.BIN", 1);
}

extern "C" void fn_800CC02C(void) {}

void FleetHolder::fn_800CBFC8(UnkPlacement_800C9CD0 *owner) {
    FleetHolder *holder = new FleetHolder(fn_801EB304(fn_8001C4F8(), 11), owner);
    holder->fn_800CBD58(owner);
}

// fn_800CBD58: create fleet
void FleetHolder::fn_800CBD58(UnkPlacement_800C9CD0 *owner) {
    m_fleet = boost::shared_ptr<EggFleet>(new EggFleet(this, owner));
}

void FleetHolder::vf_0x10(float dt) {
    if (m_fleet) {
        m_fleet->fn_800CCF30(dt);
    }
}

void FleetHolder::vf_0x18(UnkPlacement_800C9CD0 *owner) {
    FleetHolderParams params = m_params;
    fn_800CBC38(owner);
    if (params.type != m_params.type) {
        fn_800CBD58(owner);
    }
    m_fleet->fn_800CCEB4();
}

void FleetHolder::fn_800CBC38(UnkPlacement_800C9CD0 *owner) {
    fn_800C9DBC(owner, &m_params, sizeof(m_params));
    m_params.range = 10.0f * m_params.range;
    m_params.height = 0.5f * (10.0f * m_params.height);
    m_params.moveLength = 10.0f * m_params.moveLength;
    m_params.moveSpeed = 10.0f * m_params.moveSpeed;
}

const char *FleetHolder::lbl_805E4DFC = "FleetHolder";

extern "C" const char *fn_800CBC20(UnkLabelQuery_800CBC20 *query) {
    return query->m_table[query->m_index].label;
}

void Gadget::fn_800CBC1C() {}

/* The parameter table and the type record. */
GadgetParamDesc lbl_80522D78[] = {
    {2, "0:BATTLE 1:MOTHER", 0, 0, 1, 0.0f, 0.0f, 0.0f, fn_800CBC20, 0},
    {4, "RANGE_R m", 0, 0, 0, 100.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "RANGE_HEIGHT m", 0, 0, 0, 50.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "MOVE_LENGHT m", 0, 0, 0, 0.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "MOVE_SPEED m/s", 0, 0, 0, 2.0f, 0.0f, 65536.0f, fn_800CBC20, 0},
    {4, "FIRE_TIMING s", 0, 0, 0, 20.0f, 0.1f, 65536.0f, fn_800CBC20, 0},
    {0, 0, 0, 0, 0, 0.0f, 0.0f, 0.0f, 0, 0},
};

GadgetClassDesc lbl_80522E90 = {
    "EggFleet", fn_800CC030, fn_800CC02C, FleetHolder::fn_800CBFC8, 0, 0, 0x1069, 1, 0, 0x1E, lbl_80522D78,
};

#include <vector_impl>
