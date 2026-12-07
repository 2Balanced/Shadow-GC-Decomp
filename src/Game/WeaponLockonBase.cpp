/* WeaponLockonBase (class name from RTTI: Weapon::WeaponLockonBase): a weapon that locks on to
 * targets before it fires. Its search (class name unknown) runs a cone search of the target
 * manager's targets from the muzzle each frame, holds the targets found as LockonTargets (class name
 * from RTTI) with a mark each (Weapon::LockonMark, Game/WeaponLockonMark.cpp), and fires at them one
 * by one through the weapon's slot 0x34. Other units call the functions without class names by
 * their addresses. File name from the class name; the other names are inferred.
 *
 * The function order is retail's (wave 42): definitions in reverse address order; the destructors
 * of the search and of its targets, the targets' Count, Clear, At and constructor, and
 * LockonTarget's destructor, SetTarget, ResetTarget and ReleaseMark are out of line where retail
 * emits them, with checked_delete kept out of line by the EnergyCore specialization; destroy_all
 * is emitted with the vector's late members (MSL_VECTOR_DESTROY_ALL_LATE/_FIRST/_OUTLINE). Three
 * functions nobody calls (the linker drops them) stand where retail's unit had a function that
 * used the vector's begin and end, the search function's destructor, and the control blocks'
 * destructors first. fn_8006127C is a plain C function defined first, so GC/2.7 generates it
 * last, behind those destructors, which is retail's place for it (it was a class template's
 * member there; other units call it by this name). */
#define WEAPON_LOCKON_TARGET_MEMBERS
#define MSL_VECTOR_MIDDLE
#define MSL_VECTOR_ERASE_ONE
#define MSL_VECTOR_INDEX
#define MSL_VECTOR_DESTROY_ALL_LATE
#define MSL_VECTOR_DESTROY_ALL_FIRST
#define MSL_VECTOR_DESTROY_ALL_OUTLINE
#define MSL_ALGORITHM_COPY
#define BOOST_SP_RESET_POINTER
#include <algorithm>
#include <vector>
#include <boost/function.hpp>

#include "Game/CharCommand.h"
#include "Game/CharInfo.h"
#include "Game/DebugDisp.h"
#include "Game/GadgetUtil.h"
#include "Game/GeometryLine.h"
#include "Game/MathTypes.h"
#include "Game/TargetSearchList.h"
#include "Game/Task.h"
#include "Game/WeaponBase.h"
#include "Game/WeaponLockonBase.h"
#include "boost/scoped_ptr.hpp"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Weapon::LockonTarget;
using Weapon::WeaponLockonBase;

/* Target (class name from RTTI): what the lock-on finds. Only what is used here is declared: the
 * character at 0x28 and the flags at 0x30 (bit 0: it can be targeted; see Game/BAGunShip.cpp). */
class Target {
  public:
    bool IsEnabled() {
        return m_flags & 1;
    }

    /* 0x00 */ u8 field_0x0[0x28];
    /* 0x28 */ boost::weak_ptr<CharInfo> m_chara;
    /* 0x30 */ u32 m_flags;
};

namespace boost {
/* boost/weak_ptr.hpp only declares weak_ptr::reset, which the game has out of line (boost 1.32's
 * definition). */
template <> inline void weak_ptr<Target>::reset() {
    this_type().swap(*this);
}
} // namespace boost

extern "C" {
/* A 32-bit flag word (see Game/BKTankController.h): construct cleared, set bit, test bit. */
void fn_80014E04(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);
/* Whether a target is alive and can be targeted (behaviour inferred). */
bool fn_801E7094(const boost::weak_ptr<Target> *target);
/* Whether task and all its parents are still running (see Game/WeaponDarkHammer.cpp). */
bool fn_8004EAC0(Task *task);
/* The translation of a matrix, a point taken through a matrix, and a normalised vector. */
Vec3f fn_8040FB08(const Mtx34f *matrix);
Vec3f fn_8040B67C(const Mtx34f *matrix, const Vec3f *point);
Vec3f fn_8040CEE8(const Vec3f *vector);
/* Copies a weapon's position and rotation out (Game/WeaponBase.cpp). */
void fn_8005CF90(const Weapon::WeaponBase *weapon, Vec3f *position, Vec3f *rotation);
/* Registers a static object's destructor (Runtime). */
void __register_global_object(void *object, void *destructor, void *link);
}

