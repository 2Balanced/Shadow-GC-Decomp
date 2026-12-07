/* BlackBarrel (class name from RTTI: Weapon::BlackBarrel): a cannon, weapon type 0xF, whose firing
 * effects are a sound and a muzzle flash. The code is Game/WeaponBigBarrel.cpp's with its own
 * effects and type records, and without the slot 0x2C override. File name inferred from the class
 * name. Method names are inferred. Definitions are in reverse address order (deferred inlining emits
 * functions last-defined first). */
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

static const char *s_taskName = "BlackBarrel";

/* The effects of the weapon model and of the item's model (meanings inferred). */
// lbl_804ACF1C: effect subs
static const UnkWeaponEffectSub_80063428 lbl_804ACF1C[] = {
    {0x66, 0, 0},
};

static const UnkWeaponEffect_80063428 lbl_804ACF28[] = {
    {-1, 0x2328, 3, -1, 0, 0},
    {0x251C, -1, 6, 0x57, lbl_804ACF1C, 1},
    {0x251C, -1, 4, -1, 0, 0},
    {0x251C, -1, 5, -1, 0, 0},
};

// lbl_805F1EE0: sounds
static const u32 lbl_805F1EE0[] = {0x2329, 0x2329};

// lbl_804ACF88: effect set
static const UnkWeaponEffectSet_80063428 lbl_804ACF88 = {lbl_804ACF28, 4, lbl_805F1EE0, 2};

// lbl_804ACF98: item effects
static const UnkWeaponEffect_80063428 lbl_804ACF98[] = {
    {-1, 0x801, 3, -1, 0, 0},
    {0x251C, -1, 6, 0x57, lbl_804ACF1C, 1},
    {0x251C, -1, 4, -1, 0, 0},
    {0x251C, -1, 5, -1, 0, 0},
};

// lbl_805F1EE8: item sounds
static const u32 lbl_805F1EE8[] = {0x2328, 0x801};

// lbl_804ACFF8: item effect set
static const UnkWeaponEffectSet_80063428 lbl_804ACFF8 = {lbl_804ACF98, 4, lbl_805F1EE8, 2};

namespace Weapon {

class BlackBarrel : public WeaponCannonBase {
  public:
    BlackBarrel(const boost::weak_ptr<CharInfo> &owner) : WeaponCannonBase(owner, 0xF, &lbl_804ACF88) {}
    virtual ~BlackBarrel() {}
    virtual void vf_0x38();

    static WeaponBase *fn_8005D71C(const boost::weak_ptr<CharInfo> &owner);
    static Item *fn_8005D6DC();
};
SIZE_ASSERT(BlackBarrel, 0x3C);

} // namespace Weapon

/* A distance (name inferred). As a call it is not a constant expression, so the records' values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

namespace Weapon {

void BlackBarrel::vf_0x38() {
    const Mtx34f *muzzle = m_model->fn_80063234(0);
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_801D53C4(fn_80053164(), 0x2019, &position, 0, 1, 0, 0);
    fn_8005E418(m_model->fn_80063234(0), 0x129, m_owner);
}

} // namespace Weapon

/* The type's load and release hooks (names inferred). */
static void fn_8005D7B0() {
    fn_803A953C("%s::Initialize\n", s_taskName);
    fn_8006B50C(0x57, 0);
    fn_8006B50C(0x66, 0);
    fn_8006B50C(3, 0);
    fn_8006B50C(6, 0);
    fn_8006B50C(4, 0);
    fn_8006B50C(5, 0);
    fn_80051CC8(0xF);
    fn_8005B760(0xF);
}

static void fn_8005D778() {
    fn_803A953C("%s::Finalize\n", s_taskName);
    fn_80051C80(0xF);
}

Weapon::WeaponBase *Weapon::BlackBarrel::fn_8005D71C(const boost::weak_ptr<CharInfo> &owner) {
    return new BlackBarrel(owner);
}

Weapon::Item *Weapon::BlackBarrel::fn_8005D6DC() {
    return new Item(&lbl_804ACFF8);
}

UnkWeaponTaskInfo lbl_8051E7C0 = {
    s_taskName, fn_8005D7B0, fn_8005D778, 0, 0, 0x80, 0x00DF0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051E7E4 = {
    s_taskName, Weapon::BlackBarrel::fn_8005D71C, Weapon::BlackBarrel::fn_8005D6DC, 0, Span(1.0f), Span(5.0f),
    8, 1, 0x2003, 1.0f, 1.0f, 0x3F800000,
};
