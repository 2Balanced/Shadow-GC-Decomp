/* A sphere's move through the collision world (no RTTI; the file and every name here are
 * inferred). fn_8026EE9C moves a sphere from where it was towards where it is now in up to five
 * steps, pushing it out of what it touches and sliding the rest of the move, and the velocity,
 * along the surfaces (see ElecSecurityCode.cpp, its caller). Definitions are in reverse address
 * order (deferred inlining emits functions last-defined first). */
#include <dolphin/types.h>

/* The transitional aliases of Game/MathTypes.h (wave 44), repeated because this unit declares the
 * vector class's functions for itself: symbols.txt names them as members of Vector3. */
#define fn_800091EC __ct__7Vector3FRC7Vector3
#define fn_800091D0 __as__7Vector3FRC7Vector3
#define fn_800091A4 __ml__FRC7Vector3f

struct UnkSweepVector_8026EF38;

extern "C" {
/* The vector copy constructor and assignment the game keeps out of line (see MathTypes.h). */
UnkSweepVector_8026EF38 *fn_800091EC(UnkSweepVector_8026EF38 *out, const UnkSweepVector_8026EF38 *from);
UnkSweepVector_8026EF38 *fn_800091D0(UnkSweepVector_8026EF38 *out, const UnkSweepVector_8026EF38 *from);
}

/* A three-float vector (UnkSweepVector_8026EF38 in MathTypes.h, whose declarations of the vector routines take
 * their result by pointer) whose copy constructor and assignment are the out-of-line ones. */
struct UnkSweepVector_8026EF38 {
    float x;
    float y;
    float z;
};

/* A node of the sweep's hits: the world object it hit at 0x14 (see VehicleColliMove.cpp). */
struct UnkColliContactNode_800587A0 {
    /* 0x00 */ u8 field_0x0[0x14];
    /* 0x14 */ u8 *m_object;
};

/* An iterator over the hits (layout from fn_8001EDFC; see BlockChange.cpp). */
struct UnkColliContactIter_8001EDFC {
    struct Unset {};

    UnkColliContactIter_8001EDFC() : m_node(0) {}
    UnkColliContactIter_8001EDFC(Unset) {}

    UnkColliContactNode_800587A0 *m_node;
};

/* The hits of a sweep (see MeteorsHolder.cpp): their number at 0x4. */
namespace SonicteamUSA {
namespace System {
namespace Collision {
struct CollisionResultList {
    /* 0x0 */ u32 field_0x0;
    /* 0x4 */ s32 m_count;
};
} // namespace Collision
} // namespace System
} // namespace SonicteamUSA

using SonicteamUSA::System::Collision::CollisionResultList;

/* What the sweep passes its filter for each candidate hit (see ElecSecurityCode.cpp). */
struct UnkSweepHit_8026EE9C;
typedef bool (*UnkSweepFilter_8026EE9C)(UnkSweepHit_8026EE9C *hit);

/* A sphere: centre and radius (see VehicleColliMove.cpp). */
struct UnkSphere_80021C04 {
    /* 0x00 */ UnkSweepVector_8026EF38 center;
    /* 0x0C */ float radius;
};

