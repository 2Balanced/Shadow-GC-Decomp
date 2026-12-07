/* The tests of a sphere moving against a triangle of the stage (class name unknown; the unit has
 * no data of its own but its constants): the sphere against the triangle (fn_800221A8, called by
 * Game/UnkCollisionQuery_80020D40.cpp while the sphere moves), against an edge (fn_80023B28) and
 * against a corner (fn_800245C8), the list of planes the tests skip (fn_80023AA0 to fn_80023AF0;
 * Game/UnkSphereTriangle_8002483C.cpp walks it too), a square root and the distance between two
 * points. Other units call these functions by their C names; names and meanings are inferred.
 * Definitions are in reverse address order (deferred inlining emits functions last-defined first).
 *
 * The moves the tests copy are RenderWare's plain RwV3d: a struct without constructors is copied
 * through integer registers, as the game does, where Vec3f is copied through float registers.
 *
 * Matching since wave 57 (agent G1, probes/Game_UnkSphereSweep_800221A8_W57G1*.py; 9 of 9
 * functions). The last two were register-only; tools/alloctrace.py, tools/autowant.py and
 * tools/colsim.py on the traced graphs showed what to renumber:
 * - fn_80023B28 (5 rows to 0): np and nn as results of the inline dot product DotV, np's statement
 *   first. Inline results are numbered above the declared locals and dd, so np is coloured before
 *   nn as the game has it (nn f28 / np f29 were swapped).
 * - fn_800221A8 (125 rows to 0): (1) the planes loop as fn_80024AC8 writes it (the plane and the
 *   end iterator as loop variables, the normal and the point read into locals inside the test):
 *   the loop's r3/r4 (112 rows). (2) The corner tests' squared lengths made edgeMove's first
 *   (the old two MoveLengthSq calls in one comparison were expanded right operand first): 76
 *   rows with the squared length as one expression, kept as NotLonger, see there, which also
 *   matches and numbers closer to the map (below). (3) Each corner's shift of the edge and
 *   of d as the edge's three components first, then d's, the game's store order (36). (4) k
 *   assigned inside o.x's product, so the product is made after n.x's load (30). (5) The else
 *   branch's ox/oy/oz as a Vec3f p: colsim gives the game's registers exactly when the three are
 *   numbered anywhere above that branch's common subexpressions (the loads of o and *move), z
 *   lowest, which is where and how a struct's fields are numbered (0).
 * @N numbers: from the sixth constant to the last the unit runs as the game's map does (284:
 * @1186 to @1470 for @1189 to @1473; LengthSq with two named squares, see there; before wave 57
 * 283, and 285 with DotV alone). Every number is 3 below the map's (@1181 for @1184; @1193 before
 * wave 57, 9 above): the rest lies before the first constant, in the headers or in fn_800221A8's
 * own temporaries. Measured in fn_800221A8 (all at 0 rows unless given): the planes loop as
 * fn_80024AC8's costs 4 numbers fewer than the old one; the Vec3f p 4 more than three floats (an
 * RwV3d p 3); the corner tests through two MoveLengthSq calls of one expression 1 per call (15
 * below the map), through NotLonger with six named squares 6 per call (kept), through it with
 * two sums 2, written out 0, through MoveLengthSq with three named squares 5 per call (the old
 * form, 112 rows); the contacts' test of the results loop through Above 2 per call (6 above;
 * fn_80024AC8 has it written out); the three range blocks as one inline function (their gotos
 * read like early returns) 64 fewer and 939 rows.
 *
 * History (rows of the two open functions): wave 41, a copy of the radius declared first: 208 to
 * 250 rows for fn_800221A8 (W41). Wave 42: the cross product of fn_80023B28 stored through an
 * inline RenderWare-style helper (CrossRw) keeps n in memory: 96 to 54 rows (W42). Wave 43: every
 * optimizer pragma alone and in pairs and threes: no gain (W43*). Wave 47 (agent g2, the first
 * colouring replay): the radius, 0.001f + radius and a hoisted constant of fn_800221A8 are
 * coloured after the corners' locals; the three corner blocks as one inline function are expanded
 * only under an inline_max_size pragma the original build would not have had (200 rows), so they
 * stay written out (W47g2, W47g2b). Waves 51, 53 and 55 (W51, W53G5, W55G1): fn_80023B28's seg
 * through locals, copies and second pointers keeps the loads value-numbered (54 rows). Wave 56
 * (agent G1, W56G1, W56G1b): CrossRw taking non-const pointers gives the game's reloads (44 rows),
 * then rr ahead of ss, t in its block and sq through DotV: 5 rows; fn_800221A8's saved contacts
 * and m as structs, hi declared ahead of lo and the planes' point read y, x, z: 208 to 125 rows. */
#include "Game/MathTypes.h"
#include "Game/RangeTriangle.h"
#include <dolphin/types.h>

/* ---- The planes the tests skip ---- */

/* A plane touched before (struct name unknown): a node of a list of them, a point on it and its
 * normal. */
struct UnkPlaneNode_80023AA0 {
    /* 0x00 */ UnkPlaneNode_80023AA0 *m_prev;
    /* 0x04 */ UnkPlaneNode_80023AA0 *m_next;
    /* 0x08 */ Vec3f m_point;
    /* 0x14 */ Vec3f m_normal;
};

/* The list of planes: its size and the node that ends it (its links at 0x4). */
struct UnkPlaneList_80023AA0 {
    /* 0x0 */ u32 m_size;
    /* 0x4 */ UnkPlaneNode_80023AA0 *m_last;
    /* 0x8 */ UnkPlaneNode_80023AA0 *m_first;
};