/* fn_8040CD74 called as returning a - b by value (see Game/ArkCannon.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* The target manager, once built. */
extern UnkTargetManager_80060058 *lbl_805EE200;

/* The target manager (a 0x14-byte object; class name unknown). */
class UnkTargetManager_80060058 {
  public:
    /* 0x801E7C58 and 0x801E7C08. */
    UnkTargetManager_80060058();
    ~UnkTargetManager_80060058();

    /* 0x00 */ u8 field_0x0[0x14];
};

/* The target manager (other units call it by its address; defined before SearchTarget). */
extern "C" inline UnkTargetManager_80060058 *fn_80060058(void);

namespace Weapon {

/* LockonMark (class name from RTTI; Game/WeaponLockonMark.cpp): the mark a LockonTarget shows on
 * its target. It clears the slot it is given when it dies. */
class LockonMark : public Task {
  public:
    LockonMark(LockonMark **slot, LockonTarget *target);

    /* Forgets the slot (0x80061D04), and moves the mark (0x80061D10). */
    void fn_80061D04();
    void fn_80061D10(const Vec3f *position);
    /* Ends the task. */
    void Kill() {
        m_flags |= 1;
    }

    /* 0x28 */ void *m_impl;
    /* 0x2C */ LockonMark **m_slot;
};

inline void LockonTarget::CreateMark() {
    new LockonMark(&m_mark, this);
}

inline void LockonTarget::UpdateMark(const Vec3f &position) {
    if (m_mark != 0) {
        if (!fn_8004EAC0(m_mark)) {
            m_mark = 0;
        } else {
            m_mark->fn_80061D10(&position);
        }
    }
}

} // namespace Weapon

/* A flag word (see Game/BKTankController.h; struct name unknown). */
struct UnkFlags_80014E04 {
    UnkFlags_80014E04() {
        fn_80014E04(&m_bits);
    }
    void Set(int bit) {
        fn_80014E1C(&m_bits, bit);
    }
    void Clear(int bit);
    bool Test(int bit) {
        return fn_80014E34(&m_bits, bit);
    }

    u32 m_bits;
};

/* Clears bit (other units call it by its address; defined below the classes). */
extern "C" void fn_8006127C(u32 *flags, int bit);

inline void UnkFlags_80014E04::Clear(int bit) {
    fn_8006127C(&m_bits, bit);
}

namespace Weapon {

/* What the search hands a weapon's own search function (struct name unknown): the weapon, its
 * targets, the search line and range. */
struct UnkLockonQuery_80060510 {
    UnkLockonQuery_80060510(WeaponLockonBase *weapon, class UnkLockonTargets_80060D3C *targets,
                            Sonicteam::System::Geometry::Line *line, float range)
        : m_weapon(weapon), m_targets(targets), m_line(line), m_range(range) {}

    /* 0x0 */ WeaponLockonBase *m_weapon;
    /* 0x4 */ class UnkLockonTargets_80060D3C *m_targets;
    /* 0x8 */ Sonicteam::System::Geometry::Line *m_line;
    /* 0xC */ float m_range;
};

/* A weapon's own search function (class name unknown): when set, it replaces the cone search. */
class UnkLockonFilter_80060510 {
  public:
    UnkLockonFilter_80060510() {}

    bool fn_80060544() {
        return fn_80060564();
    }
    bool fn_80060564() {
        return !m_function.empty();
    }
    bool fn_80060510(const UnkLockonQuery_80060510 &query) {
        if (m_function.empty()) {
            return false;
        }
        return m_function(query);
    }

    typedef boost::function1<bool, const UnkLockonQuery_80060510 &> SearchFunction;

    /* 0x0 */ SearchFunction m_function;
};

/* The targets held (class name unknown): their LockonTargets, and the weapon told of each new one. */
class UnkLockonTargets_80060D3C {
  public:
    UnkLockonTargets_80060D3C();
    ~UnkLockonTargets_80060D3C();

    int fn_80060818();
    void fn_80060840();
    boost::shared_ptr<LockonTarget> fn_80060C30(int index);

