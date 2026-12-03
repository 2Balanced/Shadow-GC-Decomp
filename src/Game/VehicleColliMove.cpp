/* The collision move of the vehicles (file and class names unknown): sweeps a vehicle's sphere
 * through the collision world, slides it along what it touches, keeps it out of the ground and
 * records the ground it stands on (UnkVehicleColliMove_8033377C), and the record of what a mover
 * stands on (UnkColliMoveContact_803334A4; Vehicle::CharaColliMove and the player's collision move
 * use it too). Names marked "(name inferred)" are not original. Definitions are in reverse address
 * order (deferred inlining emits functions last-defined first).
 *
 * NonMatching: every function but Settle matches, and all data matches.
 * - Sweep (0x80333B1C) matches since wave 44: its scalar locals are declared at the top of the
 *   function in the order of retail's registers (object r31, node r30, world r29, hits r28,
 *   previous r27, mode r26, attributes r25, kind r24, onGround r23, again r22) and the filter
 *   reaches the test through a pointer declared ahead of the loop (92 rows to 0,
 *   probes/Game_VehicleColliMove_W44.py; the recipe of Game/TVehicleCarMove.cpp's Sweep). Locals
 *   declared at the top get the saved registers in declaration order ahead of the parameters;
 *   declared where they are first set, the parameters get the high ones.
 * - Settle (0x803337EC): 13 rows since wave 44, all register allocation (20 before). Every scalar
 *   is declared at the top (world, counter, filter pointer, object, node, hits, the inner object
 *   and clear); retail has the counter in r30, AcceptHit's address in r28, &filter in r27 and
 *   object in r25, GC/2.7 &filter r30, object r28, the address r27 and the counter r25. A sample
 *   of 3000 of the 40320 orders of the eight declarations leaves 13 rows or more
 *   (probes/Game_VehicleColliMove_W44settle.py, _W44settleperm.py), as do the single declaration
 *   moves and optimizer pragmas of tools/shapesearch.py.
 * AcceptHit (0x80334314) matches since wave 40: its candidate is a pointer to const, so GC/2.7
 * moves the two loads above the stack stores as retail does (the filter callback's type says so
 * too). In Settle the 120 orders of the world, counter, filter, object and hit list declarations
 * at the top of the function all leave 20 rows (probes/Game_VehicleColliMove_settle_c.py), and so
 * do all 720 orders of those with the clear flag declared at the top too, with and without copy
 * propagation (wave 40, probes/Game_VehicleColliMove_settle_d.py); the residual is the lowest
 * saved registers, as in Game/VehicleSweep.cpp. Wave 41 (probes/Game_VehicleColliMove_W41.py):
 * copy propagation off for Sweep or Settle alone makes Sweep worse (90 to 100 rows) and leaves
 * Settle's 20. Wave 43: lifetimes off for Settle over the 120 orders of the world, counter,
 * filter pointer, object and hit list (probes/Game_VehicleColliMove_W43.py), and the object or the
 * filter pointer through inline functions, a while loop, an unsigned counter or the object and the
 * filter pointer declared in the loop (_W43b.py) give 20 to 31 rows; no optimizer pragma
 * (lifetimes, propagation, loop invariants, common subexpressions, pointer analysis) helps Sweep.
 * Wave 47 (agent g1): a colouring simulator replaying Settle's traced graph reproduces GC/2.7's
 * registers; none of the 40320 orders of the eight declared locals (nor with the hit-list
 * address or AcceptHit's address numbered among them, nor one value moved or given extra
 * neighbours) gives retail's (counter r30, AcceptHit r28, &filter r27; best 3 of 12 values).
 * Wave 49 (agent g2): the hit list's destructor was declared out of line, so the scope exits
 *   called __dt__19UnkHitList_800270CCFv, a symbol nothing defines (the unit could not have
 *   linked even with Settle's registers right); retail calls the C-named list destructor
 *   0x80026FB4 (Game/CollisionResult.cpp) with -1, so the destructor is now an inline call of
 *   it (the unit has no extab, so no out-of-line copy is emitted; registers unchanged, 13 rows).
 *   Traced again (v40 &filter, v53 AcceptHit, v41 counter, v39 object): colsim --want finds no
 *   single change and --greedy stops at 3 wrong; the counter as an up-counting loop, a local
 *   counter, while and do-while forms give 14 to 20 rows (probes/Game_VehicleColliMove_W49.py).
 * Wave 51 (agent M2, tools/autowant.py + colsim): &filter now comes from an inline that writes to its
 *   own parameter (SettleFilter, the lever of Game/NpcControlSonicType): 13 rows to 10, AcceptHit's
 *   address r28 and &filter r27 as in retail. Left: the hidden return pointer r30 and the counter
 *   r25 where retail has r29 and r30, and the object r29 for r25; colsim's only single change is
 *   the return pointer numbered above the locals (53.5 and up), then 3 wrong. Inline wrappers
 *   round fn_80021CA4/fn_80021E24 (with self or &filter), the world through an inline, the object
 *   through an inline, and the counter declared at every position or in the for give 10 to 29.
 * Wave 52 (agent G1, autowant + colsim; whole-file variants through
 *   probes/Game_VehicleColliMove_W52G1files.py): colsim on the traced graph wants the counter given one neighbour more (degree 28 to
 *   29, so it is no longer pushed in the first pass) together with the inner loop's AcceptHit address
 *   numbered between the world and the counter, i.e. a local declared there. With
 *   `UnkCollisionFilter_80021934 accept;` declared after world, the iterator constructed ahead of
 *   the inner loop, `accept = AcceptHit;` between the two and accept passed to fn_80021E24, every
 *   register is retail's (10 rows to 2),
 *   but GC/2.7 does not coalesce the address into the local (`addi r0; mr r25,r0` where retail has
 *   `addi r25`; 168 instructions to 167): the copy is that extra neighbour. Not coalesced either
 *   with the address through an inline result, &AcceptHit, a cast, a function-pointer or void *
 *   local, the local declared where it is set (17 rows), or lifetimes, common subexpressions or
 *   dead assignments off; propagation off 15 rows; the inner loop as an inline function taking the
 *   filter by value is not expanded (131 rows). That shape is not kept: objdiff scores the
 *   extra instruction lower than the ten register rows. */
