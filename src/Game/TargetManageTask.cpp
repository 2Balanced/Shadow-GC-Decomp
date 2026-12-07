/* TargetManageTask, TargetSearchList and TargetList (class names from RTTI): the targets weapons and
 * homing attacks aim at (Game/Target.h) are registered with the target manager behind fn_80060058
 * (class name unknown), which keeps them in a TargetList. A TargetSearchList is a copy of that list
 * that a search narrows down with predicates bound through boost::bind; the targets still selected
 * run from the start of the list to m_end. TargetManageTask draws the targets in the debug view.
 * File name from the task. Names marked "(name inferred)" are not original. Definitions are in
 * reverse address order (deferred inlining emits functions last-defined first).
 *
 * Matching since wave 44. The vectors the searches bind by value are the game's vector class
 * (Game/Vector3.h): its copy constructor is an inline member that is never expanded, so the three
 * binding functions (fn_801E7FB4, fn_801E81B0, fn_801E8218) call it at 0x800091EC and pass its
 * result on, and boost's value<Vector3> gets a copy constructor that is kept out of line, both as
 * retail has them. Two functions that nothing calls (UnusedTargetCount, UnusedHasNoTargets) put the
 * list's size() and the vectors' const begin() where retail has them: instances come out behind
 * the function that asks for them first, and retail's stand behind functions the link dropped.
 * Earlier: wave 43 closed three predicates: IsNotOfKind with `#pragma opt_dead_assignments off`
 * around it and the comparison written kind != ownerKind (the pragma sweep,
 * probes/Game_TargetManageTask_W43p.py, _W43s.py); IsFacing, which compares with the float at 0x24
 * (not m_radius) and subtracts the target's position from position, with the shared pointer in a
 * block that ends before the comparison (_W43s2.py to _W43s5.py); and StoreDistance, whose setter
 * takes the offset and its pointer through px (_W43s6.py to _W43s9.py). HasFlags and LacksFlags
 * match since wave 42 (AnyFlag, probes/Game_TargetManageTask_W42.py). */
#define MSL_ALGORITHM_FOR_EACH
#define MSL_ALGORITHM_REMOVE_IF
#define MSL_LIST_ACCESSORS
#define MSL_LIST_DEREF_DIRECT
#define MSL_LIST_RANGE_INSERT
#define PTRVECTOR_ASSIGN
#define TARGETSEARCHLIST_LAYOUT
#include <algorithm>
#include <list>

#include "Game/CharInfo.h"
#include "Game/DebugDisp.h"
#include "Game/DebugDraw.h"
#include "Game/MathTypes.h"
#include "Game/PtrVector.h"
#include "Game/Target.h"
#include "Game/TargetSearchList.h"
#include "Game/Task.h"
#include "Game/Vector3.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include <boost/bind.hpp>
#include <dolphin/types.h>
#include "size_assert.h"

extern "C" {
/* The normal of a vector, by value, and the dot product (see Game/WeaponLockonBase.cpp). */
Vec3f fn_8040CEE8(const Vec3f *vector);
float fn_8040CF90(const Vec3f *a, const Vec3f *b);
}

/* fn_8040CD74 called as returning a - b by value (see Game/ArkCannon.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* A bound vector as the math routines take it. */
#define VEC(v) reinterpret_cast<const Vec3f *>(&(v))

/* The distance squared that fn_801E8218 stores in a target (field 0x4). */
#define TARGET_DISTANCE(target) (*reinterpret_cast<float *>(&(target)->field_0x4))

/* TargetList (class name from RTTI; vtable at 0x8053DC08): the targets the manager knows. */
class TargetList {
  public:
    typedef std::list<boost::weak_ptr<Target> > Targets;

    TargetList();
    virtual ~TargetList();

    /* 0x4 */ Targets m_targets;
};
SIZE_ASSERT(TargetList, 0x10);

/* The target manager (class name unknown; a function-local static, see Game/WeaponLockonBase.cpp). */
class UnkTargetManager_80060058 {
  public:
    UnkTargetManager_80060058();
    ~UnkTargetManager_80060058();

    /* 0x0 */ bool m_debugDraw;
    /* 0x4 */ TargetList m_list;
};
SIZE_ASSERT(UnkTargetManager_80060058, 0x14);