    /* Moves the marks to position, drops the targets that can no longer be targeted, takes the
     * targets held out of list, and holds a new target. */
    void fn_80060788(const Vec3f &position);
    void fn_80060880();
    void fn_80060934(boost::shared_ptr<TargetSearchList> list);
    void fn_8006098C(const boost::weak_ptr<Target> &target);

    /* 0x0 */ std::vector<boost::shared_ptr<LockonTarget> > m_targets;
    /* 0xC */ WeaponLockonBase *m_weapon;
};
SIZE_ASSERT(UnkLockonTargets_80060D3C, 0x10);

/* The search (class name unknown). Flag bit 0: locking on; bit 1: searching this frame; bit 2:
 * firing. */
class UnkLockonSearch_8006065C {
  public:
    UnkLockonSearch_8006065C(int count);
    ~UnkLockonSearch_8006065C();

    void fn_80060124(const UnkColor_8040D2D8 *color);
    void fn_80060148(const Mtx34f *muzzle, float range);
    int fn_800601CC();
    void fn_800601F0();
    void fn_8006022C(float dt);
    void fn_80060578();
    void fn_800605A4(WeaponLockonBase *weapon);
    /* Holds the target nearest the line in the cone. */
    void fn_8005FC64();

    void AddShots(int n) {
        m_shots += n;
        m_fired++;
    }
    int Shots() {
        return m_shots;
    }
    int MaxCount() {
        return m_count;
    }
    void StartLocking() {
        fn_80014E1C(&m_flags.m_bits, 0);
    }
    void StopLocking() {
        fn_8006127C(&m_flags.m_bits, 0);
    }
    void StartFiring() {
        fn_80014E1C(&m_flags.m_bits, 2);
    }

    /* 0x00 */ WeaponLockonBase *m_weapon;
    /* 0x04 */ UnkFlags_80014E04 m_flags;
    /* 0x08 */ Sonicteam::System::Geometry::Line m_line;
    /* 0x20 */ float m_range;
    /* 0x24 */ UnkColor_8040D2D8 m_color;
    /* 0x28 */ UnkLockonTargets_80060D3C m_targets;
    /* 0x38 */ UnkLockonFilter_80060510 m_filter;
    /* 0x44 */ s32 m_count;  /* the most targets held */
    /* 0x48 */ s32 m_shots;  /* the shots fired this frame */
    /* 0x4C */ s32 m_fired;  /* the targets fired at this round */
    /* 0x50 */ float m_reload;
    /* 0x54 */ float m_searchWait;
};
SIZE_ASSERT(UnkLockonSearch_8006065C, 0x58);

/* Delete a search and a lock-on (names inferred; see checked_delete below). */
inline void DeleteLockonSearch(UnkLockonSearch_8006065C *search) {
    delete search;
}

inline void DeleteLockonTarget(LockonTarget *lockon) {
    delete lockon;
}

} // namespace Weapon

/* Retail keeps boost::checked_delete of the search and of a lock-on out of line (0x8005FB60,
 * 0x80060BB8) with the destructors at their own places. GC/2.7 only keeps checked_delete out of
 * line when its body calls an inline function (see docs/research-notes.md, Game/EnergyCore.cpp). */
namespace boost {
template <> inline void checked_delete<Weapon::UnkLockonSearch_8006065C>(Weapon::UnkLockonSearch_8006065C *x) {
    Weapon::DeleteLockonSearch(x);
}
template <> inline void checked_delete<Weapon::LockonTarget>(Weapon::LockonTarget *x) {
    Weapon::DeleteLockonTarget(x);
}
} // namespace boost

/* Clears bit (other units call it by its address). Retail emits it among the template functions
 * at the end of the unit, right after the two control blocks' destructors (see
 * UnkControlBlockDtors below): it was an out-of-line member of a class template there, generated
 * at its first use (the flag word's other members, 0x80014E04..0x80014E4C, sit among the string
 * members of an early unit). Other units call it by this C name, so it is defined first here:
 * GC/2.7 generates it last of the unit's own functions. */
extern "C" void fn_8006127C(u32 *flags, int bit) {
    *flags &= ~(1 << bit);
}

/* Not called anywhere (the linker drops it): it makes GC/2.7 emit the two control blocks'
 * destructors (the first two of the unit's late template functions in retail) ahead of
 * fn_8006127C. */
typedef boost::detail::sp_counted_base_impl<Weapon::LockonTarget *, boost::checked_deleter<Weapon::LockonTarget> >
    UnkLockonTargetCount;