#define BOOST_SP_NOT_EQUAL
#include "Game/CharInfo.h"
#include "Game/CharaColli.h"
#include "Game/CharaColliBaseCharInfo.h"
#include "Game/CollisionEffect.h"
#include "Game/GeometryLine.h"
#include "Game/TVehicleBase.h"
#include "Game/MathTypes.h"
#include "boost/shared_ptr.hpp"
#include "boost/weak_ptr.hpp"
#include "size_assert.h"

using Sonicteam::System::Geometry::Line;
using SonicteamUSA::System::CharaColli::CharaColliBase;
using SonicteamUSA::System::CharaColli::CharaColliBaseCharInfo;
using Vehicle::TVehicleBase;

namespace std {
float fabs(float x);
} // namespace std

/* fn_8040CD74 called as returning a - b by value (see ArkCannon.cpp). */
typedef Vec3f (*VectorSubtractFn)(const Vec3f *a, const Vec3f *b);

/* vector = value through the out-of-line assignment (see Game/GadgetUtil.h), and the
 * out-of-line copy constructor. */
inline void AssignVector(Vec3f &vector, const Vec3f &value) {
    fn_800091D0(&vector, &value);
}
inline void CopyVector(Vec3f &vector, const Vec3f &value) {
    fn_800091EC(&vector, &value);
}

/* A vector copied through the out-of-line vector copy constructor (fn_800091EC; see
 * Game/WeaponBullet.h, whose Fn8040CopyVector3 this mirrors). */
struct UnkCopyVector3_800091EC {
    UnkCopyVector3_800091EC() {}
    UnkCopyVector3_800091EC(const UnkCopyVector3_800091EC &v) {
        fn_800091EC(reinterpret_cast<Vec3f *>(this), reinterpret_cast<const Vec3f *>(&v));
    }

    float x;
    float y;
    float z;
};

/* A collision shape of the world (SonicteamUSA::System::Range::RangeBase, from RTTI; see
 * Game/RangeBase.h): its position at 0x4, and its rotation (slot 0x08; name
 * inferred). */
namespace SonicteamUSA {
namespace System {
namespace Range {
class RangeBase {
  public:
    virtual Vec3f GetRotation();

    /* 0x04 */ Vec3f m_position;
};
} // namespace Range
} // namespace System
} // namespace SonicteamUSA

/* A length (name inferred). As a call it is not a constant expression, so the constants below are
 * stored by a static initializer, as in retail (see CityBombBig.cpp). */
inline float Span(float length) {
    return length;
}

/* How far the sweep pushes away from what it touched, and the radius of the vehicle's sphere
 * (names inferred). */
static float s_skin = Span(0.020000001f);
static float s_radius = Span(7.0f);

/* A list of colliders (struct name unknown; a std::list<boost::shared_ptr<CharaColliBase> > of the
 * game's library, whose instances are weak functions of the player's collision move around
 * 0x80095000). A node holds the value at 0x8. */
struct UnkColliListNode_80095198 {
    /* 0x00 */ UnkColliListNode_80095198 *m_next;
    /* 0x04 */ UnkColliListNode_80095198 *m_prev;
    /* 0x08 */ boost::shared_ptr<CharaColliBase> m_value;
};

struct UnkColliListIter_80095198 {
    UnkColliListIter_80095198(const UnkColliListIter_80095198 &other) : m_node(other.m_node) {}

    UnkColliListNode_80095198 *m_node;
};

struct UnkColliListConstIter_80097DA0 {
    UnkColliListConstIter_80097DA0(const UnkColliListConstIter_80097DA0 &other) : m_node(other.m_node) {}

    bool operator!=(const UnkColliListConstIter_80097DA0 &other) const {
        return m_node != other.m_node;
    }
    const boost::shared_ptr<CharaColliBase> &operator*() const {
        return m_node->m_value;
    }

    UnkColliListNode_80095198 *m_node;
};

/* The list's input iterator (struct name unknown). */
struct UnkColliListInputIter_803342C4 {
    UnkColliListInputIter_803342C4(const UnkColliListConstIter_80097DA0 &it) : m_node(it.m_node) {}
    UnkColliListInputIter_803342C4(const UnkColliListInputIter_803342C4 &it) : m_node(it.m_node) {}