extern "C" {
/* The collision world, a sphere, and the sweep of a sphere along a velocity (see
 * VehicleColliMove.cpp). */
void *fn_80020D40(void);
void fn_80021C04(UnkSphere_80021C04 *sphere, const UnkSweepVector_8026EF38 *center, float radius);
CollisionResultList *fn_80021934(void *world, const UnkSphere_80021C04 *sphere,
                                 const UnkSweepVector_8026EF38 *velocity, int arg3, int arg4,
                                 CollisionResultList *previous, UnkSweepFilter_8026EE9C filter,
                                 void *user, int arg8);
void fn_80026FB4(CollisionResultList *hits, int arg1);
UnkColliContactNode_800587A0 *fn_8001EE04(CollisionResultList *hits);
UnkColliContactNode_800587A0 *fn_8001EDEC(CollisionResultList *hits);
void fn_8001EDFC(UnkColliContactIter_8001EDFC *it, UnkColliContactNode_800587A0 *node);
UnkColliContactIter_8001EDFC fn_80027374(UnkColliContactIter_8001EDFC *it, int);
/* A world object's normal and kind (see VehicleColliMove.cpp), and a plane's distance (behaviour
 * inferred). */
const UnkSweepVector_8026EF38 *fn_800266D4(void *object);
int fn_80099080(void *object);
float fn_8001E9E8(void *plane);
/* Vector routines (behaviour inferred from their bodies). */
void fn_8040CD74(UnkSweepVector_8026EF38 *out, const UnkSweepVector_8026EF38 *a, const UnkSweepVector_8026EF38 *b); /* a - b */
void fn_8040CDD0(UnkSweepVector_8026EF38 *out, const UnkSweepVector_8026EF38 *a, const UnkSweepVector_8026EF38 *b); /* a + b */
void fn_800091A4(UnkSweepVector_8026EF38 *out, const UnkSweepVector_8026EF38 *v, float scale);         /* v * scale */
void fn_8040CFF8(UnkSweepVector_8026EF38 *v, const UnkSweepVector_8026EF38 *value); /* += */
void fn_8040CE04(UnkSweepVector_8026EF38 *v, const UnkSweepVector_8026EF38 *value);       /* -= */
void fn_8040CE38(UnkSweepVector_8026EF38 *v, float scale);              /* *= */
float fn_8040CF90(const UnkSweepVector_8026EF38 *a, const UnkSweepVector_8026EF38 *b);    /* a . b */
s32 fn_8026F0B4(CollisionResultList *hits);
}

/* A zero vector (see MathTypes.h). */
extern const UnkSweepVector_8026EF38 lbl_805E07A0;

static void fn_8026F0BC(UnkSweepVector_8026EF38 *result, UnkSweepVector_8026EF38 *velocity, UnkSweepVector_8026EF38 *move,
                  CollisionResultList *hits, bool *hit);
static void fn_8026EF38(UnkSweepVector_8026EF38 *result, CollisionResultList *hits);

/* Moves position by move in up to five steps (see fn_8026EE9C); position and move receive where
 * it ended and how far it went. */
static bool fn_8026F204(UnkSweepVector_8026EF38 *velocity, UnkSweepVector_8026EF38 *position, UnkSweepVector_8026EF38 *move,
                  UnkSweepFilter_8026EE9C filter, void *user, float radius) {
    bool hit = false;
    void *world = fn_80020D40();
    UnkSphere_80021C04 sphere;
    CollisionResultList *hits = 0;
    fn_80021C04(&sphere, position, radius);
    UnkSweepVector_8026EF38 start;
    fn_800091EC(&start, position);
    UnkSweepVector_8026EF38 current;
    fn_800091EC(&current, position);
    UnkSweepVector_8026EF38 previous;
    fn_800091EC(&previous, &current);
    UnkSweepVector_8026EF38 rest;
    fn_800091EC(&rest, move);
    UnkSweepVector_8026EF38 saved;
    fn_800091EC(&saved, &rest);
    CollisionResultList *last;
    for (int i = 0; i < 5; i++) {
        fn_800091D0(&saved, &rest);
        UnkSweepVector_8026EF38 step;
        fn_800091EC(&step, &rest);
        UnkSweepVector_8026EF38 push;
        UnkSweepVector_8026EF38 arg;
        UnkSweepVector_8026EF38 out;
        UnkSweepVector_8026EF38 left;
        UnkSweepVector_8026EF38 done;
        UnkSweepVector_8026EF38 slid;
        fn_800091D0(&previous, &current);
        fn_800091D0(&sphere.center, &current);
        last = hits;
        hits = fn_80021934(world, &sphere, &step, 3, 5, last, filter, user, 1);
        if (last != 0) {
            fn_80026FB4(last, 1);
        }
        fn_8040CFF8(&current, &step);
        if (hits != 0) {
            fn_8026EF38(&out, hits);
            fn_800091EC(&push, &out);
            fn_8040CFF8(&current, &push);
        }
        if (hits == 0) {
            break;
        }
        fn_8040CD74(&done, &current, &previous);
        fn_8040CD74(&left, &rest, &done);
        fn_800091EC(&arg, &left);
        fn_8026F0BC(&slid, velocity, &arg, hits, &hit);
        fn_800091D0(&rest, &slid);
        if (rest.x * rest.x + rest.y * rest.y + rest.z * rest.z < 0.0001f) {
            fn_800091D0(&rest, &saved);
            break;
        }
    }
    UnkSweepVector_8026EF38 moved;
    fn_8040CD74(&moved, &current, &start);
    fn_800091D0(move, &moved);
    fn_800091D0(position, &current);
    if (hits != 0) {
        fn_80026FB4(hits, 1);
    }
    return hit;
}

