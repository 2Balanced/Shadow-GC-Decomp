/* Grenade (class name from RTTI: Weapon::Grenade): a cannon, weapon type 0xC, whose firing effects
 * are a sound and a muzzle flash. The code is Game/WeaponBlackBarrel.cpp's with its own effects and
 * type records. File name inferred from the class name. Method names are inferred. Definitions are
 * in reverse address order (deferred inlining emits functions last-defined first). */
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

static const char *s_taskName = "Grenade";

/* The effects of the weapon model and of the item's model (meanings inferred). */
static const UnkWeaponEffect_80063428 lbl_804AD2F8[] = {
    {-1, 0x2328, 0x35, -1, 0, 0},
};

// lbl_805F1F90: sounds
static const u32 lbl_805F1F90[] = {0x2329};

// lbl_804AD310: effect set
static const UnkWeaponEffectSet_80063428 lbl_804AD310 = {lbl_804AD2F8, 1, lbl_805F1F90, 1};

// lbl_804AD320: item effects
static const UnkWeaponEffect_80063428 lbl_804AD320[] = {
    {-1, 0x801, 0x35, -1, 0, 0},
};

// lbl_805F1F94: item sounds
static const u32 lbl_805F1F94[] = {0x2328, 0x801};

// lbl_804AD338: item effect set
static const UnkWeaponEffectSet_80063428 lbl_804AD338 = {lbl_804AD320, 1, lbl_805F1F94, 2};

namespace Weapon {

class Grenade : public WeaponCannonBase {
  public:
    Grenade(const boost::weak_ptr<CharInfo> &owner) : WeaponCannonBase(owner, 0xC, &lbl_804AD310) {}
    virtual ~Grenade() {}
    virtual void vf_0x38();

    static WeaponBase *fn_8005E9F0(const boost::weak_ptr<CharInfo> &owner);
    static Item *fn_8005E9B0();
};
SIZE_ASSERT(Grenade, 0x3C);

} // namespace Weapon

/* A distance (name inferred). As a call it is not a constant expression, so the records' values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

namespace Weapon {

void Grenade::vf_0x38() {
    const Mtx34f *muzzle = m_model->fn_80063234(0);
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_801D53C4(fn_80053164(), 0x2013, &position, 0, 1, 0, 0);
    fn_8005E418(m_model->fn_80063234(0), 0xF2, m_owner);
}

} // namespace Weapon

/* The type's load and release hooks (names inferred). */
static void fn_8005EA84() {
    fn_803A953C("%s::Initialize\n", s_taskName);
    fn_8006B50C(0x35, 0);
    fn_80051CC8(0xC);
    fn_8005B760(0xC);
}

static void fn_8005EA4C() {
    fn_803A953C("%s::Finalize\n", s_taskName);
    fn_80051C80(0xC);
}

Weapon::WeaponBase *Weapon::Grenade::fn_8005E9F0(const boost::weak_ptr<CharInfo> &owner) {
    return new Grenade(owner);
}

Weapon::Item *Weapon::Grenade::fn_8005E9B0() {
    return new Item(&lbl_804AD338);
}

UnkWeaponTaskInfo lbl_8051EA68 = {
    s_taskName, fn_8005EA84, fn_8005EA4C, 0, 0, 0x80, 0x00DC0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051EA8C = {
    s_taskName, Weapon::Grenade::fn_8005E9F0, Weapon::Grenade::fn_8005E9B0, 0, Span(1.0f), Span(5.0f),
    6, 1, 0x2002, 0.0f, 1.0f, 0x3F800000,
};
