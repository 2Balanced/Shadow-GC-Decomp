/* WormShooterBase (class name from RTTI: @unnamed@WeaponWormShooter_cpp@::WormShooterBase): a lock-on
 * gun that fires one homing shot per locked target, shown by a small model per target. The unit
 * registers three weapons with it, WormShooter (type 0x15), WideWormShooter (0x16) and
 * BigWormShooter (0x17), which differ in resources, effects and the most targets. File name from
 * the RTTI name. Method names marked "(name inferred)" are not original. Definitions are in reverse
 * address order (deferred inlining emits functions last-defined first). The unit's code reaches its
 * .data through a pooled base address, so the linker keeps that section whole: Game/TNumEdit.h
 * supplies the RTTI base lists it starts with. */
/* boost::scoped_array needs it (see boost/checked_delete.hpp). */
#define BOOST_CHECKED_ARRAY_DELETE

#include "Game/TNumEdit.h"
#include "Game/CharInfo.h"
#include "Game/GadgetUtil.h"
#include "Game/WeaponBase.h"
#include "Game/WeaponBullet.h"
#include "Game/WeaponItem.h"
#include "Game/WeaponLockonBase.h"
#include "boost/scoped_array.hpp"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Weapon::LockonTarget;
using Weapon::UnkShotInfo_80051D10;
using Weapon::UnkWeaponEffect_80063428;
using Weapon::UnkWeaponEffectSet_80063428;
using Weapon::UnkWeaponModel_80063428;

extern "C" {
/* Debug output (behaviour inferred). */
void fn_803A953C(const char *format, ...);
/* Loads and releases resource id (behaviour inferred). */
void fn_8006B50C(int id, int arg1);
/* The bullet types' records (behaviour inferred; see WeaponLaserRifle.cpp): fires bullet type type
 * with info, and runs its set-up and clean-up. */
void fn_80051C34(int type, const UnkShotInfo_80051D10 &info);
void fn_80051C80(int type);
void fn_80051CC8(int type);
/* The range of weapon type type (behaviour inferred from its use as the lock-on range). */
float fn_80051AC8(int type);
/* Sets up the pick-up item of weapon type type (behaviour inferred). */
void fn_8005B760(int type);
/* The translation of a matrix. */
Vec3f fn_8040FB08(const Mtx34f *matrix);
/* Plays sound id at position (behaviour inferred). */
void fn_801D54F4(void *sound, int id, const Vec3f *position, int arg3, int arg4);
/* Plays sound id (see GunBattery.cpp). */
void fn_801D560C(void *sound, int id, int arg2, int arg3);
/* The owner of a weapon (behaviour inferred). */
boost::weak_ptr<CharInfo> fn_80065034(const Weapon::WeaponBase *weapon);
/* Builds the shot of a weapon from a muzzle matrix toward a locked target (behaviour inferred). */
UnkShotInfo_80051D10 fn_800690E4(Weapon::WeaponBase *weapon, const Mtx34f *muzzle,
                     const boost::shared_ptr<LockonTarget> &target);
}

/* An empty character (used as "no owner"; see GunBattery.cpp). */
extern boost::shared_ptr<CharInfo> lbl_805EF980;

namespace {

class WormShooterBase : public Weapon::WeaponLockonBase {
  public:
    WormShooterBase(const boost::weak_ptr<CharInfo> &owner, int type, int count,
                    const UnkWeaponEffectSet_80063428 *effects,
                    const UnkWeaponEffectSet_80063428 *markEffects);
    virtual ~WormShooterBase();
    virtual void vf_0x0C(const Vec3f *position, const Vec3f *rotation);
    virtual void vf_0x10(float dt);
    virtual bool vf_0x2C() {
        return 1;
    }
    virtual void vf_0x30();
    virtual float vf_0x34(const boost::shared_ptr<LockonTarget> &target, int index);

    /* 0x3C */ boost::scoped_array<UnkWeaponModel_80063428 *> m_marks; /* one per target */
    /* 0x40 */ s32 m_fired; /* the marks of the targets already fired at (name inferred) */
};
SIZE_ASSERT(WormShooterBase, 0x44);

} // namespace

/* WormShooter. The names and the most targets are read by the static initializer. */
// lbl_805EAA38: worm name
static const char *lbl_805EAA38 = "WormShooter";
// lbl_805EAA3C: worm ammo
static s32 lbl_805EAA3C = 6;

/* The effects of the target marks, of the weapon model and of the item's model (meanings
 * inferred). */