/* Slides move along every surface it was hit by, and velocity with it. */
static void fn_8026F0BC(UnkSweepVector_8026EF38 *result, UnkSweepVector_8026EF38 *velocity, UnkSweepVector_8026EF38 *move, CollisionResultList *hits,
                  bool *hit) {
    UnkSweepVector_8026EF38 out;
    fn_800091EC(&out, move);
    UnkColliContactIter_8001EDFC it;
    {
        UnkColliContactIter_8001EDFC first((UnkColliContactIter_8001EDFC::Unset()));
        fn_8001EDFC(&first, fn_8001EE04(hits));
        it = first;
    }
    for (; it.m_node != fn_8001EDEC(hits); fn_80027374(&it, 0)) {
        UnkSweepVector_8026EF38 normal;
        fn_800091EC(&normal, fn_800266D4(it.m_node->m_object));
        float along = fn_8040CF90(&out, &normal);
        float speed = fn_8040CF90(velocity, &normal);
        if (!(along > 0.0f)) {
            *hit = true;
            UnkSweepVector_8026EF38 a;
            fn_800091A4(&a, &normal, along);
            fn_8040CE04(&out, &a);
            UnkSweepVector_8026EF38 b;
            fn_800091A4(&b, &normal, speed);
            fn_8040CE04(velocity, &b);
        }
    }
    fn_800091EC(result, &out);
}

extern "C" s32 fn_8026F0B4(CollisionResultList *hits) {
    return hits->m_count;
}

/* How far to push the sphere out of what it touches. */
// fn_8026EF38: push out
static void fn_8026EF38(UnkSweepVector_8026EF38 *result, CollisionResultList *hits) {
    if (hits == 0 || hits->m_count == 0) {
        fn_800091EC(result, &lbl_805E07A0);
        return;
    }
    UnkColliContactIter_8001EDFC it;
    UnkSweepVector_8026EF38 push;
    fn_800091EC(&push, &lbl_805E07A0);
    UnkSweepVector_8026EF38 depth;
    fn_800091EC(&depth, &lbl_805E07A0);
    {
        UnkColliContactIter_8001EDFC first((UnkColliContactIter_8001EDFC::Unset()));
        fn_8001EDFC(&first, fn_8001EE04(hits));
        it = first;
    }
    for (; it.m_node != fn_8001EDEC(hits); fn_80027374(&it, 0)) {
        u8 *object = it.m_node->m_object;
        u8 *plane = object + 0xC;
        UnkSweepVector_8026EF38 normal;
        fn_800091EC(&normal, fn_800266D4(object));
        if (fn_80099080(object) == 1 && *reinterpret_cast<float *>(plane + 0x10) < 0.0f) {
            UnkSweepVector_8026EF38 d;
            fn_800091A4(&d, &normal, -fn_8001E9E8(plane));
            fn_8040CFF8(&depth, &d);
        }
        UnkSweepVector_8026EF38 p;
        fn_800091A4(&p, &normal, 0.02f);
        fn_8040CFF8(&push, &p);
    }
    fn_8040CE38(&push, 1.0f / fn_8026F0B4(hits));
    fn_8040CDD0(result, &depth, &push);
}

/* Moves position from previous towards where it is now, stopping at the colliders filter accepts
 * (user is handed to the filter); returns whether it slid along anything. */
extern "C" bool fn_8026EE9C(UnkSweepVector_8026EF38 *position, const UnkSweepVector_8026EF38 *previous, UnkSweepVector_8026EF38 *velocity,
                            UnkSweepFilter_8026EE9C filter, void *user, float radius) {
    UnkSweepVector_8026EF38 from;
    fn_800091EC(&from, previous);
    UnkSweepVector_8026EF38 move;
    {
        UnkSweepVector_8026EF38 delta;
        fn_8040CD74(&delta, position, previous);
        fn_800091EC(&move, &delta);
    }
    bool hit = fn_8026F204(velocity, &from, &move, filter, user, radius);
    fn_800091D0(position, &from);
    return hit;
}
