/* Bazooka (class name from RTTI: Weapon::Bazooka): a cannon, weapon type 0xD, whose firing
 * effects are a sound, a muzzle flash and a second effect at the model's node 1. The code is
 * Game/WeaponSpecialHealCannon.cpp's with its own effects and type records. File name inferred from
 * the class name. Method names are inferred. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). */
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

static const char *s_taskName = "Bazooka";

/* The effects of the weapon model and of the item's model (meanings inferred). */
static const UnkWeaponEffect_80063428 lbl_804ACCD0[] = {
    {-1, 0x2328, 0x36, -1, 0, 0},
    {0x233C, -1, 0x37, -1, 0, 0},
};

// lbl_805F1EB0: sounds
static const u32 lbl_805F1EB0[] = {0x2329, 0x2332};

// lbl_804ACD00: effect set
static const UnkWeaponEffectSet_80063428 lbl_804ACD00 = {lbl_804ACCD0, 2, lbl_805F1EB0, 2};

// lbl_804ACD10: item effects
static const UnkWeaponEffect_80063428 lbl_804ACD10[] = {
    {-1, 0x801, 0x36, -1, 0, 0},
    {0x233C, -1, 0x37, -1, 0, 0},
};

// lbl_805F1EB8: item sounds
static const u32 lbl_805F1EB8[] = {0x2328, 0x801};

// lbl_804ACD40: item effect set
static const UnkWeaponEffectSet_80063428 lbl_804ACD40 = {lbl_804ACD10, 2, lbl_805F1EB8, 2};

namespace Weapon {

class Bazooka : public WeaponCannonBase {
  public:
    Bazooka(const boost::weak_ptr<CharInfo> &owner) : WeaponCannonBase(owner, 0xD, &lbl_804ACD00) {}
    virtual ~Bazooka() {}
    virtual bool vf_0x2C() {
        return 1;
    }
    virtual void vf_0x38();

    static WeaponBase *fn_8005D21C(const boost::weak_ptr<CharInfo> &owner);
    static Item *fn_8005D1DC();
};
SIZE_ASSERT(Bazooka, 0x3C);

} // namespace Weapon

/* A distance (name inferred). As a call it is not a constant expression, so the records' values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

namespace Weapon {

void Bazooka::vf_0x38() {
    m_model->fn_80063258(1);
    const Mtx34f *muzzle = m_model->fn_80063234(0);
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_801D53C4(fn_80053164(), 0x2015, &position, 0, 1, 0, 0);
    fn_8005E418(m_model->fn_80063234(0), 0xF7, m_owner);
    fn_8005E418(m_model->fn_80063234(1), 0xFD, m_owner);
}

} // namespace Weapon

/* The type's load and release hooks (names inferred). */
static void fn_8005D2B0() {
    fn_803A953C("%s::Initialize\n", s_taskName);
    fn_8006B50C(0x36, 0);
    fn_8006B50C(0x37, 0);
    fn_80051CC8(0xD);
    fn_8005B760(0xD);
}

static void fn_8005D278() {
    fn_803A953C("%s::Finalize\n", s_taskName);
    fn_80051C80(0xD);
}

Weapon::WeaponBase *Weapon::Bazooka::fn_8005D21C(const boost::weak_ptr<CharInfo> &owner) {
    return new Bazooka(owner);
}

Weapon::Item *Weapon::Bazooka::fn_8005D1DC() {
    return new Item(&lbl_804ACD40);
}

UnkWeaponTaskInfo lbl_8051E660 = {
    s_taskName, fn_8005D2B0, fn_8005D278, 0, 0, 0x80, 0x00DD0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051E684 = {
    s_taskName, Weapon::Bazooka::fn_8005D21C, Weapon::Bazooka::fn_8005D1DC, 0, Span(1.0f), Span(5.0f),
    6, 1, 0x2002, 1.0f, 1.0f, 0x3F800000,
};