/* TargetManageTask (class name from RTTI): draws the targets in the debug view. */
class TargetManageTask : public Task {
  public:
    TargetManageTask(Task *parent) : Task(parent) {
        m_name = "TargetManager";
    }
    virtual ~TargetManageTask();
    virtual void Tick(float dt);
};
SIZE_ASSERT(TargetManageTask, 0x28);

typedef const boost::weak_ptr<Target> *TargetEntry;

extern "C" {
UnkTargetManager_80060058 *fn_80060058(void);
}

/* The predicates the searches bind (names inferred). */

/* Stores the length squared of offset in the target (name inferred). The length is taken here, after
 * the target's pointer is read into a local: retail reads it between the subtraction and
 * fn_8040CF2C. The pointer is read through px, not the inline operator-> or get(), so that this
 * function is expanded (wave 43). */
static inline void SetDistance(const boost::shared_ptr<Target> &t, const Vec3f &offset) {
    Target *target = t.px;
    TARGET_DISTANCE(target) = fn_8040CF2C(&offset);
}

/* Stores the distance squared from position in the target. The position is read through px: in an
 * argument of an inline call the inline operator-> would be called out of line (wave 43,
 * probes/Game_TargetManageTask_W43s6.py to _W43s9.py). */
// fn_801E91D8: store distance
static void fn_801E91D8(TargetEntry target, const Vector3 &position) {
    SetDistance(target->lock(), ((VectorSubtractFn)fn_8040CD74)(
        &(const Vec3f &)target->lock().px->GetPosition(VEC(position)), VEC(position)));
}

/* Whether the target is not active. */
// fn_801E9188: is inactive
static bool fn_801E9188(TargetEntry target) {
    return !target->lock()->IsActive();
}

/* Whether the stored distance squared is beyond rangeSq. */
// fn_801E9120: is beyond
static bool fn_801E9120(TargetEntry target, float rangeSq) {
    return TARGET_DISTANCE(target->lock()) > rangeSq;
}

/* Whether the target is set and the direction from it to position lies inside its cone: the dot
 * product with the set direction below field 0x24 (meaning inferred; m_radius at 0x20 is not
 * read). The shared pointer lives in a block that ends before the comparison, so that its
 * destructor runs between the loads and the compare, as retail has it (wave 43,
 * probes/Game_TargetManageTask_W43s2.py to _W43s5.py). */
static bool IsFacing(TargetEntry target, const Vector3 &position) {
    float dot;
    float limit;
    {
        boost::shared_ptr<Target> locked(target->lock());
        if (!locked->IsPositionSet()) {
            return false;
        }
        Vec3f direction;
        fn_800091EC(&direction, &(const Vec3f &)fn_8040CEE8(&(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
                                    VEC(position), &(const Vec3f &)locked->GetPosition(VEC(position)))));
        dot = fn_8040CF90(&direction, &locked->m_setPosition);
        limit = locked->field_0x24;
    }
    return dot < limit;
}

/* Whether target has any of flags (name inferred). Read through this inline function, the and
 * takes the target's flags as its first operand, as retail's does (wave 42). */
static inline bool AnyFlag(const Target *target, u32 flags) {
    return (target->m_flags & flags) != 0;
}

/* Whether the target has any of flags. */
// fn_801E8FBC: has flags
static bool fn_801E8FBC(TargetEntry target, u32 flags) {
    return AnyFlag(target->lock().get(), flags);
}

/* Whether the target has none of flags. */
// fn_801E8F5C: lacks flags
static bool fn_801E8F5C(TargetEntry target, u32 flags) {
    bool has = AnyFlag(target->lock().get(), flags);
    return !has;
}

/* Whether the target's owner is not of kind (CharInfo field 0x5C). The dead-assignment pass is off
 * for it: then GC/2.7 loads the owner's kind, runs the two destructors and compares afterwards, as
 * retail does (wave 43, probes/Game_TargetManageTask_W43p.py and _W43s.py). */
#pragma opt_dead_assignments off
// fn_801E8E94: is not of kind
static bool fn_801E8E94(TargetEntry target, int kind) {
    boost::shared_ptr<Target> locked(target->lock());
    boost::shared_ptr<CharInfo> owner(locked->m_owner.lock());
    if (owner.get() != 0) {
        int ownerKind = owner->field_0x5C;
        return kind != ownerKind;
    }
    return true;
}
#pragma opt_dead_assignments reset