/* A position in the list of planes. */
struct UnkPlaneIter_80023AA0 {
    UnkPlaneIter_80023AA0() {}
    UnkPlaneIter_80023AA0(UnkPlaneNode_80023AA0 *node) : m_node(node) {}

    /* 0x0 */ UnkPlaneNode_80023AA0 *m_node;
};

typedef UnkPlaneNode_80023AA0 PlaneNode;
typedef UnkPlaneList_80023AA0 PlaneList;
typedef UnkPlaneIter_80023AA0 PlaneIter;

using SonicteamUSA::System::Range::RangeTriangle;

namespace SonicteamUSA {
namespace System {
namespace Collision {
/* What a query found (see Game/CollisionResult.cpp). */
class CollisionResult {
  public:
    /* 0x00 */ u8 field_0x0[0xC];
    /* 0x0C */ RangeTriangle *m_shape;
    /* 0x10 */ u32 field_0x10;
    /* 0x14 */ UnkColliHit_8002686C *m_hit;
};

class CollisionResultList;
} // namespace Collision
} // namespace System
} // namespace SonicteamUSA

using SonicteamUSA::System::Collision::CollisionResult;
using SonicteamUSA::System::Collision::CollisionResultList;

/* A position in a list of results. */
struct UnkResultIter_8001EDFC {
    UnkResultIter_8001EDFC() : m_node(0) {}

    /* 0x0 */ CollisionResult *m_node;
};

typedef UnkResultIter_8001EDFC ResultIter;

/* RenderWare's plain vector. */
struct RwV3d {
    float x;
    float y;
    float z;
};

extern "C" {
/* The square root (MSL's sqrtf), through its out-of-line wrapper and directly. */
float fn_8000FEE4(float x);
float fn_8000FF04(float x);
/* The roots of a * t^2 + b * t + c; false when there are none (behaviour inferred). */
bool fn_8003B7AC(float *t0, float *t1, float a, float b, float c);

PlaneNode *fn_80023AD4(PlaneList *list);
/* A list of results: its first and end result, a position's constructor (Game/
 * UnkCollisionQuery_80020D40.cpp) and it++ (Game/CollisionResult.cpp). */
CollisionResult *fn_8001EE04(CollisionResultList *list);
CollisionResult *fn_8001EDEC(CollisionResultList *list);
/* (It constructs the position in the room its first argument points to; declared here as returning
 * it, which passes the same arguments.) */
ResultIter fn_8001EDFC(CollisionResult *node);
ResultIter fn_80027374(ResultIter *it, int);
/* A contact's position and normal (Game/UnkCollisionQuery_80020D40.cpp, Game/CollisionResult.cpp). */
const Vec3f *fn_8001E9BC(UnkColliHit_8002686C *hit);
const Vec3f *fn_800266D4(UnkColliHit_8002686C *hit);
/* Where the lines a + s * b and t * d meet (Game/UnkSphereTriangle_8002483C.cpp). */
void fn_80024AA8(const Vec3f *a, const Vec3f *b, const Vec3f *c, const Vec3f *d, float *s, float *t);
/* One over the square root. */
float fn_80482394(float x);

PlaneIter fn_80023AF0(PlaneList *list);
PlaneIter fn_80023AA0(PlaneList *list);
PlaneIter fn_80023ADC(PlaneIter *it, int);
bool fn_80023B28(const Vec3f *p, RwV3d *move, const Vec3f *seg, Vec3f *point, float *distance, s32 *type,
                 s32 *index, float radius);
/* The length of a vector. */
float fn_80482300(const Vec3f *v);
/* Whether the segments from the origin to a and from b to b + c cross; nearest receives the crossing
 * (Game/UnkSphereTriangle_8002483C.cpp). */
bool fn_80025E2C(const Vec3f *a, const RwV3d *b, const Vec3f *c, Vec3f *nearest);

bool fn_800245C8(const Vec3f *point, RwV3d *move, float *distance, float radius);
float fn_80024570(const Vec3f *a, const Vec3f *b);
float fn_80024550(float x);
}


/* The squared length of a vector, summed without fusing (only dd in fn_80023B28 uses it). Two
 * named squares, not three: each local of an expanded inline costs one @N number, and with three
 * the unit's numbers from its sixth constant to its last run one past the game's (285 for 284). */
inline float LengthSq(const Vec3f &v) {
    float x = v.x * v.x;
    float y = v.y * v.y;
    return v.z * v.z + (x + y);
}

/* The absolute value, inline. */
inline float Abs(float x) {
    return x >= 0.0f ? x : -x;
}

/* How far v lies above the plane through p with normal n (times the normal's length). */
inline float Above(const Vec3f &v, const Vec3f &p, const Vec3f &n) {
    return n.x * (v.x - p.x) + n.y * (v.y - p.y) + n.z * (v.z - p.z);
}

/* Whether move a is no longer than move b, by their squared lengths summed without fusing (as
 * fn_80024570 sums its squares). One inline call: its statements square a, then b, the game's
 * order; two calls of a squared-length inline in one comparison are expanded right operand first. */
inline bool NotLonger(const RwV3d &a, const RwV3d &b) {
    float ax = a.x * a.x;
    float ay = a.y * a.y;
    float az = a.z * a.z;
    float bx = b.x * b.x;
    float by = b.y * b.y;
    float bz = b.z * b.z;
    return az + (ax + ay) <= bz + (bx + by);
}