    UnkColliListNode_80095198 *m_node;
};

/* The empty iterator-category argument of the list's range insertion (struct name unknown). */
struct UnkIterTag_80099328 {};

struct UnkColliList_80095314;

extern "C" {
/* The list's constructor and destructor, push_back, end, const begin and end, the const iterator's
 * post-increment, and the range insertion behind insert (behaviour inferred). */
void fn_80095314(UnkColliList_80095314 *list);
void fn_800951D4(UnkColliList_80095314 *list, int flag);
void fn_8009514C(UnkColliList_80095314 *list, const boost::shared_ptr<CharaColliBase> *value);
UnkColliListIter_80095198 fn_80095198(UnkColliList_80095314 *list);
UnkColliListConstIter_80097DA0 fn_80097DA0(const UnkColliList_80095314 *list);
UnkColliListConstIter_80097DA0 fn_80097D64(const UnkColliList_80095314 *list);
UnkColliListConstIter_80097DA0 fn_80099230(UnkColliListConstIter_80097DA0 *it, int);
void fn_80099328(UnkColliList_80095314 *list, UnkColliListIter_80095198 position,
                 UnkColliListInputIter_803342C4 first, UnkColliListInputIter_803342C4 last,
                 UnkIterTag_80099328 tag);
}

struct UnkColliList_80095314 {
    UnkColliListIter_80095198 end() {
        return fn_80095198(this);
    }
    void push_back(const boost::shared_ptr<CharaColliBase> &value) {
        fn_8009514C(this, &value);
    }
    /* A weak function of this unit (0x803342C4). */
    void insert(UnkColliListIter_80095198 position, UnkColliListInputIter_803342C4 first,
                UnkColliListInputIter_803342C4 last) {
        fn_80099328(this, position, first, last, UnkIterTag_80099328());
    }

    /* 0x00 */ u8 field_0x0[0xC];
};

/* What the sweep's filter skips and accepts (struct name unknown; a weak constructor and
 * destructor of this unit, 0x80333AE4 and 0x80333A88): hits on the colliders of m_owner and on
 * the colliders in m_ignore are skipped; other hits count when their attributes share a bit with
 * m_mask (names inferred). */
struct UnkColliMoveFilter_80333AE4 {
    UnkColliMoveFilter_80333AE4() {
        fn_80095314(&m_ignore);
    }
    ~UnkColliMoveFilter_80333AE4() {
        fn_800951D4(&m_ignore, -1);
    }

    /* 0x00 */ boost::weak_ptr<CharInfo> m_owner;
    /* 0x08 */ u32 m_mask;
    /* 0x0C */ UnkColliList_80095314 m_ignore;
};
SIZE_ASSERT(UnkColliMoveFilter_80333AE4, 0x18);

/* What the sweep passes its filter for each candidate hit (see MeteorsHolder.cpp). */
struct UnkCollisionCandidate_80021934 {
    /* 0x00 */ u8 field_0x0[0x8];
    /* 0x08 */ CharaColliBase *m_collider;
    /* 0x0C */ u32 m_attributes;
    /* 0x10 */ const UnkColliMoveFilter_80333AE4 *m_filter;
};

typedef bool (*UnkCollisionFilter_80021934)(const UnkCollisionCandidate_80021934 *candidate);

/* A sphere: centre and radius (built by fn_80021C04; see MeteorsHolder.cpp). */
struct UnkSphere_80021C04 {
    /* 0x00 */ float center[3];
    /* 0x0C */ float radius;
};

/* A line segment set up by fn_80020A20 (0x18 bytes; see DiablonPartsBeam.cpp). */
struct UnkLine_80020A20 {
    u8 field_0x0[0x18];
};

/* A node of the sweep's hits (see MeteorsHolder.cpp): its collision object at 0xC and the world
 * object at 0x14 (names inferred). */
struct UnkColliContactNode_800587A0;
extern "C" u32 fn_80026588(UnkColliContactNode_800587A0 *node);
struct UnkColliContactNode_800587A0 {
    /* The hit's attributes and its kind, the low 28 and the high 4 bits of its flags (names
     * inferred). */
    u32 GetAttributes() {
        return fn_80026588(this) & 0x0FFFFFFF;
    }
    u32 GetKind() {
        return fn_80026588(this) >> 28;
    }

    /* 0x00 */ u8 field_0x0[0xC];
    /* 0x0C */ SonicteamUSA::System::Range::RangeBase *m_collider;
    /* 0x10 */ u8 field_0x10[0x14 - 0x10];
    /* 0x14 */ void *m_object;
};

/* An iterator over the hits (layout from fn_8001EDFC; see BlockChange.cpp). */
struct UnkColliContactIter_8001EDFC {
    UnkColliContactIter_8001EDFC(UnkColliContactNode_800587A0 *node) : m_node(node) {}

    UnkColliContactNode_800587A0 *m_node;
};

/* The hits of a sweep (see MeteorsHolder.cpp), and the hit list a line test fills (constructor
 * 0x800270CC; struct name unknown). */