// lbl_804F6E08: worm mark effects
static const UnkWeaponEffect_80063428 lbl_804F6E08[] = {
    {-1, -1, 0x2D, -1, 0, 0},
};

// lbl_804F6E20: worm mark effect set
static const UnkWeaponEffectSet_80063428 lbl_804F6E20 = {lbl_804F6E08, 1, 0, 0};

// lbl_804F6E30: worm effects
static const UnkWeaponEffect_80063428 lbl_804F6E30[] = {
    {-1, 0x2328, 0x29, -1, 0, 0},
    {0x238C, -1, 0x23, -1, 0, 0},
    {0x238C, -1, 0x24, -1, 0, 0},
};

// lbl_804F6E78: worm sounds
static const u32 lbl_804F6E78[] = {0x2329, 0x2329, 0x232A};

// lbl_804F6E84: worm effect set
static const UnkWeaponEffectSet_80063428 lbl_804F6E84 = {lbl_804F6E30, 3, lbl_804F6E78, 3};

// lbl_804F6E94: worm item effects
static const UnkWeaponEffect_80063428 lbl_804F6E94[] = {
    {-1, 0x801, 0x29, -1, 0, 0},
    {0x238C, -1, 0x23, -1, 0, 0},
    {0x238C, -1, 0x24, -1, 0, 0},
};

// lbl_805F7F20: worm item sounds
static const u32 lbl_805F7F20[] = {0x2328, 0x801};

// lbl_804F6EDC: worm item effect set
static const UnkWeaponEffectSet_80063428 lbl_804F6EDC = {lbl_804F6E94, 3,
                                                                lbl_805F7F20, 2};

/* WideWormShooter. */
// lbl_805EAA40: wide name
static const char *lbl_805EAA40 = "WideWormShooter";
// lbl_805EAA44: wide ammo
static s32 lbl_805EAA44 = 0x12;

// lbl_804F6EFC: wide mark effects
static const UnkWeaponEffect_80063428 lbl_804F6EFC[] = {
    {-1, -1, 0x2D, -1, 0, 0},
};

// lbl_804F6F14: wide mark effect set
static const UnkWeaponEffectSet_80063428 lbl_804F6F14 = {lbl_804F6EFC, 1, 0, 0};

// lbl_804F6F24: wide effects
static const UnkWeaponEffect_80063428 lbl_804F6F24[] = {
    {-1, 0x2328, 0x2A, -1, 0, 0},
    {0x238C, -1, 0x25, -1, 0, 0},
    {0x238C, -1, 0x26, -1, 0, 0},
};

// lbl_804F6F6C: wide sounds
static const u32 lbl_804F6F6C[] = {0x2329, 0x2329, 0x232A, 0x232B, 0x232C, 0x232D, 0x232E};

// lbl_804F6F88: wide effect set
static const UnkWeaponEffectSet_80063428 lbl_804F6F88 = {lbl_804F6F24, 3, lbl_804F6F6C, 7};

// lbl_804F6F98: wide item effects
static const UnkWeaponEffect_80063428 lbl_804F6F98[] = {
    {-1, 0x801, 0x2A, -1, 0, 0},
    {0x238C, -1, 0x25, -1, 0, 0},
    {0x238C, -1, 0x26, -1, 0, 0},
};

// lbl_805F7F28: wide item sounds
static const u32 lbl_805F7F28[] = {0x2328, 0x801};

// lbl_804F6FE0: wide item effect set
static const UnkWeaponEffectSet_80063428 lbl_804F6FE0 = {lbl_804F6F98, 3,
                                                                lbl_805F7F28, 2};

/* BigWormShooter. */
// lbl_805EAA48: big name
static const char *lbl_805EAA48 = "BigWormShooter";
// lbl_805EAA4C: big ammo
static s32 lbl_805EAA4C = 8;

// lbl_804F7000: big mark effects
static const UnkWeaponEffect_80063428 lbl_804F7000[] = {
    {-1, -1, 0x2C, -1, 0, 0},
};

// lbl_804F7018: big mark effect set
static const UnkWeaponEffectSet_80063428 lbl_804F7018 = {lbl_804F7000, 1, 0, 0};

// lbl_804F7028: big effects
static const UnkWeaponEffect_80063428 lbl_804F7028[] = {
    {-1, 0x2328, 0x2B, -1, 0, 0},
    {0x238C, -1, 0x27, -1, 0, 0},
    {0x238C, -1, 0x28, -1, 0, 0},
};

// lbl_804F7070: big sounds
static const u32 lbl_804F7070[] = {0x2329, 0x2329, 0x232A};