/* ---- The tests ---- */

/* Whether a sphere of the given radius at the origin, moved by move, touches point (given relative
 * to the sphere's start): move is cut down to the contact, and distance receives the distance at
 * the contact (meanings inferred). */
extern "C" bool fn_800245C8(const Vec3f *point, RwV3d *move, float *distance, float radius) {
    int hits = 0;
    float pm = point->x * move->x + point->y * move->y + point->z * move->z;
    float mm = move->x * move->x + move->y * move->y + move->z * move->z;
    float pp = point->x * point->x + point->y * point->y + point->z * point->z;
    float radiusSq = radius * radius;
    if (pp <= 0.001f + radiusSq) {
        move->x = move->y = move->z = 0.0f;
        if (distance != 0) {
            *distance = fn_8000FEE4(pp);
        }
        return true;
    }
    if (pm >= 0.0f) {
        return false;
    }
    float t0;
    float t1;
    if (fn_8003B7AC(&t0, &t1, mm, 2.0f * pm, pp - radiusSq)) {
        if (0.0f <= t0 && t0 <= 1.0f) {
            hits = 1;
        }
        if (0.0f <= t1 && t1 <= 1.0f) {
            hits |= 2;
        }
        if (hits == 0) {
            return false;
        }
        if (distance != 0) {
            *distance = radius;
        }
        switch (hits) {
        case 1:
            move->x = move->x * t0;
            move->y = move->y * t0;
            move->z = move->z * t0;
            return true;
        case 2:
            move->x = move->x * t1;
            move->y = move->y * t1;
            move->z = move->z * t1;
            return true;
        case 3:
            move->x = move->x * (t0 < t1 ? t0 : t1);
            move->y = move->y * (t0 < t1 ? t0 : t1);
            move->z = move->z * (t0 < t1 ? t0 : t1);
            return true;
        }
    }
    return false;
}

/* The distance between two points. */
extern "C" float fn_80024570(const Vec3f *a, const Vec3f *b) {
    float x = (a->x - b->x) * (a->x - b->x);
    float y = (a->y - b->y) * (a->y - b->y);
    float z = (a->z - b->z) * (a->z - b->z);
    return fn_8000FEE4(z + (x + y));
}

/* The square root. */
extern "C" float fn_80024550(float x) {
    return fn_8000FF04(x);
}

/* The cross product a x b of RenderWare vectors, stored to out (as RenderWare's RwV3dCrossProduct
 * does; name inferred). */
inline void CrossRw(RwV3d *out, RwV3d *a, RwV3d *b) {
    out->x = a->y * b->z - a->z * b->y;
    out->y = a->z * b->x - a->x * b->z;
    out->z = a->x * b->y - a->y * b->x;
}

/* The dot product a . b. */
inline float DotV(const Vec3f &a, const Vec3f &b) {
    return a.x * b.x + a.y * b.y + a.z * b.z;
}

/* Whether a sphere of the given radius at the origin, moved by move, touches the segment from p to
 * p + seg (p given relative to the sphere's start): move is cut down to the contact; point, distance,
 * type and index describe it (meanings inferred). */