struct CollisionResultList;
struct UnkHitList_800270CC;

extern "C" {
UnkHitList_800270CC *fn_800270CC(UnkHitList_800270CC *list);
void fn_80026FB4(CollisionResultList *hits, int arg1);
}

struct UnkHitList_800270CC {
    UnkHitList_800270CC() {
        fn_800270CC(this);
    }
    /* The list's destructor is the C-named 0x80026FB4 (Game/CollisionResult.cpp). */
    ~UnkHitList_800270CC() {
        fn_80026FB4(reinterpret_cast<CollisionResultList *>(this), -1);
    }

    /* 0x00 */ u8 field_0x0[0x1C];
};

/* The first hit of a line test (see DiablonPartsBeam.cpp). */
struct UnkLineHit_8002735C {
    /* 0x00 */ u8 field_0x0[0x14];
    /* 0x14 */ void *m_object;
};

/* The vehicle as the collision move calls it: TVehicleBase's slot 0x40 takes the hit the vehicle
 * touched (Vehicle/TVehicleBase.h declares the slot without its argument; meaning inferred). */
class UnkVehicleHitView_80333B1C {
  public:
    /* 0x00 */ u8 field_0x0[0x38];

    /* 0x38: vtable pointer */
    virtual void vf_0x08();
    virtual void vf_0x0C();
    virtual void vf_0x10();
    virtual void vf_0x14();
    virtual void vf_0x18();
    virtual void vf_0x1C();
    virtual void vf_0x20();
    virtual void vf_0x24();
    virtual void vf_0x28();
    virtual void vf_0x2C();
    virtual void vf_0x30();
    virtual void vf_0x34();
    virtual void vf_0x38();
    virtual void vf_0x3C();
    virtual void OnHit(const UnkColliContactIter_8001EDFC &hit);
};

extern "C" {
/* The collision world, a sphere from a centre and a radius, and the sweep of a sphere along a
 * velocity; it returns the hits that filter accepts, or null (see MeteorsHolder.cpp). */
void *fn_80020D40(void);
void fn_80021C04(UnkSphere_80021C04 *sphere, const Vec3f *center, float radius);
CollisionResultList *fn_80021934(void *world, const UnkSphere_80021C04 *sphere, const Vec3f *velocity,
                                 int arg3, int arg4, CollisionResultList *previous,
                                 UnkCollisionFilter_80021934 filter, const UnkColliMoveFilter_80333AE4 *self,
                                 int arg8);
/* The hits of a sphere and of a line against the world (behaviour inferred). */
CollisionResultList *fn_80021CA4(void *world, const UnkSphere_80021C04 *sphere, int arg2, int arg3,
                                 UnkCollisionFilter_80021934 filter, const UnkColliMoveFilter_80333AE4 *self,
                                 UnkHitList_800270CC *list);
CollisionResultList *fn_80021E24(void *world, const Line *line, int arg2, int arg3,
                                 UnkCollisionFilter_80021934 filter, const UnkColliMoveFilter_80333AE4 *self);
void fn_800265A4(CollisionResultList *hits, int arg1);
/* A debug line from start to end (see DiablonPartsBeam.cpp), and whether it is drawn (behaviour
 * inferred). */
void *fn_80020A20(UnkLine_80020A20 *line, const Vec3f *start, const Vec3f *end);
bool fn_801BFB70(void *line);
/* The first hit, the release of a hit list, and the hits as a list (see DiablonPartsBeam.cpp). */
UnkLineHit_8002735C *fn_8002735C(CollisionResultList *hits);
void fn_80026FB4(CollisionResultList *hits, int arg1);
void fn_80026A40(UnkHitList_800270CC *list);
UnkColliContactNode_800587A0 *fn_8001EE04(void *hits);
UnkColliContactNode_800587A0 *fn_8001EDEC(void *hits);
UnkColliContactIter_8001EDFC fn_80027374(UnkColliContactIter_8001EDFC *it, int);
/* A world object's position and normal, its distance (behaviour inferred) and its kind. */
const Vec3f *fn_8001E9BC(void *object);
const Vec3f *fn_800266D4(void *object);
float fn_80097D0C(void *object);
int fn_80099080(void *object);
/* A hit's attributes and its collider (see BlockChange.cpp). */
u32 fn_80026588(UnkColliContactNode_800587A0 *node);
boost::weak_ptr<CharaColliBase> fn_800587A0(UnkColliContactNode_800587A0 *node);
/* The character info a collider is attached to (a weak member function of CharaColliBaseCharInfo;
 * behaviour from its body). */
boost::weak_ptr<CharInfo> fn_800586EC(CharaColliBaseCharInfo *collider);
/* A collision object's update and its kind (behaviour inferred). */
void fn_80028CA4(SonicteamUSA::System::Range::RangeBase *object);
u32 fn_80028ECC(SonicteamUSA::System::Range::RangeBase *object);

/* The vehicle's body and second collider, its ground hooks (behaviour inferred). */
boost::shared_ptr<CharaColliBase> fn_801B6350(TVehicleBase *vehicle);
boost::shared_ptr<CharaColliBase> fn_801B6380(TVehicleBase *vehicle);
void fn_801B6184(TVehicleBase *vehicle);

/* A 32-bit flag word (see ArkCannon.cpp). */
void fn_80014E04(u32 *flags);
void fn_80014E1C(u32 *flags, int bit);
void fn_8006127C(u32 *flags, int bit);
bool fn_80014E34(u32 *flags, int bit);

/* Vector helpers (behaviour inferred from their bodies; see ArkCannon.cpp and Bomb.cpp). */
Vec3f fn_800091A4(const Vec3f *vector, float scale);
Vec3f fn_8040CDA8(const Vec3f *vector, float scale);
Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);
void fn_8040CE04(Vec3f *vector, const Vec3f *value); /* -= */
void fn_8040CE60(Vec3f *vector);
float fn_8040CE74(Vec3f *vector);
Vec3f fn_8040CEE8(const Vec3f *vector);
float fn_8040CF90(const Vec3f *a, const Vec3f *b);
void fn_8040CFF8(Vec3f *vector, const Vec3f *value); /* += */
void fn_8040F990(Vec3f *along, Vec3f *across, const Vec3f *vector,
                 const Vec3f *normal);