/* Whether the target lies outside the cone of cosine cosAngle about direction from position. */
// fn_801E8DE0: is outside cone
static bool fn_801E8DE0(TargetEntry target, const Vector3 &position, const Vector3 &direction,
                          float cosAngle) {
    Vec3f offset;
    fn_800091EC(&offset, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
                             &(const Vec3f &)target->lock()->GetPosition(VEC(position)), VEC(position)));
    return !(fn_8040CF90(VEC(direction), &(const Vec3f &)fn_8040CEE8(&offset)) > cosAngle);
}

/* Whether the target is other. */
// fn_801E8D5C: is target
static bool fn_801E8D5C(TargetEntry target, const boost::weak_ptr<Target> &other) {
    return target->lock() == other.lock();
}

/* Whether the target belongs to owner. */
// fn_801E8C74: is owned by
static bool fn_801E8C74(TargetEntry target, const boost::shared_ptr<CharInfo> &owner) {
    boost::shared_ptr<Target> locked(target->lock());
    boost::shared_ptr<CharInfo> targetOwner(locked->m_owner.lock());
    if (targetOwner.get() != 0 && targetOwner == owner) {
        return true;
    }
    return false;
}

TargetList::TargetList() {}

TargetList::~TargetList() {}

TargetSearchList::TargetSearchList(const TargetList &list) {
    m_targets.reserve(list.m_targets.size());
    for (TargetList::Targets::const_iterator it = list.m_targets.begin(); it != list.m_targets.end(); it++) {
        m_targets.push_back(&*it);
    }
    m_end = m_targets.end();
}

TargetSearchList::TargetSearchList(const TargetSearchList &other) {
    m_targets.assign(other.Begin(), other.m_end);
    m_end = m_targets.end();
}

TargetSearchList::~TargetSearchList() {}

/* Not original: never called (the linker drops it). Retail has the vectors' const begin() behind
 * fn_801E848C's instances, ahead of the destructor, where only a function defined here that the
 * link dropped can have asked for them first; the copy constructor's Begin(), their caller, comes
 * later. What the function tested is a guess. */
bool UnusedHasNoTargets(const TargetSearchList *list) {
    return list->m_targets.begin() == list->m_end;
}

extern "C" {

/* The selected target nearest to position (name inferred). */
boost::weak_ptr<Target> fn_801E848C(TargetSearchList *list, const Vec3f *position) {
    boost::shared_ptr<Target> locked;
    if (list->m_targets.begin() == list->m_end) {
        return boost::weak_ptr<Target>();
    }
    TargetSearchList::iterator it = list->m_targets.begin();
    TargetEntry nearest = *it;
    locked = nearest->lock();
    float nearestDistance;
    if (locked.get() == 0) {
        /* A loop of one pass: retail loads the constant straight into the variable's register
         * (f31); assigned plainly, GC/2.7 loads it into f1 and copies it at the join. */
        for (int n = 0; n < 1; n++) {
            nearestDistance = 999999.9f;
        }
    } else {
        nearestDistance = fn_8040CF2C(&(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
            &(const Vec3f &)locked->GetPosition(position), position));
    }
    for (++it; it != list->m_end; ++it) {
        locked = (*it)->lock();
        if (locked.get() != 0) {
            float distance = fn_8040CF2C(&(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
                &(const Vec3f &)locked->GetPosition(position), position));
            if (nearestDistance > distance) {
                nearestDistance = distance;
                nearest = *it;
            }
        }
    }
    return *nearest;
}

/* Keeps the targets within range of position (name inferred). */
void fn_801E8218(TargetSearchList *list, const Vec3f *position, float range) {
    std::for_each(list->m_targets.begin(), list->m_end, boost::bind(fn_801E91D8, _1, *reinterpret_cast<const Vector3 *>(position)));
    list->m_end = std::remove_if(list->m_targets.begin(), list->m_end, boost::bind(fn_801E9120, _1, range * range));
}

/* Keeps the targets that face position (name inferred). */
void fn_801E81B0(TargetSearchList *list, const Vec3f *position) {
    list->m_end = std::remove_if(list->m_targets.begin(), list->m_end,
                                 boost::bind(IsFacing, _1, *reinterpret_cast<const Vector3 *>(position)));
}

/* Drops the targets with any of flags (name inferred). */
void fn_801E8138(TargetSearchList *list, int flags) {
    list->m_end = std::remove_if(list->m_targets.begin(), list->m_end, boost::bind(fn_801E8FBC, _1, (u32)flags));
}

/* Keeps the targets with any of flags (name inferred). */
void fn_801E80C0(TargetSearchList *list, int flags) {
    list->m_end = std::remove_if(list->m_targets.begin(), list->m_end, boost::bind(fn_801E8F5C, _1, (u32)flags));
}

/* Keeps the targets whose owner is of kind (name inferred). */
void fn_801E8048(TargetSearchList *list, int kind) {
    list->m_end = std::remove_if(list->m_targets.begin(), list->m_end, boost::bind(fn_801E8E94, _1, kind));
}

/* Keeps the targets inside the cone of cosine cosAngle about direction from position (name
 * inferred). */
void fn_801E7FB4(TargetSearchList *list, const Vec3f *position, float cosAngle, const Vec3f *direction) {
    list->m_end = std::remove_if(list->m_targets.begin(), list->m_end,
                                 boost::bind(fn_801E8DE0, _1, *reinterpret_cast<const Vector3 *>(position),
                                             *reinterpret_cast<const Vector3 *>(direction), cosAngle));
}

/* Drops target from the list (name inferred). */
void fn_801E7E48(TargetSearchList *list, const boost::weak_ptr<Target> &target) {
    list->m_end = std::remove_if(list->m_targets.begin(), list->m_end, boost::bind(fn_801E8D5C, _1, target));
}

/* Drops the targets of owner (name inferred). */
void fn_801E7C94(TargetSearchList *list, const boost::weak_ptr<CharInfo> &owner) {
    if (owner.expired()) {
        return;
    }
    boost::shared_ptr<CharInfo> locked(owner.lock());
    list->m_end = std::remove_if(list->m_targets.begin(), list->m_end, boost::bind(fn_801E8C74, _1, locked));
}

}