extern "C" bool fn_80023B28(const Vec3f *p, RwV3d *move, const Vec3f *seg, Vec3f *point, float *distance, s32 *type,
                            s32 *index, float radius) {
    Vec3f n;
    Vec3f q;
    Vec3f nearest;
    Vec3f d;
    Vec3f end;
    Vec3f c;
    Vec3f r;
    Vec3f at;
    Vec3f end2;
    float startDistance;
    float endDistance;
    float distance0;
    float distance1;
    bool flag = false;

    float rr;
    float ss = seg->x * seg->x + seg->y * seg->y + seg->z * seg->z;
    if (ss < 0.001f) {
        if (fn_800245C8(p, move, distance, radius)) {
            if (point != 0) {
                point->x = point->y = point->z = 0.0f;
            }
            if (type != 0) {
                *type = 2;
            }
            if (index != 0) {
                *index = 1;
            }
            return true;
        }
        return false;
    }
    rr = radius * radius;
    CrossRw((RwV3d *)&n, (RwV3d *)seg, move);
    float np = DotV(n, *p);
    float nn = DotV(n, n);
    if (nn < 0.001f) {
        float t = (seg->x * p->x + seg->y * p->y + seg->z * p->z) / ss;
        float ox = seg->x * t;
        float oy = seg->y * t;
        float oz = seg->z * t;
        d.x = p->x - ox;
        d.y = p->y - oy;
        d.z = p->z - oz;
        float dd = LengthSq(d);
        if (dd > rr) {
            return false;
        }
        if (0.0f <= t && t <= 1.0f) {
            move->x = move->y = move->z = 0.0f;
            if (dd < 0.001f) {
                if (point != 0) {
                    point->x = p->x;
                    point->y = p->y;
                    point->z = p->z;
                }
                if (distance != 0) {
                    *distance = 0.0f;
                }
                if (type != 0) {
                    *type = 4;
                }
                if (index != 0) {
                    *index = 1;
                }
            } else {
                if (point != 0) {
                    point->x = p->x - d.x;
                    point->y = p->y - d.y;
                    point->z = p->z - d.z;
                }
                if (distance != 0) {
                    *distance = fn_80482300(&d);
                }
                if (type != 0) {
                    *type = 1;
                }
            }
            return true;
        }
        if (t < 0.0f) {
            if (fn_800245C8(p, move, &startDistance, radius)) {
                if (type != 0) {
                    if (startDistance < 0.001f) {
                        *type = 4;
                    } else {
                        *type = 2;
                    }
                }
                if (distance != 0) {
                    *distance = startDistance;
                }
                if (point != 0) {
                    point->x = point->y = point->z = 0.0f;
                }
                if (index != 0) {
                    *index = 1;
                }
                return true;
            }
            return false;
        } else if (t > 0.0f) {
            end.x = p->x - seg->x;
            end.y = p->y - seg->y;
            end.z = p->z - seg->z;
            if (fn_800245C8(&end, move, &endDistance, radius)) {
                if (type != 0) {
                    if (endDistance < 0.001f) {
                        *type = 4;
                    } else {
                        *type = 2;
                    }
                }
                if (distance != 0) {
                    *distance = endDistance;
                }
                if (point != 0) {
                    *point = *seg;
                }
                if (index != 0) {
                    *index = 0;
                }
                return true;
            }
            return false;
        }
    }

    float f = np / nn;
    float h = np * f;
    if (h > rr) {
        return false;
    }
    q.x = p->x - n.x * f;
    q.y = p->y - n.y * f;
    q.z = p->z - n.z * f;
    if (h == rr) {
        if (fn_80025E2C(&q, move, seg, &nearest)) {
            if (point != 0) {
                point->x = nearest.x;
                point->y = nearest.y;
                point->z = nearest.z;
            }
            if (distance != 0) {
                *distance = fn_80024570(p, &nearest);
            }
            if (type != 0) {
                *type = 1;
            }
            return true;
        }
        return false;
    }
    float rem = rr - h;
    float sq = DotV(*seg, q);
    float u = sq / ss;
    c.x = seg->x * u;
    c.y = seg->y * u;
    c.z = seg->z * u;
    float wx = c.x - q.x;
    float wy = c.y - q.y;
    float wz = c.z - q.z;
    float ww = wx * wx + wy * wy + wz * wz;
    if (sq <= 0.0f) {
        if (q.x * q.x + q.y * q.y + q.z * q.z <= 0.001f + rem) {
            if (point != 0) {
                point->x = point->y = point->z = 0.0f;
            }
            float length = fn_80482300(p);
            if (distance != 0) {
                *distance = length;
            }
            if (type != 0) {
                if (length < 0.001f) {
                    *type = 4;
                } else {
                    *type = 2;
                }
            }
            if (index != 0) {
                *index = 1;
            }
            move->x = move->y = move->z = 0.0f;
            return true;
        }
        if (q.x * move->x + q.y * move->y + q.z * move->z > 0.0f) {
            return false;
        }
    } else if (u >= 1.0f) {
        float ex = seg->x - q.x;
        float ey = seg->y - q.y;
        float ez = seg->z - q.z;
        if (ex * ex + ey * ey + ez * ez <= 0.001f + rem) {
            if (point != 0) {
                point->x = seg->x;
                point->y = seg->y;
                point->z = seg->z;
            }
            float length = fn_80024570(p, seg);
            if (distance != 0) {
                *distance = length;
            }
            if (type != 0) {
                if (length < 0.001f) {
                    *type = 4;
                } else {
                    *type = 2;
                }
            }
            if (index != 0) {
                *index = 0;
            }
            move->x = move->y = move->z = 0.0f;
            return true;
        }
        if (ex * move->x + ey * move->y + ez * move->z < 0.0f) {
            return false;
        }
    } else {
        if (0.001f + rem >= ww) {
            if (point != 0) {
                point->x = c.x;
                point->y = c.y;
                point->z = c.z;
            }
            float length = fn_80024570(p, &c);
            if (distance != 0) {
                *distance = length;
            }
            if (type != 0) {
                if (length < 0.001f) {
                    *type = 4;
                } else {
                    *type = 1;
                }
            }
            move->x = move->y = move->z = 0.0f;
            return true;
        }
        if (wx * move->x + wy * move->y + wz * move->z < 0.0f) {
            return false;
        }
    }
    if (rem >= ww) {
        flag = true;
    }
    float scale = fn_80024550(rem / ww);
    wx *= scale;
    wy *= scale;
    wz *= scale;
    r.x = q.x + wx;
    r.y = q.y + wy;
    r.z = q.z + wz;
    if (!flag && fn_80025E2C(&r, move, seg, &nearest)) {
        if (point != 0) {
            point->x = nearest.x;
            point->y = nearest.y;
            point->z = nearest.z;
        }
        move->x = nearest.x - r.x;
        move->y = nearest.y - r.y;
        move->z = nearest.z - r.z;
        if (distance != 0) {
            at.x = p->x + move->x;
            at.y = p->y + move->y;
            at.z = p->z + move->z;
            *distance = fn_80024570(&at, &nearest);
        }
        if (type != 0) {
            *type = 1;
        }
        return true;
    }
    RwV3d move0 = *move;
    RwV3d move1 = *move;
    flag = fn_800245C8(p, &move0, &distance0, radius);
    end2.x = p->x - seg->x;
    end2.y = p->y - seg->y;
    end2.z = p->z - seg->z;
    bool hit = fn_800245C8(&end2, &move1, &distance1, radius);
    if (flag && hit) {
        if (distance0 < distance1) {
            hit = false;
        } else {
            flag = false;
        }
    }
    if (flag) {
        move->x = move0.x;
        move->y = move0.y;
        move->z = move0.z;
        if (point != 0) {
            point->x = point->y = point->z = 0.0f;
        }
        if (distance != 0) {
            *distance = distance0;
        }
        if (type != 0) {
            *type = 2;
        }
        if (index != 0) {
            *index = 1;
        }
        return true;
    }
    if (hit) {
        move->x = move1.x;
        move->y = move1.y;
        move->z = move1.z;
        if (point != 0) {
            *point = *seg;
        }
        if (distance != 0) {
            *distance = distance1;
        }
        if (type != 0) {
            *type = 2;
        }
        if (index != 0) {
            *index = 0;
        }
        return true;
    }
    return false;
}

