/* BigBarrel (class name from RTTI: Weapon::BigBarrel): a cannon, weapon type 0x10, whose firing
 * effects are a sound and a muzzle flash. The code is Game/WeaponBazooka.cpp's with its own effects
 * and type records. File name inferred from the class name. Method names are inferred. Definitions
 * are in reverse address order (deferred inlining emits functions last-defined first). */
#include "Effect/System/EffectElement.h"
#include "Game/CharInfo.h"
#include "Game/GadgetUtil.h"
#include "Game/WeaponBase.h"
#include "Game/WeaponCannonBase.h"
#include "Game/WeaponItem.h"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Weapon::UnkWeaponEffect_80063428;
using Weapon::UnkWeaponEffectSet_80063428;
using Weapon::UnkWeaponEffectSub_80063428;

extern "C" {
/* Debug output (behaviour inferred). */
void fn_803A953C(const char *format, ...);
/* Loads resource id (behaviour inferred). */
void fn_8006B50C(int id, int arg1);
/* The bullet types' set-up and clean-up (see WeaponLaserRifle.cpp). */
void fn_80051C80(int type);
void fn_80051CC8(int type);
/* Enables weapon type type (Game/WeaponTable.cpp). */
void fn_8005B760(int type);
/* The translation of a matrix. */
Vec3f fn_8040FB08(const Mtx34f *matrix);
/* Plays sound id at position (see Fan.cpp). */
void fn_801D53C4(void *sound, int id, const Vec3f *position, void *source, int arg4, int arg5,
                 int arg6);
/* Starts effect id at a matrix for owner (see GunBattery.cpp). */
boost::weak_ptr<Effect::System::EffectElement> fn_8005E418(const Mtx34f *matrix, int id,
                                                           const boost::weak_ptr<CharInfo> &owner);
}

static const char *s_taskName = "BigBarrel";

/* The effects of the weapon model and of the item's model (meanings inferred). */
// lbl_804ACDBC: effect subs
static const UnkWeaponEffectSub_80063428 lbl_804ACDBC[] = {
    {0x67, 0, 0},
};

static const UnkWeaponEffect_80063428 lbl_804ACDC8[] = {
    {-1, 0x2328, 7, -1, 0, 0},
    {0x251C, -1, 0xA, 0x58, lbl_804ACDBC, 1},
    {0x251C, -1, 8, -1, 0, 0},
    {0x251C, -1, 9, -1, 0, 0},
};

// lbl_805F1EC8: sounds
static const u32 lbl_805F1EC8[] = {0x2329, 0x2329};

// lbl_804ACE28: effect set
static const UnkWeaponEffectSet_80063428 lbl_804ACE28 = {lbl_804ACDC8, 4, lbl_805F1EC8, 2};

// lbl_804ACE38: item effects
static const UnkWeaponEffect_80063428 lbl_804ACE38[] = {
    {-1, 0x801, 7, -1, 0, 0},
    {0x251C, -1, 0xA, 0x58, lbl_804ACDBC, 1},
    {0x251C, -1, 8, -1, 0, 0},
    {0x251C, -1, 9, -1, 0, 0},
};

// lbl_805F1ED0: item sounds
static const u32 lbl_805F1ED0[] = {0x2328, 0x801};

// lbl_804ACE98: item effect set
static const UnkWeaponEffectSet_80063428 lbl_804ACE98 = {lbl_804ACE38, 4, lbl_805F1ED0, 2};

namespace Weapon {

class BigBarrel : public WeaponCannonBase {
  public:
    BigBarrel(const boost::weak_ptr<CharInfo> &owner) : WeaponCannonBase(owner, 0x10, &lbl_804ACE28) {}
    virtual ~BigBarrel() {}
    virtual bool vf_0x2C() {
        return 1;
    }
    virtual void vf_0x38();

    static WeaponBase *fn_8005D4A4(const boost::weak_ptr<CharInfo> &owner);
    static Item *fn_8005D464();
};
SIZE_ASSERT(BigBarrel, 0x3C);

} // namespace Weapon

/* A distance (name inferred). As a call it is not a constant expression, so the records' values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

namespace Weapon {

void BigBarrel::vf_0x38() {
    const Mtx34f *muzzle = m_model->fn_80063234(0);
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_801D53C4(fn_80053164(), 0x201B, &position, 0, 1, 0, 0);
    fn_8005E418(m_model->fn_80063234(0), 0x129, m_owner);
}

} // namespace Weapon

/* The type's load and release hooks (names inferred). */
static void fn_8005D538() {
    fn_803A953C("%s::Initialize\n", s_taskName);
    fn_8006B50C(0x58, 0);
    fn_8006B50C(0x67, 0);
    fn_8006B50C(7, 0);
    fn_8006B50C(0xA, 0);
    fn_8006B50C(8, 0);
    fn_8006B50C(9, 0);
    fn_80051CC8(0x10);
    fn_8005B760(0x10);
}

static void fn_8005D500() {
    fn_803A953C("%s::Finalize\n", s_taskName);
    fn_80051C80(0x10);
}

Weapon::WeaponBase *Weapon::BigBarrel::fn_8005D4A4(const boost::weak_ptr<CharInfo> &owner) {
    return new BigBarrel(owner);
}

Weapon::Item *Weapon::BigBarrel::fn_8005D464() {
    return new Item(&lbl_804ACE98);
}

UnkWeaponTaskInfo lbl_8051E710 = {
    s_taskName, fn_8005D538, fn_8005D500, 0, 0, 0x80, 0x00E00400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051E734 = {
    s_taskName, Weapon::BigBarrel::fn_8005D4A4, Weapon::BigBarrel::fn_8005D464, 0, Span(1.0f), Span(5.0f),
    8, 1, 0x2003, 1.0f, 1.0f, 0x3F800000,
};
