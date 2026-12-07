/* ShadowRifle (class name from RTTI: @unnamed@WeaponSpecialShadowRifle_cpp@::ShadowRifle): a gun
 * (Weapon::WeaponGunBase) that fires its own bullet type with a sound and a muzzle flash, weapon
 * type 0x43. File name from the RTTI name. Method names marked "(name inferred)" are not original.
 * Definitions are in reverse address order (deferred inlining emits functions last-defined
 * first). */
#include "Effect/System/EffectElement.h"
#include "Game/CharInfo.h"
#include "Game/GadgetUtil.h"
#include "Game/WeaponBase.h"
#include "Game/WeaponBullet.h"
#include "Game/WeaponItem.h"
#include "Game/WeaponSpecial.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Weapon::UnkShotInfo_80051D10;
using Weapon::UnkWeaponEffect_80063428;
using Weapon::UnkWeaponEffectSet_80063428;
using Weapon::UnkWeaponEffectSub_80063428;
using Weapon::UnkWeaponModel_80063428;

extern "C" {
/* Loads resource id (behaviour inferred). */
void fn_8006B50C(int id, int arg1);
/* The bullet types' records (behaviour inferred; see WeaponLaserRifle.cpp): fires bullet type type
 * with info, and runs its set-up and clean-up. */
void fn_80051C34(int type, const UnkShotInfo_80051D10 &info);
void fn_80051C80(int type);
void fn_80051CC8(int type);
/* Sets up the pick-up item of weapon type type (behaviour inferred). */
void fn_8005B760(int type);
/* The translation of a matrix. */
Vec3f fn_8040FB08(const Mtx34f *matrix);
/* A sound played at a position (see Fan.cpp). */
void fn_801D53C4(void *sound, int id, const Vec3f *position, void *source, int arg4, int arg5,
                 int arg6);
/* Starts effect id at a matrix for owner (see GunBattery.cpp). */
boost::weak_ptr<Effect::System::EffectElement> fn_8005E418(const Mtx34f *matrix, int id,
                                                           const boost::weak_ptr<CharInfo> &owner);
}

namespace {

class ShadowRifle : public Weapon::WeaponGunBase {
  public:
    ShadowRifle(const boost::weak_ptr<CharInfo> &owner, const UnkWeaponEffectSet_80063428 *effects)
        : Weapon::WeaponGunBase(owner, 0x43) {
        m_model = new UnkWeaponModel_80063428(owner, effects);
    }
    virtual ~ShadowRifle();
    virtual void vf_0x0C(const Vec3f *position, const Vec3f *rotation);
    virtual void vf_0x10(float dt);
    virtual float vf_0x30(const Vec3f *aim);
    virtual float vf_0x34(const Vec3f *aim, const Vec3f *target);

    /* Plays the firing sound and muzzle flash (name inferred). */
    void fn_80276F54();
};
SIZE_ASSERT(ShadowRifle, 0x3C);

} // namespace

/* The name is read by the static initializer. */
static const char *lbl_805EAAF8 = "ShadowRifle";

/* The extra resource of the last effect (meaning inferred). */
// lbl_804F758C: effect subs
static const UnkWeaponEffectSub_80063428 lbl_804F758C[] = {
    {0x76, 0, 0},
};

/* The effects of the weapon model and of the item's model (meanings inferred). */
static const UnkWeaponEffect_80063428 lbl_804F7598[] = {
    {-1, 0x2328, 0x50, -1, 0, 0},
    {0x3E8, -1, 0x52, -1, 0, 0},
    {0x3E8, -1, 0x53, -1, 0, 0},
    {0x3E9, -1, 0x51, 0x65, lbl_804F758C, 1},
};

// lbl_805F7FB8: sounds
static const u32 lbl_805F7FB8[] = {0x2329};

// lbl_804F75F8: effect set
static const UnkWeaponEffectSet_80063428 lbl_804F75F8 = {lbl_804F7598, 4, lbl_805F7FB8, 1};

// lbl_804F7608: item effects
static const UnkWeaponEffect_80063428 lbl_804F7608[] = {
    {-1, 0x801, 0x50, -1, 0, 0},
    {0x3E8, -1, 0x52, -1, 0, 0},
    {0x3E8, -1, 0x53, -1, 0, 0},
    {0x3E9, -1, 0x51, 0x65, lbl_804F758C, 1},
};

// lbl_805F7FBC: item sounds
static const u32 lbl_805F7FBC[] = {0x2328, 0x801};

// lbl_804F7668: item effect set
static const UnkWeaponEffectSet_80063428 lbl_804F7668 = {lbl_804F7608, 4, lbl_805F7FBC, 2};

/* A distance (name inferred). As a call it is not a constant expression, so the record's values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

ShadowRifle::~ShadowRifle() {
    delete m_model;
}

void ShadowRifle::vf_0x0C(const Vec3f *position, const Vec3f *rotation) {
    Weapon::WeaponBase::vf_0x0C(position, rotation);
    m_model->fn_800632E8(position, rotation);
}

void ShadowRifle::vf_0x10(float dt) {
    Weapon::WeaponGunBase::vf_0x10(dt);
    m_model->fn_800632A0(dt);
}

float ShadowRifle::vf_0x30(const Vec3f *aim) {
    fn_80051C34(m_type, fn_80069424(this, m_model->fn_80063234(0), aim));
    fn_80276F54();
    fn_8005EB94(1);
    return 0.25f;
}

float ShadowRifle::vf_0x34(const Vec3f *aim, const Vec3f *target) {
    fn_80051C34(m_type, fn_80069298(this, m_model->fn_80063234(0), aim, target));
    fn_80276F54();
    fn_8005EB94(1);
    return 0.25f;
}

void ShadowRifle::fn_80276F54() {
    const Mtx34f *muzzle = m_model->fn_80063234(0);
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_801D53C4(fn_80053164(), 0xE030, &position, 0, 1, 0, 0);
    fn_8005E418(m_model->fn_80063234(0), 0x27D, m_owner);
}

void UnkWeaponSpecialShadowRifle_80276EBC::Initialize() {
    fn_8006B50C(0x50, 0);
    fn_8006B50C(0x52, 0);
    fn_8006B50C(0x53, 0);
    fn_8006B50C(0x51, 0);
    fn_8006B50C(0x65, 0);
    fn_8006B50C(0x76, 0);
    fn_80051CC8(0x43);
    fn_8005B760(0x43);
}

void UnkWeaponSpecialShadowRifle_80276EBC::Finalize() {
    fn_80051C80(0x43);
}

/* The record's callbacks (names inferred). */
static Weapon::WeaponBase *fn_80276E38(const boost::weak_ptr<CharInfo> &owner) {
    return new ShadowRifle(owner, &lbl_804F75F8);
}

static Weapon::Item *fn_80276DF8() {
    return new Weapon::Item(&lbl_804F7668);
}

UnkWeaponTypeInfo lbl_8054D518 = {
    lbl_805EAAF8, fn_80276E38, fn_80276DF8, 0, Span(1.0f), Span(5.0f), 0x14, 3, 0x2002, 0.0f, 0.0f, 0,
};