// lbl_804F707C: big effect set
static const UnkWeaponEffectSet_80063428 lbl_804F707C = {lbl_804F7028, 3, lbl_804F7070, 3};

// lbl_804F708C: big item effects
static const UnkWeaponEffect_80063428 lbl_804F708C[] = {
    {-1, 0x801, 0x2B, -1, 0, 0},
    {0x238C, -1, 0x27, -1, 0, 0},
    {0x238C, -1, 0x28, -1, 0, 0},
};

// lbl_805F7F30: big item sounds
static const u32 lbl_805F7F30[] = {0x2328, 0x801};

// lbl_804F70D4: big item effect set
static const UnkWeaponEffectSet_80063428 lbl_804F70D4 = {lbl_804F708C, 3,
                                                               lbl_805F7F30, 2};

/* A distance (name inferred). As a call it is not a constant expression, so the records' values are
 * stored by the static initializer, as in retail. */
inline float Span(float length) {
    return length;
}

WormShooterBase::WormShooterBase(const boost::weak_ptr<CharInfo> &owner, int type, int count,
                                 const UnkWeaponEffectSet_80063428 *effects,
                                 const UnkWeaponEffectSet_80063428 *markEffects)
    : Weapon::WeaponLockonBase(owner, count, type) {
    m_model = new UnkWeaponModel_80063428(owner, effects);
    m_marks.reset(new UnkWeaponModel_80063428 *[count]);
    for (int i = 0; i < count; i++) {
        UnkWeaponModel_80063428 *mark = new UnkWeaponModel_80063428(owner, markEffects);
        mark->fn_80063154();
        m_marks[i] = mark;
    }
    m_fired = 0;
}

WormShooterBase::~WormShooterBase() {
    delete m_model;
    int count = fn_8005F9EC();
    for (int i = 0; i < count; i++) {
        delete m_marks[i];
        m_marks[i] = 0;
    }
}

void WormShooterBase::vf_0x0C(const Vec3f *position, const Vec3f *rotation) {
    Weapon::WeaponBase::vf_0x0C(position, rotation);
    m_model->fn_800632E8(position, rotation);
}

void WormShooterBase::vf_0x10(float dt) {
    fn_8005FAF0();
    m_model->fn_800632A0(dt);
    float range = fn_80051AC8(m_type);
    fn_8005F854(m_model->fn_80063234(0), range);
    fn_8005FACC(dt);
    int locked = fn_8005F9C8();
    if (locked == 0) {
        m_fired = 0;
    }
    int i;
    for (i = 0; i < m_fired; i++) {
        m_marks[i]->fn_80063154();
    }
    for (; i < locked; i++) {
        const Mtx34f *place = m_model->fn_80063234(i + 1);
        m_marks[i]->fn_800632C4(place);
        m_marks[i]->fn_80063130();
    }
    int count = fn_8005F9EC();
    for (; i < count; i++) {
        m_marks[i]->fn_80063154();
    }
}

/* Plays the firing sound at the muzzle (name inferred; the type and owner are unused). */
static void fn_8027530C(int type, const Mtx34f *muzzle, const boost::weak_ptr<CharInfo> &owner);

float WormShooterBase::vf_0x34(const boost::shared_ptr<LockonTarget> &target, int index) {
    const Mtx34f *muzzle = m_model->fn_80063234(index + 1);
    m_fired = index + 1;
    fn_80051C34(m_type, fn_800690E4(this, muzzle, target));
    fn_8027530C(m_type, muzzle, fn_80065034(this));
    fn_8005F878(1);
    return 0.25f;
}

void WormShooterBase::vf_0x30() {
    fn_801D560C(fn_80053164(), 0x2020, 0, 0);
}