Vec3f fn_80093230(const Vec3f *direction);
Vec3f fn_80016284(const Vec3f *vector);
}

/* a += b, a -= b and their dot product (through the vector helpers). */
inline void AddVector(Vec3f &a, const Vec3f &b) {
    fn_8040CFF8(&a, &b);
}
inline void SubVector(Vec3f &a, const Vec3f &b) {
    fn_8040CE04(&a, &b);
}
inline float Dot(const Vec3f &a, const Vec3f &b) {
    return fn_8040CF90(&a, &b);
}

/* What a mover stands on (struct name unknown; constructor 0x803334A4): a character (m_chara)
 * or, when m_isCollider is set, a collider (m_collider) and its collision object (names
 * inferred). */
struct UnkColliMoveContact_803334A4 {
    UnkColliMoveContact_803334A4();
    ~UnkColliMoveContact_803334A4();

    bool IsValid() const;
    void SetCharInfo(const boost::weak_ptr<CharInfo> &charInfo);
    void Set(const boost::weak_ptr<CharInfo> &charInfo, const boost::weak_ptr<CharaColliBase> &collider,
             SonicteamUSA::System::Range::RangeBase *object);
    void Reset();

    /* 0x00 */ u8 m_isCollider;
    /* 0x04 */ boost::weak_ptr<CharInfo> m_chara;
    /* 0x0C */ boost::weak_ptr<CharaColliBase> m_collider;
    /* 0x14 */ SonicteamUSA::System::Range::RangeBase *m_object;
};
SIZE_ASSERT(UnkColliMoveContact_803334A4, 0x18);

/* The placement taken from a contact (struct name unknown; names inferred). */
struct UnkColliMovePlacement_80333098 {
    /* 0x00 */ Vec3f m_position;
    /* 0x0C */ Vec3f m_rotation;
    /* 0x18 */ u32 m_kind;
};

extern "C" {
void fn_801B61B0(TVehicleBase *vehicle, const UnkColliMoveContact_803334A4 *contact);
}

/* The flag word of the collision move (class name unknown; its out-of-line members are the
 * fn_80014E04 family above). */
struct UnkColliMoveFlags {
    UnkColliMoveFlags() {
        fn_80014E04(&m_bits);
    }

    u32 m_bits;
};

/* The collision move of a vehicle (class name unknown; constructor 0x8033377C). m_flags: bit 0 on
 * the ground, bit 1 the debug line is drawn, bit 2 just landed (meanings inferred). */
class UnkVehicleColliMove_8033377C {
  public:
    UnkVehicleColliMove_8033377C(TVehicleBase *vehicle);
    ~UnkVehicleColliMove_8033377C();

    bool Move(Vec3f *position, Vec3f *velocity, bool ground, UnkColliList_80095314 *ignore);
    void SetTrackGround(u8 track);
    /* Ticks the ground effect (name inferred). */
    void TickGround(float dt);
    void ClearOnGround();
    bool IsLanding();
    bool IsOnGround();
    bool IsLineDrawn();

    /* 0x00 */ Vec3f m_velocity;
    /* 0x0C */ Vec3f m_normal;
    /* 0x18 */ TVehicleBase *m_vehicle;
    /* 0x1C */ UnkColliMoveFlags m_flags;
    /* 0x20 */ CollisionEffect m_ground; /* the effect of the ground the vehicle stands on */
    /* 0x24 */ u8 m_trackGround;
};
SIZE_ASSERT(UnkVehicleColliMove_8033377C, 0x28);

/* Accepts a candidate hit of the sweep (name inferred). */
static bool AcceptHit(const UnkCollisionCandidate_80021934 *candidate) {
    const UnkColliMoveFilter_80333AE4 *filter = candidate->m_filter;
    if (candidate->m_collider != 0) {
        if (!filter->m_owner.expired()) {
            CharaColliBaseCharInfo *charCollider = dynamic_cast<CharaColliBaseCharInfo *>(candidate->m_collider);
            if (charCollider != 0 && fn_800586EC(charCollider).lock() == filter->m_owner.lock()) {
                return false;
            }
        }
        UnkColliListConstIter_80097DA0 it = fn_80097DA0(&filter->m_ignore);
        CharaColliBase *collider = candidate->m_collider;
        for (; it != fn_80097D64(&filter->m_ignore); fn_80099230(&it, 0)) {
            if (collider == (*it).get()) {
                return false;
            }
        }
    }
    return (candidate->m_attributes & filter->m_mask) != 0;
}