typedef boost::detail::sp_counted_base_impl<TargetSearchList *, boost::checked_deleter<TargetSearchList> >
    UnkTargetSearchListCount;
extern "C" void UnkControlBlockDtors(UnkTargetSearchListCount *a, UnkLockonTargetCount *b) {
    a->UnkTargetSearchListCount::~UnkTargetSearchListCount();
    b->UnkLockonTargetCount::~UnkLockonTargetCount();
}

namespace Weapon {

/* LockonTarget's functions. */

LockonTarget::LockonTarget() {
    m_mark = 0;
}

LockonTarget::~LockonTarget() {
    fn_80060FB4();
    fn_80060F20();
}

} // namespace Weapon

/* Whether the lock-on's target can still be targeted. */
extern "C" bool fn_80061110(LockonTarget *lockon) {
    return fn_801E7094(&lockon->m_target);
}

/* Moves the lock-on's mark to position. */
extern "C" void fn_800610B4(LockonTarget *lockon, const Vec3f *position) {
    lockon->UpdateMark(*position);
}

namespace Weapon {

void LockonTarget::fn_80061054(const boost::weak_ptr<Target> &target) {
    m_target = target;
}

} // namespace Weapon

/* The lock-on's target. */
extern "C" const boost::weak_ptr<Target> *fn_80061050(LockonTarget *lockon) {
    return &lockon->m_target;
}

namespace Weapon {

// fn_80060FB4: reset target
void LockonTarget::fn_80060FB4() {
    m_target.reset();
}

void LockonTarget::fn_80060F70() {
    CreateMark();
}

// fn_80060F20: release mark
void LockonTarget::fn_80060F20() {
    if (m_mark != 0) {
        m_mark->fn_80061D04();
        m_mark->Kill();
        m_mark = 0;
    }
}

} // namespace Weapon

/* Tells the lock-on's target that attacker is attacking it. */
extern "C" void fn_80060E58(LockonTarget *lockon, const boost::weak_ptr<CharInfo> &attacker) {
    if (!lockon->m_target.expired()) {
        boost::shared_ptr<CharInfo> chara = lockon->m_target.lock()->m_chara.lock();
        if (chara.get() != 0) {
            chara->vf_0x10(new AnnounceAttackCommand(attacker, 3, 4));
        }
    }
}

namespace Weapon {

/* The targets' functions. */

UnkLockonTargets_80060D3C::UnkLockonTargets_80060D3C() {
    m_targets.reserve(8);
    m_weapon = 0;
}

UnkLockonTargets_80060D3C::~UnkLockonTargets_80060D3C() {}

boost::shared_ptr<LockonTarget> UnkLockonTargets_80060D3C::fn_80060C30(int index) {
    return m_targets[index];
}

void UnkLockonTargets_80060D3C::fn_8006098C(const boost::weak_ptr<Target> &target) {
    if (m_weapon != 0) {
        m_weapon->vf_0x30();
    }
    boost::shared_ptr<LockonTarget> lockon = boost::shared_ptr<LockonTarget>(new LockonTarget());
    lockon->fn_80061054(target);
    lockon->CreateMark();
    m_targets.push_back(lockon);
}

// fn_80060934: exclude
void UnkLockonTargets_80060D3C::fn_80060934(boost::shared_ptr<TargetSearchList> list) {
    for (std::vector<boost::shared_ptr<LockonTarget> >::iterator it = m_targets.begin(); it != m_targets.end();
         ++it) {
        fn_801E7E48(list.get(), (*it)->m_target);
    }
}

// fn_80060880: drop lost
void UnkLockonTargets_80060D3C::fn_80060880() {
    std::vector<boost::shared_ptr<LockonTarget> >::iterator it = m_targets.begin();
    while (it != m_targets.end()) {
        boost::shared_ptr<Target> target = (*it)->m_target.lock();
        if (target.get() == 0 || !target->IsEnabled()) {
            it = m_targets.erase(it);
        } else {
            ++it;
        }
    }
}

void UnkLockonTargets_80060D3C::fn_80060840() {
    m_targets.clear();
}

int UnkLockonTargets_80060D3C::fn_80060818() {
    return m_targets.size();
}

// fn_80060788: update marks
void UnkLockonTargets_80060D3C::fn_80060788(const Vec3f &position) {
    for (std::vector<boost::shared_ptr<LockonTarget> >::iterator it = m_targets.begin(); it != m_targets.end();
         ++it) {
        (*it)->UpdateMark(position);
    }
}

} // namespace Weapon

