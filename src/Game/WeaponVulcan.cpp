/* Vulcan (class name from RTTI: Weapon::Vulcan): a gun, weapon type 5, that fires bullet type 5
 * twelve times a second, setting its model's state to 1 and playing a sound, a muzzle flash and a
 * second effect at the model's node 1. Its model's part has two extra resources. The code is
 * Game/WeaponAutoRifle.cpp's for another weapon type, resources, sound and effects, with the bullet
 * type written as a number. File name inferred from the class name. Method names are inferred.
 * Definitions are in reverse address order (deferred inlining emits functions last-defined
 * first). */
#include "Effect/System/EffectElement.h"
#include "Game/CharInfo.h"
#include "Game/GadgetUtil.h"
#include "Game/WeaponBase.h"
#include "Game/WeaponBullet.h"
#include "Game/WeaponItem.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Weapon::UnkShotInfo_80051D10;
using Weapon::UnkWeaponEffect_80063428;
using Weapon::UnkWeaponEffectSet_80063428;
using Weapon::UnkWeaponEffectSub_80063428;
using Weapon::UnkWeaponModel_80063428;

extern "C" {
/* Debug output (behaviour inferred). */
void fn_803A953C(const char *format, ...);
/* Loads resource id (behaviour inferred). */
void fn_8006B50C(int id, int arg1);
/* The bullet types' records (behaviour inferred; see WeaponLaserRifle.cpp): fires bullet type type
 * with info, and runs its set-up and clean-up. */
void fn_80051C34(int type, const UnkShotInfo_80051D10 &info);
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

static const char *s_taskName = "Vulcan";

/* The extra resources of the model's part, and the parts of the weapon model and of the item's
 * model (meanings inferred). */
// lbl_804AE860: subs
static const UnkWeaponEffectSub_80063428 lbl_804AE860[] = {
    {-1, 0, 0},
    {0x75, 0, 0},
};

static const UnkWeaponEffect_80063428 lbl_804AE878[] = {
    {-1, 0x2328, 0x3D, 0x64, lbl_804AE860, 2},
};

// lbl_805F2278: sounds
static const u32 lbl_805F2278[] = {0x2329, 0x2332};

// lbl_804AE890: effect set
static const UnkWeaponEffectSet_80063428 lbl_804AE890 = {lbl_804AE878, 1, lbl_805F2278, 2};

// lbl_804AE8A0: item effects
static const UnkWeaponEffect_80063428 lbl_804AE8A0[] = {
    {-1, 0x801, 0x3D, -1, 0, 0},
};

// lbl_805F2280: item sounds
static const u32 lbl_805F2280[] = {0x2328, 0x801};

// lbl_804AE8B8: item effect set
static const UnkWeaponEffectSet_80063428 lbl_804AE8B8 = {lbl_804AE8A0, 1, lbl_805F2280, 2};

namespace Weapon {

class Vulcan : public WeaponGunBase {
  public:
    Vulcan(const boost::weak_ptr<CharInfo> &owner) : WeaponGunBase(owner, 5) {
        m_model = new UnkWeaponModel_80063428(owner, &lbl_804AE890);
    }
    virtual ~Vulcan();
    virtual void vf_0x0C(const Vec3f *position, const Vec3f *rotation);
    virtual void vf_0x10(float dt);
    virtual float vf_0x30(const Vec3f *aim);
    virtual float vf_0x34(const Vec3f *aim, const Vec3f *target);

    /* Sets the model's state and plays the firing sound and effects. */
    void fn_800697B4();

    static WeaponBase *fn_80069694(const boost::weak_ptr<CharInfo> &owner);
    static Item *fn_80069654();
};
SIZE_ASSERT(Vulcan, 0x3C);

} // namespace Weapon

/* A distance (name inferred). As a call it is not a constant expression, so the records' values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

namespace Weapon {

Vulcan::~Vulcan() {
    delete m_model;
}

void Vulcan::vf_0x0C(const Vec3f *position, const Vec3f *rotation) {
    WeaponBase::vf_0x0C(position, rotation);
    m_model->fn_800632E8(position, rotation);
}

void Vulcan::vf_0x10(float dt) {
    WeaponGunBase::vf_0x10(dt);
    m_model->fn_800632A0(dt);
}

float Vulcan::vf_0x30(const Vec3f *aim) {
    fn_80051C34(5, fn_80069424(this, m_model->fn_80063234(0), aim));
    fn_800697B4();
    fn_8005EB94(1);
    return 1.0f / 12.0f;
}

float Vulcan::vf_0x34(const Vec3f *aim, const Vec3f *target) {
    fn_80051C34(5, fn_80069298(this, m_model->fn_80063234(0), aim, target));
    fn_800697B4();
    fn_8005EB94(1);
    return 1.0f / 12.0f;
}

void Vulcan::fn_800697B4() {
    m_model->fn_80063258(1);
    const Mtx34f *muzzle = m_model->fn_80063234(0);
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_801D53C4(fn_80053164(), 0x200C, &position, 0, 1, 0, 0);
    fn_8005E418(m_model->fn_80063234(0), 0x17E, m_owner);
    fn_8005E418(m_model->fn_80063234(1), 0xDE, m_owner);
}

} // namespace Weapon

/* The type's load and release hooks (names inferred). */
static void fn_80069750() {
    fn_803A953C("%s::Initialize\n", s_taskName);
    fn_8006B50C(0x3D, 0);
    fn_8006B50C(0x64, 0);
    fn_8006B50C(0x75, 0);
    fn_80051CC8(5);
    fn_8005B760(5);
}

static void fn_80069718() {
    fn_803A953C("%s::Finalize\n", s_taskName);
    fn_80051C80(5);
}

Weapon::WeaponBase *Weapon::Vulcan::fn_80069694(const boost::weak_ptr<CharInfo> &owner) {
    return new Vulcan(owner);
}

Weapon::Item *Weapon::Vulcan::fn_80069654() {
    return new Item(&lbl_804AE8B8);
}

UnkWeaponTaskInfo lbl_8051F978 = {
    s_taskName, fn_80069750, fn_80069718, 0, 0, 0x80, 0x00CC0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051F99C = {
    s_taskName, Weapon::Vulcan::fn_80069694, Weapon::Vulcan::fn_80069654, 0, Span(1.0f), Span(5.0f),
    0x28, 3, 0x2002, 0.5f, 0.3f, 0,
};