/* Sweeps the sphere around position along velocity through the world, sliding along what it
 * touches; returns whether it stands on the ground (name inferred). */
static bool Sweep(Vec3f *normal, TVehicleBase *vehicle, Vec3f *position, Vec3f *velocity,
                  CollisionEffect *ground, UnkColliMoveContact_803334A4 *contact,
                  const UnkColliList_80095314 *ignore, int count) {
    void *object;
    UnkColliContactNode_800587A0 *node;
    void *world;
    CollisionResultList *hits;
    CollisionResultList *previous;
    int mode;
    u32 attributes;
    u32 kind;
    bool onGround;
    bool again;
    world = fn_80020D40();
    previous = 0;
    UnkSphere_80021C04 sphere;
    fn_80021C04(&sphere, position, s_radius);
    Vec3f move;
    fn_800091EC(&move, velocity);
    mode = 1;
    attributes = 0;
    kind = 0;
    UnkColliMoveFilter_80333AE4 filter;
    filter.m_mask = 0x3A93;
    if (vehicle != 0) {
        boost::shared_ptr<CharaColliBase> collider;
        collider = fn_801B6350(vehicle);
        if (collider.get() != 0) {
            filter.m_ignore.push_back(collider);
        }
        collider = fn_801B6380(vehicle);
        if (collider.get() != 0) {
            filter.m_ignore.push_back(collider);
        }
        if (ignore != 0) {
            filter.m_ignore.insert(filter.m_ignore.end(), fn_80097DA0(ignore), fn_80097D64(ignore));
        }
        filter.m_owner = vehicle->GetRider();
        if (fn_80014E34(&vehicle->m_vehicleFlags, 0)) {
            mode = 2;
        }
    }
    float grounds = 0.0f;
    onGround = false;
    Vec3f groundPosition;
    const UnkColliMoveFilter_80333AE4 *self = &filter;
    do {
        again = false;
        Vec3f start;
        fn_800091EC(&start, &move);
        hits = fn_80021934(world, &sphere, &move, 3, mode, previous, AcceptHit, self, 0);
        if (previous != 0) {
            fn_80026FB4(previous, 1);
            previous = 0;
        }
        fn_8040CFF8(reinterpret_cast<Vec3f *>(sphere.center), &move);
        if (hits != 0) {
            if (contact != 0) {
                contact->Reset();
            }
            fn_8040CE60(normal);
            grounds = 0.0f;
            Vec3f remain;
            fn_800091EC(&remain, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&start, &move));
            Vec3f push(0.0f, 0.0f, 0.0f);
            float pushes = 0.0f;
            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); (node = it.m_node) != fn_8001EDEC(hits);
                 fn_80027374(&it, 0)) {
                object = node->m_object;
                Vec3f hitNormal;
                fn_800091EC(&hitNormal, fn_800266D4(object));
                if (fn_8040CF90(&hitNormal, &remain) <= 0.0f) {
                    SubVector(remain, fn_80093230(&hitNormal));
                }
                if (fn_8040CF90(&hitNormal, velocity) <= 0.0f) {
                    Vec3f along;
                    Vec3f across;
                    fn_8040F990(&along, &across, velocity, &hitNormal);
                    if (vehicle != 0) {
                        UnkColliContactIter_8001EDFC hit(node);
                        reinterpret_cast<UnkVehicleHitView_80333B1C *>(vehicle)->OnHit(hit);
                    }
                    if (!(across.x * across.x + across.y * across.y + across.z * across.z < 0.0001f) &&
                        fn_8040CF90(&across, velocity) <= 0.0f) {
                        fn_8040CE60(velocity);
                    } else {
                        float slope = Dot(hitNormal, Vec3f(0.0f, 1.0f, 0.0f));
                        if (std::fabs(slope) < 0.0871557427f) {
                            slope = Dot(fn_8040CEE8(velocity), fn_8040CEE8(&along));
                            float half = 0.5f * slope;
                            Vec3f slide;
                            CopyVector(slide, fn_8040CDA8(&fn_80016284(&along), 1.0f + half));
                            fn_8040CFF8(velocity, &slide);
                        } else {
                            AssignVector(*velocity, across);
                            if (slope > 0.57357645f) {
                                fn_8040CFF8(normal, &hitNormal);
                                grounds += 1.0f;
                                AssignVector(groundPosition, *fn_8001E9BC(object));
                                attributes = node->GetAttributes();
                                kind = node->GetKind();
                                onGround = true;
                                boost::shared_ptr<CharaColliBase> collider = fn_800587A0(node).lock();
                                boost::weak_ptr<CharInfo> owner;
                                if (collider.get() != 0) {
                                    boost::shared_ptr<CharaColliBaseCharInfo> charCollider =
                                        boost::dynamic_pointer_cast<CharaColliBaseCharInfo>(collider);
                                    owner = fn_800586EC(charCollider.get());
                                    if (contact != 0 && !owner.expired()) {
                                        contact->Set(owner, fn_800587A0(node), node->m_collider);
                                    }
                                }
                            }
                        }
                    }
                }
                AddVector(reinterpret_cast<Vec3f &>(sphere.center), fn_800091A4(&hitNormal, s_skin));
                if (fn_80099080(object) == 1) {
                    Vec3f offset;
                    fn_800091EC(&offset, &(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(
                                             reinterpret_cast<Vec3f *>(sphere.center), fn_8001E9BC(object)));
                    float distance = fn_8040CF90(&offset, &hitNormal);
                    if (distance >= 0.0f && fn_8040CF2C(&offset) < sphere.radius * sphere.radius) {
                        Vec3f out;
                        CopyVector(out, fn_8040CDA8(&hitNormal, sphere.radius - distance));
                        fn_8040CFF8(reinterpret_cast<Vec3f *>(sphere.center), &out);
                        fn_8040CFF8(&push, &out);
                        pushes += 1.0f;
                    }
                }
                count--;
            }
            if (pushes > 1.0f) {
                Vec3f average;
                CopyVector(average, fn_8040CDA8(&push, 1.0f / pushes));
                fn_8040CE04(reinterpret_cast<Vec3f *>(sphere.center), &average);
            }
            if (fn_8040CF2C(&remain) > 0.001f) {
                again = true;
                AssignVector(move, remain);
            }
        }
        if (again) {
            previous = hits;
            hits = 0;
        }
    } while (again && count > 0);
    if (hits != 0) {
        fn_80026FB4(hits, 1);
    }
    if (previous != 0) {
        fn_80026FB4(previous, 1);
    }
    if (grounds >= 1.0f) {
        fn_8040CE74(normal);
        if (ground != 0) {
            fn_803444E0(ground, &groundPosition, normal, attributes, kind);
        }
    } else {
        fn_800091D0(normal, &Vec3f(0.0f, 1.0f, 0.0f));
    }
    AssignVector(*position, reinterpret_cast<Vec3f &>(sphere.center));
    return onGround;
}

