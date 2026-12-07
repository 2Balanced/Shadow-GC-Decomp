/* TankCannon (class name from RTTI: Weapon::TankCannon): a cannon, weapon type 0xE, whose model
 * plays a recoil motion when it fires, with a sound and a muzzle flash. The code is
 * Game/WeaponBazooka.cpp's with its own effects and type records. File name inferred from the class
 * name. Method names are inferred. Definitions are in reverse address order (deferred inlining
 * emits functions last-defined first). */
#include "Effect/System/EffectElement.h"
#include "Game/CharInfo.h"
#include "Game/GadgetUtil.h"
#include "Game/WeaponBase.h"
#include "Game/WeaponCannonBase.h"
#include "Game/WeaponItem.h"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Weapon::UnkWeaponEffect_80063428;
using Weapon::UnkWeaponEffectSub_80063428;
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

static const char *s_taskName = "TankCannon";

/* The motions of the weapon model (none, and the recoil), and the parts of the weapon model and of
 * the item's model (meanings inferred). */
static const UnkWeaponEffectSub_80063428 lbl_804AE794[] = {
    {-1, 0, 0},
    {0x73, 0, 0},
};

static const UnkWeaponEffect_80063428 lbl_804AE7AC[] = {
    {-1, 0x2328, 0x38, 0x62, lbl_804AE794, 2},
};

// lbl_805F2250: sounds
static const u32 lbl_805F2250[] = {0x2329};

// lbl_804AE7C4: effect set
static const UnkWeaponEffectSet_80063428 lbl_804AE7C4 = {lbl_804AE7AC, 1, lbl_805F2250, 1};

// lbl_804AE7D4: item effects
static const UnkWeaponEffect_80063428 lbl_804AE7D4[] = {
    {-1, 0x801, 0x38, -1, 0, 0},
};

// lbl_805F2254: item sounds
static const u32 lbl_805F2254[] = {0x2328, 0x801};

// lbl_804AE7EC: item effect set
static const UnkWeaponEffectSet_80063428 lbl_804AE7EC = {lbl_804AE7D4, 1, lbl_805F2254, 2};

namespace Weapon {

class TankCannon : public WeaponCannonBase {
  public:
    TankCannon(const boost::weak_ptr<CharInfo> &owner) : WeaponCannonBase(owner, 0xE, &lbl_804AE7C4) {}
    virtual ~TankCannon() {}
    virtual bool vf_0x2C() {
        return 1;
    }
    virtual void vf_0x38();

    static WeaponBase *fn_80068F10(const boost::weak_ptr<CharInfo> &owner);
    static Item *fn_80068ED0();
};
SIZE_ASSERT(TankCannon, 0x3C);

} // namespace Weapon

/* A distance (name inferred). As a call it is not a constant expression, so the records' values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

namespace Weapon {

void TankCannon::vf_0x38() {
    m_model->fn_80063258(1);
    const Mtx34f *muzzle = m_model->fn_80063234(0);
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_801D53C4(fn_80053164(), 0x2017, &position, 0, 1, 0, 0);
    fn_8005E418(m_model->fn_80063234(0), 0x115, m_owner);
}

} // namespace Weapon

/* The type's load and release hooks (names inferred). */
static void fn_80068FA4() {
    fn_803A953C("%s::Initialize\n", s_taskName);
    fn_8006B50C(0x38, 0);
    fn_8006B50C(0x62, 0);
    fn_8006B50C(0x73, 0);
    fn_80051CC8(0xE);
    fn_8005B760(0xE);
}

static void fn_80068F6C() {
    fn_803A953C("%s::Finalize\n", s_taskName);
    fn_80051C80(0xE);
}

Weapon::WeaponBase *Weapon::TankCannon::fn_80068F10(const boost::weak_ptr<CharInfo> &owner) {
    return new TankCannon(owner);
}

Weapon::Item *Weapon::TankCannon::fn_80068ED0() {
    return new Item(&lbl_804AE7EC);
}

UnkWeaponTaskInfo lbl_8051F8C8 = {
    s_taskName, fn_80068FA4, fn_80068F6C, 0, 0, 0x80, 0x00DE0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F8EC = {
    s_taskName, Weapon::TankCannon::fn_80068F10, Weapon::TankCannon::fn_80068ED0, 0, Span(1.0f), Span(5.0f),
    4, 1, 0x2002, 0.0f, 1.0f, 0x3F800000,
};
