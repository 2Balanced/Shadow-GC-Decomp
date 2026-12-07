/* The shots of the weapons: the UnkShotInfo_80051D10 (Game/WeaponBullet.h) a weapon fires from its muzzle
 * matrix, forwards, toward a point or toward a locked target, with the weapon's owner and its side
 * (0 for a player's weapon, whose shots also take the player's velocity as their aim toward a
 * locked target), the two UnkShotInfo_80051D10 constructors, and the weapon system's two empty hooks (see
 * Game/WeaponTable.cpp). Other units call the functions by their addresses, so they keep those
 * names. The unit has no class of its own; the file name and the other names are inferred.
 * Definitions are in reverse address order (deferred inlining emits functions last-defined
 * first).
 *
 * The macros below remove the local shared_ptr/base and bad_weak_ptr bodies and records, reducing
 * our .text from 3400 to 2612 bytes against retail's 1404 (the linker folds the rest). The side
 * the UnkShotInfo_80051D10 constructors take is an int since wave 39: declared bool, GC/2.7 zero-extends it
 * (clrlwi) before storing it in the 32-bit m_side, and retail stores the register as it is. The
 * callers keep their side in an int too (a bool local is zero-extended at the call), and
 * Game/EggLastMech.cpp passes `type == 1 ? 1 : 0', which GC/2.7 compiles without the mask a
 * bool-to-int conversion gets. */
#define BOOST_SP_EXTERN_BASE_DESTRUCTOR
#define BOOST_SP_EXTERN_COUNTED_DESTRUCTORS
#define BOOST_SP_NO_BAD_WEAK_PTR
#include "Game/CharInfo.h"
#include "Game/MathTypes.h"
#include "Game/WeaponBase.h"
#include "Game/WeaponBullet.h"
#include "Game/WeaponLockonTarget.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"

using Weapon::LockonTarget;
using Weapon::UnkShotInfo_80051D10;
using Weapon::WeaponBase;

extern "C" {
/* The owner of a weapon (Game/WeaponRocketLauncher.cpp). */
boost::weak_ptr<CharInfo> fn_80065034(const WeaponBase *weapon);
/* The translation of a matrix, and a direction taken through a matrix (see Game/WeaponItem.cpp). */
Vec3f fn_8040FB08(const Mtx34f *matrix);
Vec3f fn_8040B618(const Mtx34f *matrix, const Vec3f *vector);
/* A vector set to zero, and normalised (see Game/BirdBase.cpp and Game/BulletCannon.cpp). */
void fn_8040CE60(Vec3f *vector);
Vec3f fn_8040CEE8(const Vec3f &vector);
}

/* fn_8040CD74 called as returning a - b by value (see Game/ArkCannon.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* The shot of a cannon from muzzle, forwards (other units call it by its address). */
extern "C" UnkShotInfo_80051D10 fn_80069540(WeaponBase *weapon, const Mtx34f *muzzle) {
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    Vec3f direction;
    fn_800091EC(&direction, &(const Vec3f &)fn_8040B618(muzzle, &(const Vec3f &)Vec3f(0.0f, 0.0f, 1.0f)));
    boost::shared_ptr<CharInfo> owner = fn_80065034(weapon).lock();
    int side;
    if (owner.get() != 0 && owner->field_0x5C == 1) {
        side = 0;
    } else {
        side = 1;
    }
    return UnkShotInfo_80051D10(fn_80065034(weapon), side, position, direction);
}

/* The shot of a gun from muzzle, forwards, with aim (other units call it by its address). */
extern "C" UnkShotInfo_80051D10 fn_80069424(WeaponBase *weapon, const Mtx34f *muzzle, const Vec3f *aim) {
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    Vec3f direction;
    fn_800091EC(&direction, &(const Vec3f &)fn_8040B618(muzzle, &(const Vec3f &)Vec3f(0.0f, 0.0f, 1.0f)));
    boost::shared_ptr<CharInfo> owner = fn_80065034(weapon).lock();
    int side;
    if (owner.get() != 0 && owner->field_0x5C == 1) {
        side = 0;
    } else {
        side = 1;
    }
    return UnkShotInfo_80051D10(fn_80065034(weapon), side, position, direction, *aim);
}

namespace Weapon {

UnkShotInfo_80051D10::UnkShotInfo_80051D10(const boost::weak_ptr<CharInfo> &owner, int side, const Vec3f &position,
                   const Vec3f &direction, const Vec3f &aim)
    : m_owner(owner), m_position(position), m_direction(direction), m_aim(aim), m_side(side) {}

} // namespace Weapon

/* The shot of a gun from muzzle toward target, with aim (other units call it by its address). */
extern "C" UnkShotInfo_80051D10 fn_80069298(WeaponBase *weapon, const Mtx34f *muzzle, const Vec3f *aim,
                                const Vec3f *target) {
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    Vec3f direction;
    fn_800091EC(&direction, &(const Vec3f &)fn_8040CEE8(((VectorSubtractFn)fn_8040CD74)(target, &position)));
    boost::shared_ptr<CharInfo> owner = fn_80065034(weapon).lock();
    int side;
    if (owner.get() != 0 && owner->field_0x5C == 1) {
        side = 0;
    } else {
        side = 1;
    }
    return UnkShotInfo_80051D10(fn_80065034(weapon), side, position, direction, *aim);
}

namespace Weapon {

UnkShotInfo_80051D10::UnkShotInfo_80051D10(const boost::weak_ptr<CharInfo> &owner, const boost::shared_ptr<LockonTarget> &target,
                   int side, const Vec3f &position, const Vec3f &direction, const Vec3f &aim)
    : m_owner(owner), m_target(target), m_position(position), m_direction(direction), m_aim(aim),
      m_side(side) {}

} // namespace Weapon

/* The shot of a lock-on weapon from muzzle toward target, aimed along a player owner's velocity
 * (other units call it by its address). */
extern "C" UnkShotInfo_80051D10 fn_800690E4(WeaponBase *weapon, const Mtx34f *muzzle,
                                const boost::shared_ptr<LockonTarget> &target) {
    Vec3f aim;
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    Vec3f direction;
    fn_800091EC(&direction, &(const Vec3f &)fn_8040B618(muzzle, &(const Vec3f &)Vec3f(0.0f, 0.0f, 1.0f)));
    boost::shared_ptr<CharInfo> owner = fn_80065034(weapon).lock();
    int side;
    if (owner.get() != 0 && owner->field_0x5C == 1) {
        side = 0;
        fn_800091D0(&aim, &owner->field_0x18);
    } else {
        side = 1;
        fn_8040CE60(&aim);
    }
    return UnkShotInfo_80051D10(fn_80065034(weapon), target, side, position, direction, aim);
}

/* The weapon system's start and end hooks for the shots (both empty; names inferred). */
extern "C" void fn_800690E0(void) {}

extern "C" int fn_800690D8(void) {
    return 0;
}