/* Moves position out of the world objects within distance below it (name inferred; direction is
 * unused). */
/* The filter Settle passes to the tests (name inferred). */
static inline const UnkColliMoveFilter_80333AE4 *SettleFilter(const UnkColliMoveFilter_80333AE4 *filter) {
    filter = static_cast<const UnkColliMoveFilter_80333AE4 *>(filter);
    return filter;
}

static UnkCopyVector3_800091EC Settle(const Vec3f &position, const Vec3f &direction,
                                      float distance) {
    void *world;
    int i;
    const UnkColliMoveFilter_80333AE4 *self;
    void *object;
    UnkColliContactNode_800587A0 *node;
    CollisionResultList *hits;
    void *touched;
    bool clear;
    world = fn_80020D40();
    UnkColliMoveFilter_80333AE4 filter;
    filter.m_mask = 0x3A93;
    UnkCopyVector3_800091EC point;
    fn_800091EC(reinterpret_cast<Vec3f *>(&point), &position);
    /* A named constant: GC/2.7 then adds distance + 1.0f in retail's operand order. */
    float one = 1.0f;
    float reach = distance + one;
    float lift = distance + s_skin;
    self = SettleFilter(&filter);
    for (i = 3; i > 0; i--) {
        UnkHitList_800270CC list;
        UnkSphere_80021C04 sphere;
        fn_80021C04(&sphere, reinterpret_cast<Vec3f *>(&point), reach);
        hits = fn_80021CA4(world, &sphere, 1, 2, AcceptHit, self, &list);
        if (hits != 0) {
            object = fn_8002735C(hits)->m_object;
            if (fn_80097D0C(object) < distance) {
                AssignVector(reinterpret_cast<Vec3f &>(point), fn_8040CDD0(fn_8001E9BC(object),
                                                &fn_8040CDA8(fn_800266D4(object), lift)));
                fn_80026FB4(hits, 1);
                fn_80026A40(&list);
                continue;
            }
            fn_80026FB4(hits, 1);
        }
        clear = true;
        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(&list)); (node = it.m_node) != fn_8001EDEC(&list);
             fn_80027374(&it, 0)) {
            touched = node->m_object;
            Line line;
            AssignVector(line.m_start, reinterpret_cast<Vec3f &>(point));
            AssignVector(line.m_end, *fn_8001E9BC(touched));
            CollisionResultList *blocked = fn_80021E24(world, &line, 1, 2, AcceptHit, self);
            if (blocked != 0) {
                fn_800265A4(blocked, 1);
            } else {
                AssignVector(reinterpret_cast<Vec3f &>(point), fn_8040CDD0(fn_8001E9BC(touched),
                                                &fn_8040CDA8(fn_800266D4(touched), lift)));
                clear = false;
                break;
            }
        }
        fn_80026A40(&list);
        if (clear) {
            break;
        }
    }
    return point;
}