/* Not called anywhere (the linker drops it): retail emits the vector's end and begin between the
 * search's constructor and UpdateMarks, so a function defined here used them first. */
extern "C" int UnkLockonTargetsSpan(Weapon::UnkLockonTargets_80060D3C *targets) {
    std::vector<boost::shared_ptr<LockonTarget> >::iterator first = targets->m_targets.begin();
    std::vector<boost::shared_ptr<LockonTarget> >::iterator last = targets->m_targets.end();
    return last - first;
}

namespace Weapon {

/* The search's functions. */

UnkLockonSearch_8006065C::UnkLockonSearch_8006065C(int count) : m_count(count) {
    m_color = UnkColor_8040D2D8(200, 0xFF, 0, 0);
}

UnkLockonSearch_8006065C::~UnkLockonSearch_8006065C() {}

void UnkLockonSearch_8006065C::fn_800605A4(WeaponLockonBase *weapon) {
    m_weapon = weapon;
    m_targets.m_weapon = m_weapon;
}

void UnkLockonSearch_8006065C::fn_80060578() {
    m_shots = 0;
    m_targets.fn_80060880();
}

void UnkLockonSearch_8006065C::fn_8006022C(float dt) {
    if (m_searchWait >= 0.0f) {
        m_searchWait -= dt;
    }
    if (m_flags.Test(0) && !m_flags.Test(2)) {
        m_flags.Set(1);
    } else {
        m_flags.Clear(1);
    }
    if (m_flags.Test(1)) {
        if (m_color.r != 0) {
            fn_802E0B58(&m_line, reinterpret_cast<u32 *>(&m_color));
        }
        if (fn_800601CC() < m_count && m_searchWait <= 0.0f) {
            if (m_filter.fn_80060544()) {
                UnkLockonQuery_80060510 query(m_weapon, &m_targets, &m_line, m_range);
                if (m_filter.fn_80060510(query)) {
                    m_searchWait = 0.1f;
                }
            } else {
                fn_8005FC64();
            }
        }
    }
    if (m_reload > 0.0f) {
        m_reload -= dt;
        if (m_reload < 0.0f) {
            m_reload = 0.0f;
        }
    }
    if (fn_800601CC() <= 0) {
        if (m_flags.Test(2) && m_fired == 0 && m_reload <= 0.0f) {
            m_reload = m_weapon->vf_0x34(boost::shared_ptr<LockonTarget>(), m_fired);
        } else {
            m_flags.Clear(2);
            m_fired = 0;
            m_reload = 0.0f;
            m_searchWait = 0.0f;
        }
    } else if (m_flags.Test(2)) {
        int index;
        while (m_reload <= 0.0f && (index = m_fired) < fn_800601CC()) {
            boost::shared_ptr<LockonTarget> target = m_targets.fn_80060C30(index);
            m_reload = m_weapon->vf_0x34(target, m_fired);
        }
    }
    if (m_fired >= fn_800601CC()) {
        m_flags.Clear(2);
        m_targets.fn_80060840();
    }
    Vec3f position;
    fn_8005CF90(m_weapon, &position, 0);
    m_targets.fn_80060788(position);
}

void UnkLockonSearch_8006065C::fn_800601F0() {
    m_flags.Clear(0);
    m_targets.fn_80060840();
}

int UnkLockonSearch_8006065C::fn_800601CC() {
    return m_targets.fn_80060818();
}

// fn_80060148: set line
void UnkLockonSearch_8006065C::fn_80060148(const Mtx34f *muzzle, float range) {
    fn_800091D0(&m_line.m_start, &(const Vec3f &)fn_8040FB08(muzzle));
    fn_800091D0(&m_line.m_end, &(const Vec3f &)fn_8040B67C(muzzle, &(const Vec3f &)Vec3f(0.0f, 0.0f, range)));
    m_range = range;
}

void UnkLockonSearch_8006065C::fn_80060124(const UnkColor_8040D2D8 *color) {
    m_color = *color;
}

} // namespace Weapon