/* The list of planes: its first position, it++, the node that ends it and its end position. */
extern "C" PlaneIter fn_80023AF0(PlaneList *list) {
    return PlaneIter(fn_80023AD4(list)->m_next);
}

extern "C" PlaneIter fn_80023ADC(PlaneIter *it, int) {
    PlaneIter old(it->m_node);
    it->m_node = it->m_node->m_next;
    return old;
}

extern "C" PlaneNode *fn_80023AD4(PlaneList *list) {
    return reinterpret_cast<PlaneNode *>(&list->m_last);
}

extern "C" PlaneIter fn_80023AA0(PlaneList *list) {
    return PlaneIter(fn_80023AD4(list));
}

/* ---- The sphere against a triangle ---- */

/* Whether a sphere of the given radius at center, moved by move, touches the triangle v: move is
 * cut down to the contact; point, distance, type (0: the face, 1: an edge, 2: a corner) and index
 * (which edge or corner) describe it. A triangle that lies behind one of the planes, or behind the
 * triangles (or, with contacts, the contacts) of results, is skipped; so is one the sphere moves
 * away from (meanings inferred). */
extern "C" bool fn_800221A8(const Vec3f *center, RwV3d *move, const Vec3f **v, Vec3f *point, float *distance,
                            s32 *type, s32 *index, PlaneList *planes, CollisionResultList *results, bool contacts,
                            float radius) {
    Vec3f d;
    Vec3f e1;
    Vec3f e2;
    Vec3f o;
    Vec3f q2;
    Vec3f n;
    Vec3f q;
    float s;
    float t;
    RwV3d m; /* the move cut down to the face contact */
    Vec3f p; /* o cut down to the radius (a struct: its fields are numbered above the else
              * branch's common subexpressions, which gives the game's registers; three float
              * locals are numbered below them) */

    {
        float hi;
        float lo = center->y - (0.001f + radius);
        hi = center->y + (0.001f + radius);
        bool below = false;
        bool down = move->y < 0.0f;
        if (down) {
            lo += move->y;
        }
        if (!down) {
            hi += move->y;
        }
        if (v[0]->y < lo) {
            below = true;
        } else if (v[0]->y <= hi) {
            goto insideY;
        }
        if (v[1]->y < lo) {
            if (!below) {
                goto insideY;
            }
        } else if (v[1]->y > hi) {
            if (below) {
                goto insideY;
            }
        } else {
            goto insideY;
        }
        if (v[2]->y < lo) {
            if (!below) {
                goto insideY;
            }
            return false;
        } else if (v[2]->y > hi) {
            if (below) {
                goto insideY;
            }
            return false;
        } else {
            goto insideY;
        }
    }
insideY:
    {
        float hi;
        float lo = center->x - (0.001f + radius);
        hi = center->x + (0.001f + radius);
        bool below = false;
        bool down = move->x < 0.0f;
        if (down) {
            lo += move->x;
        }
        if (!down) {
            hi += move->x;
        }
        if (v[0]->x < lo) {
            below = true;
        } else if (v[0]->x <= hi) {
            goto insideX;
        }
        if (v[1]->x < lo) {
            if (!below) {
                goto insideX;
            }
        } else if (v[1]->x > hi) {
            if (below) {
                goto insideX;
            }
        } else {
            goto insideX;
        }
        if (v[2]->x < lo) {
            if (!below) {
                goto insideX;
            }
            return false;
        } else if (v[2]->x > hi) {
            if (below) {
                goto insideX;
            }
            return false;
        } else {
            goto insideX;
        }
    }
insideX:
    {
        float hi;
        float lo = center->z - (0.001f + radius);
        hi = center->z + (0.001f + radius);
        bool below = false;
        bool down = move->z < 0.0f;
        if (down) {
            lo += move->z;
        }
        if (!down) {
            hi += move->z;
        }
        if (v[0]->z < lo) {
            below = true;
        } else if (v[0]->z <= hi) {
            goto insideZ;
        }
        if (v[1]->z < lo) {
            if (!below) {
                goto insideZ;
            }
        } else if (v[1]->z > hi) {
            if (below) {
                goto insideZ;
            }
        } else {
            goto insideZ;
        }
        if (v[2]->z < lo) {
            if (!below) {
                goto insideZ;
            }
            return false;
        } else if (v[2]->z > hi) {
            if (below) {
                goto insideZ;
            }
            return false;
        } else {
            goto insideZ;
        }
    }
insideZ:

    e1.x = v[1]->x - v[0]->x;
    e1.y = v[1]->y - v[0]->y;
    e1.z = v[1]->z - v[0]->z;
    e2.x = v[2]->x - v[0]->x;
    e2.y = v[2]->y - v[0]->y;
    e2.z = v[2]->z - v[0]->z;
    n.z = e1.x * e2.y - e1.y * e2.x;
    n.x = e1.y * e2.z - e1.z * e2.y;
    n.y = e1.z * e2.x - e1.x * e2.z;

    if (planes != 0) {
        /* Written as fn_80024AC8 (Game/UnkSphereTriangle_8002483C.cpp) writes the same loop. */
        PlaneIter it;
        PlaneNode *plane;
        PlaneIter end;
        for (it = fn_80023AF0(planes); (plane = it.m_node) != (end = fn_80023AA0(planes)).m_node; fn_80023ADC(&it, 0)) {
            float ny;
            float nx;
            float nz;
            float py;
            float px;
            float pz;
            if ((nx = plane->m_normal.x) * (v[0]->x - (px = plane->m_point.x)) + (ny = plane->m_normal.y) * (v[0]->y - (py = plane->m_point.y)) +
                        (nz = plane->m_normal.z) * (v[0]->z - (pz = plane->m_point.z)) < 0.0001f &&
                nx * (v[1]->x - px) + ny * (v[1]->y - py) + nz * (v[1]->z - pz) < 0.0001f &&
                nx * (v[2]->x - px) + ny * (v[2]->y - py) + nz * (v[2]->z - pz) < 0.0001f) {
                return false;
            }
        }
    } else if (results != 0) {
        ResultIter it;
        for (it = fn_8001EDFC(fn_8001EE04(results)); it.m_node != fn_8001EDEC(results); fn_80027374(&it, 0)) {
            RangeTriangle *shape = it.m_node->m_shape;
            if (shape->m_priority == -1) {
                if (it.m_node->m_hit != 0) {
                    const Vec3f *p = fn_8001E9BC(it.m_node->m_hit);
                    if (Above(*v[0], *p, *shape->fn_80035E2C()) < 0.0001f && Above(*v[1], *p, *shape->fn_80035E2C()) < 0.0001f &&
                        Above(*v[2], *p, *shape->fn_80035E2C()) < 0.0001f) {
                        return false;
                    }
                }
            } else if (contacts) {
                UnkColliHit_8002686C *hit = it.m_node->m_hit;
                if (hit != 0) {
                    const Vec3f *p = fn_8001E9BC(hit);
                    const Vec3f *pn = fn_800266D4(hit);
                    if (pn->x * (v[0]->x - p->x) + pn->y * (v[0]->y - p->y) + pn->z * (v[0]->z - p->z) < 0.0001f &&
                        pn->x * (v[1]->x - p->x) + pn->y * (v[1]->y - p->y) + pn->z * (v[1]->z - p->z) < 0.0001f &&
                        pn->x * (v[2]->x - p->x) + pn->y * (v[2]->y - p->y) + pn->z * (v[2]->z - p->z) < 0.0001f) {
                        return false;
                    }
                }
            }
        }
    }

    if (move->x * n.x + move->y * n.y + move->z * n.z >= -0.0001f) {
        return false;
    }
    float nn = n.x * n.x + n.y * n.y + n.z * n.z;
    d.x = center->x - v[0]->x;
    d.y = center->y - v[0]->y;
    d.z = center->z - v[0]->z;
    float scale = d.x * n.x + d.y * n.y + d.z * n.z;
    float inv = fn_80482394(nn);
    float h = scale * inv;
    if (h <= -radius) {
        return false;
    }
    /* k is assigned inside o.x's product (equal to `float k = -(inv * h);` before it): the game
     * loads n.x before it multiplies inv by h, and only this order numbers the product after the
     * load and gives the game's f2/f3/f5 for the product, n.x and k. As a statement of its own k
     * takes f3; written out three times it is a common subexpression, coloured before h. */
    float k;
    o.x = n.x * (k = -(inv * h));
    o.y = n.y * k;
    o.z = n.z * k;
    float a = Abs(h);
    if (a <= 0.001f + radius) {
        q.x = d.x + o.x;
        q.y = d.y + o.y;
        q.z = d.z + o.z;
        fn_80024AA8(&e1, &e2, &q, &n, &s, &t);
        if (s >= 0.0f && t >= 0.0f && s + t <= 1.0f) {
            if (point != 0) {
                point->x = v[0]->x + q.x;
                point->y = v[0]->y + q.y;
                point->z = v[0]->z + q.z;
            }
            if (distance != 0) {
                *distance = fn_80482300(&o);
            }
            if (type != 0) {
                *type = 0;
            }
            if (index != 0) {
                *index = 0;
            }
            move->x = move->y = move->z = 0.0f;
            return true;
        }
    } else {
        if (a < 0.001f) {
            return false;
        }
        float f = (a - radius) / a;
        p.x = o.x * f;
        p.y = o.y * f;
        p.z = o.z * f;
        float dm = p.x * move->x + p.y * move->y + p.z * move->z;
        float oo = p.x * p.x + p.y * p.y + p.z * p.z;
        if (oo >= 1.0001f * dm) {
            return false;
        }
        scale = oo / dm;
        m.x = move->x * scale;
        m.y = move->y * scale;
        m.z = move->z * scale;
        q2.x = d.x + m.x + (o.x - p.x);
        q2.y = d.y + m.y + (o.y - p.y);
        q2.z = d.z + m.z + (o.z - p.z);
        fn_80024AA8(&e1, &e2, &q2, &n, &s, &t);
        if (s >= 0.0f && t >= 0.0f && s + t <= 1.0f) {
            if (point != 0) {
                point->x = v[0]->x + q2.x;
                point->y = v[0]->y + q2.y;
                point->z = v[0]->z + q2.z;
            }
            if (distance != 0) {
                *distance = radius;
            }
            if (scale < 1.0f) {
                move->x = m.x;
                move->y = m.y;
                move->z = m.z;
            }
            if (type != 0) {
                *type = 0;
            }
            if (index != 0) {
                *index = 0;
            }
            return true;
        }
    }

    if (s < 0.0f) {
        if (t < 0.0f) {
            /* The corner v[0]: its two edges. */
            RwV3d edgeMove = *move;
            float edgeDistance;
            float edgeDistance2;
            Vec3f saved; /* the first edge's contact */
            s32 savedType;
            bool hit = fn_80023B28(&d, &edgeMove, &e1, point, &edgeDistance, type, 0, radius);
            if (hit == true) {
                if (index != 0) {
                    *index = 0;
                }
                if (edgeDistance < radius - 0.001f) {
                    if (point != 0) {
                        point->x += v[0]->x;
                        point->y += v[0]->y;
                        point->z += v[0]->z;
                    }
                    if (distance != 0) {
                        *distance = edgeDistance;
                    }
                    move->x = edgeMove.x;
                    move->y = edgeMove.y;
                    move->z = edgeMove.z;
                    return true;
                }
                if (point != 0) {
                    saved.x = point->x;
                    saved.y = point->y;
                    saved.z = point->z;
                }
                if (type != 0) {
                    savedType = *type;
                }
            }
            bool hit2 = fn_80023B28(&d, move, &e2, point, &edgeDistance2, type, 0, radius);
            if ((hit2 && edgeDistance2 < radius - 0.001f) || (!hit && hit2)) {
                if (point != 0) {
                    point->x += v[0]->x;
                    point->y += v[0]->y;
                    point->z += v[0]->z;
                }
                if (distance != 0) {
                    *distance = edgeDistance2;
                }
                if (index != 0) {
                    *index = 1;
                }
                return true;
            }
            if (!hit && !hit2) {
                return false;
            }
            if (hit && !hit2) {
                if (point != 0) {
                    point->x += v[0]->x;
                    point->y += v[0]->y;
                    point->z += v[0]->z;
                }
                if (distance != 0) {
                    *distance = edgeDistance;
                }
                move->x = edgeMove.x;
                move->y = edgeMove.y;
                move->z = edgeMove.z;
                return true;
            }
            if (NotLonger(edgeMove, *move)) {
                move->x = edgeMove.x;
                move->y = edgeMove.y;
                move->z = edgeMove.z;
                if (point != 0) {
                    point->x = saved.x + v[0]->x;
                    point->y = saved.y + v[0]->y;
                    point->z = saved.z + v[0]->z;
                }
                if (distance != 0) {
                    *distance = edgeDistance;
                }
                if (type != 0) {
                    *type = savedType;
                }
            } else {
                if (distance != 0) {
                    *distance = edgeDistance2;
                }
                if (point != 0) {
                    point->x += v[0]->x;
                    point->y += v[0]->y;
                    point->z += v[0]->z;
                }
                if (index != 0) {
                    *index = 1;
                }
            }
            return true;
        } else if (s + t > 1.0f) {
            /* The corner v[2]: its two edges. */
            RwV3d edgeMove = *move;
            float edgeDistance;
            float edgeDistance2;
            Vec3f saved; /* the first edge's contact */
            s32 savedType;
            e1.x -= e2.x;
            e1.y -= e2.y;
            e1.z -= e2.z;
            d.x -= e2.x;
            d.y -= e2.y;
            d.z -= e2.z;
            bool hit = fn_80023B28(&d, &edgeMove, &e1, point, &edgeDistance, type, 0, radius);
            if (hit == true) {
                if (index != 0) {
                    *index = 2;
                }
                if (edgeDistance < radius - 0.001f) {
                    if (point != 0) {
                        point->x += v[2]->x;
                        point->y += v[2]->y;
                        point->z += v[2]->z;
                    }
                    if (distance != 0) {
                        *distance = edgeDistance;
                    }
                    move->x = edgeMove.x;
                    move->y = edgeMove.y;
                    move->z = edgeMove.z;
                    return true;
                }
                if (point != 0) {
                    saved.x = point->x;
                    saved.y = point->y;
                    saved.z = point->z;
                }
                if (type != 0) {
                    savedType = *type;
                }
            }
            e2.x = -e2.x;
            e2.y = -e2.y;
            e2.z = -e2.z;
            bool hit2 = fn_80023B28(&d, move, &e2, point, &edgeDistance2, type, 0, radius);
            if ((hit2 && edgeDistance2 < radius - 0.001f) || (!hit && hit2)) {
                if (point != 0) {
                    point->x += v[2]->x;
                    point->y += v[2]->y;
                    point->z += v[2]->z;
                }
                if (distance != 0) {
                    *distance = edgeDistance2;
                }
                if (index != 0) {
                    *index = 1;
                }
                return true;
            }
            if (!hit && !hit2) {
                return false;
            }
            if (hit && !hit2) {
                if (point != 0) {
                    point->x += v[2]->x;
                    point->y += v[2]->y;
                    point->z += v[2]->z;
                }
                if (distance != 0) {
                    *distance = edgeDistance;
                }
                move->x = edgeMove.x;
                move->y = edgeMove.y;
                move->z = edgeMove.z;
                return true;
            }
            if (NotLonger(edgeMove, *move)) {
                move->x = edgeMove.x;
                move->y = edgeMove.y;
                move->z = edgeMove.z;
                if (point != 0) {
                    point->x = saved.x + v[2]->x;
                    point->y = saved.y + v[2]->y;
                    point->z = saved.z + v[2]->z;
                }
                if (distance != 0) {
                    *distance = edgeDistance;
                }
                if (type != 0) {
                    *type = savedType;
                }
            } else {
                if (distance != 0) {
                    *distance = edgeDistance2;
                }
                if (point != 0) {
                    point->x += v[2]->x;
                    point->y += v[2]->y;
                    point->z += v[2]->z;
                }
                if (index != 0) {
                    *index = 1;
                }
            }
            return true;
        } else {
            /* The edge from v[0] to v[2]. */
            s32 end;
            if (fn_80023B28(&d, move, &e2, point, distance, type, &end, radius)) {
                if (point != 0) {
                    point->x += v[0]->x;
                    point->y += v[0]->y;
                    point->z += v[0]->z;
                }
                if (type != 0 && index != 0) {
                    if (*type == 2) {
                        *index = end != 0 ? 0 : 2;
                    } else {
                        *index = 1;
                    }
                }
                return true;
            }
            return false;
        }
    } else if (t < 0.0f) {
        if (s + t > 1.0f) {
            /* The corner v[1]: its two edges. */
            RwV3d edgeMove = *move;
            float edgeDistance;
            float edgeDistance2;
            Vec3f saved; /* the first edge's contact */
            s32 savedType;
            e2.x -= e1.x;
            e2.y -= e1.y;
            e2.z -= e1.z;
            d.x -= e1.x;
            d.y -= e1.y;
            d.z -= e1.z;
            bool hit = fn_80023B28(&d, &edgeMove, &e2, point, &edgeDistance, type, 0, radius);
            if (hit == true) {
                if (index != 0) {
                    *index = 1;
                }
                if (edgeDistance < radius - 0.001f) {
                    if (point != 0) {
                        point->x += v[1]->x;
                        point->y += v[1]->y;
                        point->z += v[1]->z;
                    }
                    if (distance != 0) {
                        *distance = edgeDistance;
                    }
                    move->x = edgeMove.x;
                    move->y = edgeMove.y;
                    move->z = edgeMove.z;
                    return true;
                }
                if (point != 0) {
                    saved.x = point->x;
                    saved.y = point->y;
                    saved.z = point->z;
                }
                if (type != 0) {
                    savedType = *type;
                }
            }
            e1.x = -e1.x;
            e1.y = -e1.y;
            e1.z = -e1.z;
            bool hit2 = fn_80023B28(&d, move, &e1, point, &edgeDistance2, type, 0, radius);
            if ((hit2 && edgeDistance2 < radius - 0.001f) || (!hit && hit2)) {
                if (point != 0) {
                    point->x += v[1]->x;
                    point->y += v[1]->y;
                    point->z += v[1]->z;
                }
                if (distance != 0) {
                    *distance = edgeDistance2;
                }
                if (index != 0) {
                    *index = 0;
                }
                return true;
            }
            if (!hit && !hit2) {
                return false;
            }
            if (hit && !hit2) {
                if (point != 0) {
                    point->x += v[1]->x;
                    point->y += v[1]->y;
                    point->z += v[1]->z;
                }
                if (distance != 0) {
                    *distance = edgeDistance;
                }
                move->x = edgeMove.x;
                move->y = edgeMove.y;
                move->z = edgeMove.z;
                return true;
            }
            if (NotLonger(edgeMove, *move)) {
                move->x = edgeMove.x;
                move->y = edgeMove.y;
                move->z = edgeMove.z;
                if (point != 0) {
                    point->x = saved.x + v[1]->x;
                    point->y = saved.y + v[1]->y;
                    point->z = saved.z + v[1]->z;
                }
                if (distance != 0) {
                    *distance = edgeDistance;
                }
                if (type != 0) {
                    *type = savedType;
                }
            } else {
                if (distance != 0) {
                    *distance = edgeDistance2;
                }
                if (point != 0) {
                    point->x += v[1]->x;
                    point->y += v[1]->y;
                    point->z += v[1]->z;
                }
                if (index != 0) {
                    *index = 0;
                }
            }
            return true;
        } else {
            /* The edge from v[0] to v[1]. */
            s32 end;
            if (fn_80023B28(&d, move, &e1, point, distance, type, &end, radius)) {
                if (point != 0) {
                    point->x += v[0]->x;
                    point->y += v[0]->y;
                    point->z += v[0]->z;
                }
                if (type != 0 && index != 0) {
                    if (*type == 2) {
                        *index = end == 0 ? 1 : 0;
                    } else {
                        *index = 0;
                    }
                }
                return true;
            }
            return false;
        }
    } else if (s + t > 1.0f) {
        /* The edge from v[1] to v[2]. */
        s32 end;
        e2.x -= e1.x;
        e2.y -= e1.y;
        e2.z -= e1.z;
        d.x -= e1.x;
        d.y -= e1.y;
        d.z -= e1.z;
        if (fn_80023B28(&d, move, &e2, point, distance, type, &end, radius)) {
            if (point != 0) {
                point->x += v[1]->x;
                point->y += v[1]->y;
                point->z += v[1]->z;
            }
            if (type != 0 && index != 0) {
                if (*type == 2) {
                    *index = end != 0 ? 1 : 2;
                } else {
                    *index = 2;
                }
            }
            return true;
        }
        return false;
    }
    return false;
}