UnkVehicleColliMove_8033377C::UnkVehicleColliMove_8033377C(TVehicleBase *vehicle) : m_vehicle(vehicle) {
    fn_8040CE60(&m_velocity);
    fn_800091D0(&m_normal, &Vec3f(0.0f, 1.0f, 0.0f));
    m_trackGround = 0;
}

UnkVehicleColliMove_8033377C::~UnkVehicleColliMove_8033377C() {}

void UnkVehicleColliMove_8033377C::TickGround(float dt) {
    fn_80344528(&m_ground, dt);
}

void UnkVehicleColliMove_8033377C::SetTrackGround(u8 track) {
    m_trackGround = track;
}

bool UnkVehicleColliMove_8033377C::Move(Vec3f *position, Vec3f *velocity, bool ground,
                                        UnkColliList_80095314 *ignore) {
    UnkColliMoveContact_803334A4 contact;
    Vec3f previous;
    CopyVector(previous, *position);
    bool onGround = Sweep(&m_normal, m_vehicle, position, velocity, m_trackGround ? &m_ground : 0, &contact,
                          ignore, 8);
    fn_8006127C(&m_flags.m_bits, 2);
    if (ground) {
        if (onGround) {
            if (!fn_80014E34(&m_flags.m_bits, 0)) {
                fn_80014E1C(&m_flags.m_bits, 2);
            }
            fn_80014E1C(&m_flags.m_bits, 0);
            fn_801B61B0(m_vehicle, &contact);
        } else {
            fn_8006127C(&m_flags.m_bits, 0);
            fn_801B6184(m_vehicle);
        }
        fn_8006127C(&m_flags.m_bits, 1);
        UnkLine_80020A20 line;
        if (fn_801BFB70(fn_80020A20(&line, &previous, position))) {
            fn_80014E1C(&m_flags.m_bits, 1);
        }
    }
    fn_800091D0(position, reinterpret_cast<const Vec3f *>(&Settle(*position, Vec3f(0.0f, 1.0f, 0.0f), s_radius)));
    return onGround;
}

void UnkVehicleColliMove_8033377C::ClearOnGround() {
    fn_8006127C(&m_flags.m_bits, 0);
}

bool UnkVehicleColliMove_8033377C::IsLanding() {
    return fn_80014E34(&m_flags.m_bits, 2);
}

bool UnkVehicleColliMove_8033377C::IsOnGround() {
    return fn_80014E34(&m_flags.m_bits, 0);
}

bool UnkVehicleColliMove_8033377C::IsLineDrawn() {
    return fn_80014E34(&m_flags.m_bits, 1);
}

UnkColliMoveContact_803334A4::UnkColliMoveContact_803334A4() : m_isCollider(0) {
    m_object = 0;
}

UnkColliMoveContact_803334A4::~UnkColliMoveContact_803334A4() {}

bool UnkColliMoveContact_803334A4::IsValid() const {
    if (m_isCollider && m_collider.expired()) {
        return false;
    }
    return !m_chara.expired();
}

void UnkColliMoveContact_803334A4::SetCharInfo(const boost::weak_ptr<CharInfo> &charInfo) {
    m_chara = charInfo;
    m_collider.reset();
    m_object = 0;
    m_isCollider = 0;
}

void UnkColliMoveContact_803334A4::Set(const boost::weak_ptr<CharInfo> &charInfo,
                                       const boost::weak_ptr<CharaColliBase> &collider,
                                       SonicteamUSA::System::Range::RangeBase *object) {
    m_chara = charInfo;
    m_collider = collider;
    m_object = object;
    m_isCollider = 1;
}

void UnkColliMoveContact_803334A4::Reset() {
    m_chara.reset();
    m_object = 0;
    m_isCollider = 1;
}

/* Whether two contacts are the same (name inferred). */
bool operator==(const UnkColliMoveContact_803334A4 &a, const UnkColliMoveContact_803334A4 &b) {
    if (a.m_chara.lock() != b.m_chara.lock()) {
        return false;
    }
    if (a.m_isCollider != b.m_isCollider) {
        return false;
    }
    if (a.m_isCollider) {
        if (a.m_collider.lock() != b.m_collider.lock()) {
            return false;
        }
        if (a.m_object != b.m_object) {
            return false;
        }
    }
    return true;
}

bool operator!=(const UnkColliMoveContact_803334A4 &a, const UnkColliMoveContact_803334A4 &b) {
    return !(a == b);
}

/* Takes the placement of what contact stands on (name inferred). */
extern "C" void fn_80333098(UnkColliMovePlacement_80333098 *placement, const UnkColliMoveContact_803334A4 *contact) {
    if (contact->m_isCollider) {
        if (!contact->m_collider.expired()) {
            fn_80028CA4(contact->m_object);
            AssignVector(placement->m_position, contact->m_object->m_position);
            placement->m_rotation = contact->m_object->GetRotation();
            placement->m_kind = fn_80028ECC(contact->m_object);
        }
    } else if (!contact->m_chara.expired()) {
        boost::shared_ptr<CharInfo> charInfo = contact->m_chara.lock();
        fn_800091D0(&placement->m_position, &charInfo.get()->m_position);
        placement->m_rotation = charInfo->m_rotation;
        placement->m_kind = charInfo.get()->field_0x30;
    }
}