/* The target manager object: a function-local static, built on first use. Defined here, between
 * Hold and SearchTarget: retail's .sbss has the static's guard between the two checked_deleter
 * temporaries those functions create (numbered in source order). */
inline UnkTargetManager_80060058 &TargetManagerObject() {
    static UnkTargetManager_80060058 s_manager;
    return s_manager;
}

/* The target manager (other units call it by its address). It calls TargetManagerObject, so it
 * stays out of line. */
extern "C" inline UnkTargetManager_80060058 *fn_80060058(void) {
    if (lbl_805EE200 == 0) {
        lbl_805EE200 = &TargetManagerObject();
    }
    return lbl_805EE200;
}

namespace Weapon {

// fn_8005FC64: search target
void UnkLockonSearch_8006065C::fn_8005FC64() {
    boost::shared_ptr<TargetSearchList> list;
    list.reset(fn_801E7930(fn_80060058()));
    Vec3f direction;
    fn_800091EC(&direction, &(const Vec3f &)fn_8040CEE8(
                                &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&m_line.m_end, &m_line.m_start)));
    fn_801E80C0(list.get(), 0x1800);
    fn_801E7FB4(list.get(), &m_line.m_start, 0.93969f, &direction);
    fn_801E8218(list.get(), &m_line.m_start, m_range);
    m_targets.fn_80060934(list);
    boost::weak_ptr<Target> target = fn_801E848C(list.get(), &m_line.m_start);
    boost::shared_ptr<Target> locked = target.lock();
    if (locked.get() != 0) {
        m_targets.fn_8006098C(target);
        m_searchWait = 0.1f;
    }
}

/* WeaponLockonBase's functions. */

WeaponLockonBase::WeaponLockonBase(const boost::weak_ptr<CharInfo> &owner, int count, int type)
    : WeaponBase(owner, type, 3), m_search(new UnkLockonSearch_8006065C(count)) {
    m_search->fn_800605A4(this);
}

WeaponLockonBase::~WeaponLockonBase() {}

void WeaponLockonBase::fn_8005FAF0() {
    m_search->fn_80060578();
}

void WeaponLockonBase::fn_8005FACC(float dt) {
    m_search->fn_8006022C(dt);
}

} // namespace Weapon

extern "C" {

/* Fires at the targets held: their marks start the round, and the time until the next one. */
float fn_8005FA98(WeaponLockonBase *weapon) {
    weapon->m_search->StartFiring();
    return 0.25f;
}

/* Starts and stops locking on, and cancels it. */
void fn_8005FA68(WeaponLockonBase *weapon) {
    weapon->m_search->StartLocking();
}

void fn_8005FA38(WeaponLockonBase *weapon) {
    weapon->m_search->StopLocking();
}

void fn_8005FA14(WeaponLockonBase *weapon) {
    weapon->m_search->fn_800601F0();
}

} // extern "C"

namespace Weapon {

int WeaponLockonBase::fn_8005F9EC() {
    return m_search->MaxCount();
}

int WeaponLockonBase::fn_8005F9C8() {
    return m_search->fn_800601CC();
}

} // namespace Weapon

extern "C" {

/* The shots fired this frame, and whether the weapon is searching. */
int fn_8005F9A0(WeaponLockonBase *weapon) {
    return weapon->m_search->Shots();
}

/* Not called anywhere (the linker drops it): retail emits the search function's destructor and
 * clear between fn_8005F8C8 and fn_8005F9A0, so a function defined here destroyed one first. */
void UnkLockonSearchFunctionDtor(Weapon::UnkLockonFilter_80060510 *filter) {
    delete &filter->m_function;
}

bool fn_8005F8C8(WeaponLockonBase *weapon) {
    return fn_80014E34(&weapon->m_search->m_flags.m_bits, 1);
}

} // extern "C"

namespace Weapon {

void WeaponLockonBase::fn_8005F878(int n) {
    m_search->AddShots(n);
}

void WeaponLockonBase::fn_8005F854(const Mtx34f *muzzle, float range) {
    m_search->fn_80060148(muzzle, range);
}

} // namespace Weapon

/* Sets the colour of the target marks' line. */
extern "C" void fn_8005F830(WeaponLockonBase *weapon, const UnkColor_8040D2D8 *color) {
    weapon->m_search->fn_80060124(color);
}

#include <vector_impl>