static void fn_8027530C(int type, const Mtx34f *muzzle, const boost::weak_ptr<CharInfo> &owner) {
    Vec3f position;

    fn_800091EC(&position, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_801D54F4(fn_80053164(), 0x2021, &position, 0, 1);
}

/* WormShooter's callbacks (names inferred). */
// fn_8027529C: worm initialize
static void fn_8027529C() {
    fn_803A953C("%s::Initialize\n", lbl_805EAA38);
    fn_8006B50C(0x23, 0);
    fn_8006B50C(0x24, 0);
    fn_8006B50C(0x29, 0);
    fn_8006B50C(0x2D, 0);
    fn_80051CC8(0x15);
    fn_8005B760(0x15);
}

// fn_80275264: worm finalize
static void fn_80275264() {
    fn_803A953C("%s::Finalize\n", lbl_805EAA38);
    fn_80051C80(0x15);
}

// fn_80275204: worm instantiate
static Weapon::WeaponBase *fn_80275204(const boost::weak_ptr<CharInfo> &owner) {
    return new WormShooterBase(owner, 0x15, 2, &lbl_804F6E84, &lbl_804F6E20);
}

// fn_802751C4: worm create item
static Weapon::Item *fn_802751C4() {
    return new Weapon::Item(&lbl_804F6EDC);
}

// fn_80275174: worm fire effect
static void fn_80275174(const Mtx34f *muzzle) {
    fn_8027530C(0x15, muzzle, lbl_805EF980);
}

/* WideWormShooter's callbacks (names inferred). */
// fn_80275104: wide initialize
static void fn_80275104() {
    fn_803A953C("%s::Initialize\n", lbl_805EAA40);
    fn_8006B50C(0x25, 0);
    fn_8006B50C(0x26, 0);
    fn_8006B50C(0x2A, 0);
    fn_8006B50C(0x2D, 0);
    fn_80051CC8(0x16);
    fn_8005B760(0x16);
}

// fn_802750CC: wide finalize
static void fn_802750CC() {
    fn_803A953C("%s::Finalize\n", lbl_805EAA40);
    fn_80051C80(0x16);
}

// fn_8027506C: wide instantiate
static Weapon::WeaponBase *fn_8027506C(const boost::weak_ptr<CharInfo> &owner) {
    return new WormShooterBase(owner, 0x16, 6, &lbl_804F6F88, &lbl_804F6F14);
}

// fn_8027502C: wide create item
static Weapon::Item *fn_8027502C() {
    return new Weapon::Item(&lbl_804F6FE0);
}

// fn_80274FDC: wide fire effect
static void fn_80274FDC(const Mtx34f *muzzle) {
    fn_8027530C(0x16, muzzle, lbl_805EF980);
}

/* BigWormShooter's callbacks (names inferred). */
// fn_80274F6C: big initialize
static void fn_80274F6C() {
    fn_803A953C("%s::Initialize\n", lbl_805EAA48);
    fn_8006B50C(0x27, 0);
    fn_8006B50C(0x28, 0);
    fn_8006B50C(0x2B, 0);
    fn_8006B50C(0x2C, 0);
    fn_80051CC8(0x17);
    fn_8005B760(0x17);
}

// fn_80274F34: big finalize
static void fn_80274F34() {
    fn_803A953C("%s::Finalize\n", lbl_805EAA48);
    fn_80051C80(0x17);
}

// fn_80274ED4: big instantiate
static Weapon::WeaponBase *fn_80274ED4(const boost::weak_ptr<CharInfo> &owner) {
    return new WormShooterBase(owner, 0x17, 2, &lbl_804F707C, &lbl_804F7018);
}

// fn_80274E94: big create item
static Weapon::Item *fn_80274E94() {
    return new Weapon::Item(&lbl_804F70D4);
}

// fn_80274E04: big fire effect
static void fn_80274E04(const Mtx34f *muzzle) {
    fn_8027530C(0x17, muzzle, lbl_805EF980);
}

UnkWeaponTaskInfo lbl_8054D094 = {
    lbl_805EAA38, fn_8027529C, fn_80275264, 0, 0, 0x80, 0x00E90400, 0, 0,
};

UnkWeaponTypeInfo lbl_8054D0B8 = {
    lbl_805EAA38, fn_80275204, fn_802751C4, fn_80275174, Span(1.0f), Span(5.0f),
    lbl_805EAA3C, 1, 0x2003, 1.0f, 1.0f, 0x3ECCCCCD,
};

UnkWeaponTaskInfo lbl_8054D0E8 = {
    lbl_805EAA40, fn_80275104, fn_802750CC, 0, 0, 0x80, 0x00EA0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8054D10C = {
    lbl_805EAA40, fn_8027506C, fn_8027502C, fn_80274FDC, Span(1.0f), Span(5.0f),
    lbl_805EAA44, 1, 0x2003, 1.0f, 1.0f, 0x3ECCCCCD,
};

UnkWeaponTaskInfo lbl_8054D13C = {
    lbl_805EAA48, fn_80274F6C, fn_80274F34, 0, 0, 0x80, 0x00EB0400, 0, 0,
};

UnkWeaponTypeInfo lbl_8054D160 = {
    lbl_805EAA48, fn_80274ED4, fn_80274E94, fn_80274E04, Span(1.0f), Span(5.0f),
    lbl_805EAA4C, 1, 0x2003, 1.0f, 1.0f, 0x3ECCCCCD,
};
