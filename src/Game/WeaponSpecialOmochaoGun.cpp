/* OmochaoGun (class name from RTTI: @unnamed@WeaponSpecialOmochaoGun_cpp@::OmochaoGun): a laser gun
 * (Weapon::WeaponLaserBase) that fires its own bullet type with a sound and keeps an effect running
 * at its muzzle, restarted after each shot and hidden with the weapon. Registered as two weapons,
 * OmochaoGun01 (type 0x3F) and OmochaoGun02 (type 0x40). File name from the RTTI name. Method names
 * marked "(name inferred)" are not original. Definitions are in reverse address order (deferred
 * inlining emits functions last-defined first). */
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
using Weapon::UnkWeaponModel_80063428;

extern "C" {
/* Loads resource id (behaviour inferred). */
void fn_8006B50C(int id, int arg1);
/* The bullet types' records (behaviour inferred; see WeaponLaserRifle.cpp): fires bullet type type
 * with info, and runs its set-up. */
void fn_80051C34(int type, const UnkShotInfo_80051D10 &info);
void fn_80051CC8(int type);
/* Sets up the pick-up item of weapon type type (behaviour inferred). */
void fn_8005B760(int type);
/* The translation of a matrix. */
Vec3f fn_8040FB08(const Mtx34f *matrix);
/* Plays sound id at position (behaviour inferred). */
void fn_801D54F4(void *sound, u16 id, const Vec3f *position, int arg3, int arg4);
/* Starts effect id at a matrix for owner, following it (see WeaponVacuumPod.cpp). */
boost::weak_ptr<Effect::System::EffectElement> fn_8005E468(const Mtx34f *matrix, int id,
                                                           const boost::weak_ptr<CharInfo> &owner);
}

namespace {

class OmochaoGun : public Weapon::WeaponLaserBase {
  public:
    OmochaoGun(const boost::weak_ptr<CharInfo> &owner, int type,
               const UnkWeaponEffectSet_80063428 *effects);
    virtual ~OmochaoGun();
    virtual void vf_0x0C(const Vec3f *position, const Vec3f *rotation);
    virtual void vf_0x10(float dt);
    virtual void vf_0x14();
    virtual void vf_0x18();
    virtual float vf_0x30(const Vec3f *aim);
    virtual float vf_0x34(const Vec3f *aim, const Vec3f *target);

    /* (Re)starts the muzzle effect (name inferred). */
    void fn_802764A0();
    /* Fires the bullet of info (name inferred). */
    float fn_80276458(UnkShotInfo_80051D10 &info);
    /* Plays the firing sound at the muzzle (name inferred). */
    void fn_802763F8();

    /* 0x48 */ u8 m_hidden;
    /* 0x4C */ boost::weak_ptr<Effect::System::EffectElement> m_effect;
};
SIZE_ASSERT(OmochaoGun, 0x54);

} // namespace

/* The effects of the weapon model and of the item's model (meanings inferred). */
static const UnkWeaponEffect_80063428 lbl_804F7390[] = {
    {-1, 0x2328, 0x4F, -1, 0, 0},
};

// lbl_805F7F88: sounds
static const u32 lbl_805F7F88[] = {0x2329};

// lbl_804F73A8: effect set
static const UnkWeaponEffectSet_80063428 lbl_804F73A8 = {lbl_804F7390, 1, lbl_805F7F88, 1};

// lbl_804F73B8: item effects
static const UnkWeaponEffect_80063428 lbl_804F73B8[] = {
    {-1, 0x801, 0x4F, -1, 0, 0},
};

// lbl_805F7F8C: item sounds
static const u32 lbl_805F7F8C[] = {0x2328, 0x801};

// lbl_804F73D0: item effect set
static const UnkWeaponEffectSet_80063428 lbl_804F73D0 = {lbl_804F73B8, 1, lbl_805F7F8C, 2};

/* The names are read by the static initializer. */
// lbl_805EAAA8: name 01
static const char *lbl_805EAAA8 = "OmochaoGun01";
// lbl_805EAAAC: name 02
static const char *lbl_805EAAAC = "OmochaoGun02";