UnkTargetManager_80060058::UnkTargetManager_80060058() : m_debugDraw(false) {}

UnkTargetManager_80060058::~UnkTargetManager_80060058() {}

/* Not original: never called (the linker drops it). Retail has the list's size() and sz() behind
 * the registering function's instances, ahead of the manager's destructor, where only a function
 * defined here that the link dropped can have asked for them first; TargetSearchList's
 * constructor, the one caller left, comes much later. The number of targets is a guess. */
u32 UnusedTargetCount(const UnkTargetManager_80060058 *manager) {
    return manager->m_list.m_targets.size();
}

extern "C" {

/* Registers a target (name inferred; see Game/Target.cpp). */
void fn_801E7AF4(UnkTargetManager_80060058 *manager, boost::shared_ptr<Target> target) {
    if (!(target->m_flags & 0x800000)) {
        target->m_flags |= 0x800000;
        manager->m_list.m_targets.push_back(boost::weak_ptr<Target>(target));
    }
}

/* Drops the targets that no longer exist (name inferred). */
void fn_801E7A20(UnkTargetManager_80060058 *manager) {
    TargetList::Targets::iterator it = manager->m_list.m_targets.begin();
    while (it != manager->m_list.m_targets.end()) {
        TargetList::Targets::iterator current = it++;
        boost::shared_ptr<Target> locked(current->lock());
        if (locked.get() == 0) {
            manager->m_list.m_targets.erase(current);
        }
    }
}

/* A new list of the manager's active targets (name inferred). */
TargetSearchList *fn_801E7930(UnkTargetManager_80060058 *manager) {
    TargetSearchList *list = new TargetSearchList(manager->m_list);
    list->m_end = std::remove_if(list->m_targets.begin(), list->m_targets.end(), fn_801E9188);
    return list;
}

}

TargetManageTask::~TargetManageTask() {}

/* Draws a target as a sphere (name inferred). */
// fn_801E784C: draw target
static void fn_801E784C(boost::weak_ptr<Target> target) {
    UnkSphere_8004E6CC sphere;
    UnkColor_8040D2D8 color(0x80, 0xFF, 0xFF, 0xFF);
    fn_800091D0(&sphere.m_center, &(const Vec3f &)target.lock()->fn_801E7410());
    sphere.m_radius = 11.0f;
    fn_802E0F3C(&sphere, (const UnkDrawColor_802E0E84 *)&color);
}

void TargetManageTask::Tick(float dt) {
    UnkTargetManager_80060058 *manager = fn_80060058();
    if (manager->m_debugDraw) {
        std::for_each(manager->m_list.m_targets.begin(), manager->m_list.m_targets.end(), fn_801E784C);
    }
}

/* Creates the task (name inferred). */
extern "C" Task *fn_801E769C(Task *parent) {
    return new TargetManageTask(parent);
}
