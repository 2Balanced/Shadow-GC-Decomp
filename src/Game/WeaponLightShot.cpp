/* LightShot (class name from RTTI: Weapon::LightShot): a gun, weapon type 8, that fires bullet type
 * 8 with a sound and a muzzle flash. The code is Game/WeaponFlashShot.cpp's for another weapon type,
 * resources, sound and effect. File name inferred from the class name. Method names are inferred.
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

static const char *s_taskName = "LightShot";

/* The effects of the weapon model and of the item's model (meanings inferred). */
// lbl_804AD4BC: effect subs
static const UnkWeaponEffectSub_80063428 lbl_804AD4BC[] = {
    {0x68, 0, 0},
};

static const UnkWeaponEffect_80063428 lbl_804AD4C8[] = {
    {-1, 0x2328, 0xB, -1, 0, 0},
    {0x251C, -1, 0xC, 0x59, lbl_804AD4BC, 1},
};

// lbl_805F1FE0: sounds
static const u32 lbl_805F1FE0[] = {0x2329};

// lbl_804AD4F8: effect set
static const UnkWeaponEffectSet_80063428 lbl_804AD4F8 = {lbl_804AD4C8, 2, lbl_805F1FE0, 1};

// lbl_804AD508: item effects
static const UnkWeaponEffect_80063428 lbl_804AD508[] = {
    {-1, 0x801, 0xB, -1, 0, 0},
    {0x251C, -1, 0xC, 0x59, lbl_804AD4BC, 1},
};

// lbl_805F1FE4: item sounds
static const u32 lbl_805F1FE4[] = {0x2328, 0x801};

// lbl_804AD538: item effect set
static const UnkWeaponEffectSet_80063428 lbl_804AD538 = {lbl_804AD508, 2, lbl_805F1FE4, 2};

namespace Weapon {

class LightShot : public WeaponGunBase {
  public:
    LightShot(const boost::weak_ptr<CharInfo> &owner) : WeaponGunBase(owner, 8) {
        m_model = new UnkWeaponModel_80063428(owner, &lbl_804AD4F8);
    }
    virtual ~LightShot();
    virtual void vf_0x0C(const Vec3f *position, const Vec3f *rotation);
    virtual void vf_0x10(float dt);
    virtual float vf_0x30(const Vec3f *aim);
    virtual float vf_0x34(const Vec3f *aim, const Vec3f *target);

    /* Plays the firing sound and effects. */
    void fn_8005F57C();

    static WeaponBase *fn_8005F450(const boost::weak_ptr<CharInfo> &owner);
    static Item *fn_8005F410();
};
SIZE_ASSERT(LightShot, 0x3C);

} // namespace Weapon

/* A distance (name inferred). As a call it is not a constant expression, so the records' values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

namespace Weapon {

LightShot::~LightShot() {
    delete m_model;
}

void LightShot::vf_0x0C(const Vec3f *position, const Vec3f *rotation) {
    WeaponBase::vf_0x0C(position, rotation);
    m_model->fn_800632E8(position, rotation);
}

void LightShot::vf_0x10(float dt) {
    WeaponGunBase::vf_0x10(dt);
    m_model->fn_800632A0(dt);
}

float LightShot::vf_0x30(const Vec3f *aim) {
    fn_80051C34(8, fn_80069424(this, m_model->fn_80063234(0), aim));
    fn_8005F57C();
    fn_8005EB94(1);
    return 0.5f;
}

float LightShot::vf_0x34(const Vec3f *aim, const Vec3f *target) {
    fn_80051C34(8, fn_80069298(this, m_model->fn_80063234(0), aim, target));
    fn_8005F57C();
    fn_8005EB94(1);
    return 0.5f;
}

void LightShot::fn_8005F57C() {
    const Mtx34f *muzzle = m_model->fn_80063234(0);
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_801D53C4(fn_80053164(), 0x200F, &position, 0, 1, 0, 0);
    fn_8005E418(m_model->fn_80063234(0), 0x15E, m_owner);
}

} // namespace Weapon

/* The type's load and release hooks (names inferred). */
static void fn_8005F50C() {
    fn_803A953C("%s::Initialize\n", s_taskName);
    fn_8006B50C(0xB, 0);
    fn_8006B50C(0xC, 0);
    fn_8006B50C(0x59, 0);
    fn_8006B50C(0x68, 0);
    fn_80051CC8(8);
    fn_8005B760(8);
}

static void fn_8005F4D4() {
    fn_803A953C("%s::Finalize\n", s_taskName);
    fn_80051C80(8);
}

Weapon::WeaponBase *Weapon::LightShot::fn_8005F450(const boost::weak_ptr<CharInfo> &owner) {
    return new LightShot(owner);
}

Weapon::Item *Weapon::LightShot::fn_8005F410() {
    return new Item(&lbl_804AD538);
}

UnkWeaponTaskInfo lbl_8051EC38 = {
    s_taskName, fn_8005F50C, fn_8005F4D4, 0, 0, 0x80, 0x00CF0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8051EC5C = {
    s_taskName, Weapon::LightShot::fn_8005F450, Weapon::LightShot::fn_8005F410, 0, Span(1.0f), Span(5.0f),
    0x14, 3, 0x2003, 0.0f, 0.2f, 0,
};