/* A distance (name inferred). As a call it is not a constant expression, so the records' values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

OmochaoGun::OmochaoGun(const boost::weak_ptr<CharInfo> &owner, int type,
                       const UnkWeaponEffectSet_80063428 *effects)
    : Weapon::WeaponLaserBase(owner, type) {
    field_0x18 = 6;
    m_hidden = false;
    m_model = new UnkWeaponModel_80063428(owner, effects);
    fn_802764A0();
}

OmochaoGun::~OmochaoGun() {
    if (!m_effect.expired()) {
        m_effect.lock()->Retire();
    }
    if (m_model) {
        delete m_model;
    }
}

void OmochaoGun::vf_0x0C(const Vec3f *position, const Vec3f *rotation) {
    Weapon::WeaponBase::vf_0x0C(position, rotation);
    if (m_model) {
        m_model->fn_800632E8(position, rotation);
    }
}

void OmochaoGun::vf_0x10(float dt) {
    Weapon::WeaponGunBase::vf_0x10(dt);
    if (m_model) {
        m_model->fn_800632A0(dt);
    }
    if (ShotCount() > 0) {
        fn_802764A0();
    }
    if (!m_effect.expired()) {
        if (m_hidden) {
            m_effect.lock()->Hide();
        } else {
            m_effect.lock()->Show();
        }
    }
}

void OmochaoGun::vf_0x14() {
    if (m_model) {
        m_model->fn_80063130();
    }
    m_hidden = false;
}

void OmochaoGun::vf_0x18() {
    if (m_model) {
        m_model->fn_80063154();
    }
    m_hidden = true;
}

float OmochaoGun::vf_0x30(const Vec3f *aim) {
    UnkShotInfo_80051D10 info = fn_80069424(this, m_model->fn_80063234(0), aim);
    info.m_callback = m_hitCallback;
    return fn_80276458(info);
}

float OmochaoGun::vf_0x34(const Vec3f *aim, const Vec3f *target) {
    UnkShotInfo_80051D10 info = fn_80069298(this, m_model->fn_80063234(0), aim, target);
    info.m_callback = m_hitCallback;
    return fn_80276458(info);
}

void OmochaoGun::fn_802764A0() {
    if (!m_effect.expired()) {
        m_effect.lock()->Retire();
    }
    m_effect = fn_8005E468(m_model->fn_80063234(0), 0x1DF, m_owner);
}

float OmochaoGun::fn_80276458(UnkShotInfo_80051D10 &info) {
    fn_80051C34(m_type, info);
    fn_802763F8();
    fn_8005EB94(1);
    return -1.0f;
}

void OmochaoGun::fn_802763F8() {
    const Mtx34f *muzzle = m_model->fn_80063234(0);
    Vec3f position;
    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_801D54F4(fn_80053164(), 0xE029, &position, 0, 1);
}

void UnkWeaponSpecialOmochaoGun_802763AC::Initialize() {
    fn_8006B50C(0x4F, 0);
    fn_80051CC8(0x3F);
    fn_80051CC8(0x40);
    fn_8005B760(0x3F);
    fn_8005B760(0x40);
}

void UnkWeaponSpecialOmochaoGun_802763AC::Finalize() {}

/* The records' callbacks (names inferred). */
static Weapon::WeaponBase *fn_80276358(const boost::weak_ptr<CharInfo> &owner) {
    return new OmochaoGun(owner, 0x3F, &lbl_804F73A8);
}

static Weapon::Item *fn_80276318() {
    return new Weapon::Item(&lbl_804F73D0);
}

static Weapon::WeaponBase *fn_802762C4(const boost::weak_ptr<CharInfo> &owner) {
    return new OmochaoGun(owner, 0x40, &lbl_804F73A8);
}

static Weapon::Item *fn_80276284() {
    return new Weapon::Item(&lbl_804F73D0);
}

UnkWeaponTypeInfo lbl_8054D380 = {
    lbl_805EAAA8, fn_80276358, fn_80276318, 0, Span(1.0f), Span(5.0f), 0xA, 1, 0x2002, 1.0f, 0.5f, 0,
};

UnkWeaponTypeInfo lbl_8054D3B0 = {
    lbl_805EAAAC, fn_802762C4, fn_80276284, 0, Span(1.0f), Span(5.0f), 0x14, 1, 0x2002, 1.0f, 0.5f, 0,
};
