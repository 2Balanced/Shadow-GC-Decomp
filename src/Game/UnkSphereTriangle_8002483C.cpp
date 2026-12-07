/* The tests of a sphere at rest against a triangle of the stage (class name unknown; the unit has
 * no data of its own but its constants): whether the triangle lies on a plane already touched
 * (fn_8002483C), the nearest point of a segment (fn_80024968), the sphere against the triangle
 * (fn_80024AC8, called by Game/UnkCollisionQuery_80020D40.cpp once the sphere has stopped), and
 * whether two segments from a common point cross (fn_800259C0 through the game's vector routines,
 * fn_80025E2C with them inlined). Other units call these functions by their C names; names and
 * meanings are inferred. Definitions are in reverse address order (deferred inlining emits
 * functions last-defined first).
 *
 * NonMatching: 4 of 6 functions match; fn_80024AC8 and fn_80025E2C differ in about 220 and 13 (wave 52)
 * rows (registers and scheduling throughout). Wave 43
 * (probes/Game_UnkSphereTriangle_8002483C_W43scan.py): of the optimizer pragmas over the file only
 * common subexpressions off moves fn_80024AC8 (to 299 rows, with fn_80025E2C at 256); the others
 * leave both or make them worse.
 * Wave 47 (probes/Game_UnkSphereTriangle_8002483C_W47.py): not a register-only difference (958/943
 * and 385/377 instructions). In fn_80025E2C's three std::max blocks retail stores the absolute
 * values to their stack slots, reloads the first two for the comparisons and forwards the last
 * through `frsp` (store-to-load forwarding inside one block); GC/2.7 compares the registers and
 * reloads nothing. Abs through a double (AbsD) gives the reloads but rounds all three (215 rows);
 * a reference parameter, an if form, `x < 0 ? -x : x` and named locals in two orders give 206 to
 * 233 rows (about 200 as written).
 * Wave 51 (agent M6; probes/Game_UnkSphereTriangle_8002483C_W51*.py): fn_80025E2C 206 -> 31 rows,
 * same instruction count as retail: the std::max arguments as float(Abs(x)) (the functional cast
 * makes a temporary that is stored and reloaded, the last one forwarded through frsp, as in
 * retail), a + b and the first cross product as Vec3f locals, Abs(t0 / (t0 - t1)) written out three
 * times, m declared at the top in z, y, x order, and `#pragma opt_propagation off` on the function
 * (shapesearch). Left: about 10 float registers (autowant/colsim: no single renumbering fixes
 * them) and the second eps product, which retail schedules after the cross product.
 * Wave 52 (agent G6, probes/Game_UnkSphereTriangle_8002483C_W52G6*.py): fn_80025E2C 31 -> 13 rows.
 * The nearest point's three factors are the absolute value written out as `?:` (not Abs()), so
 * c->y and c->z are loaded ahead of each test as in retail; the second eps is a block local
 * computed after the second cross product. Left: three float registers (a->z f31 for retail's
 * f27, the later a->y and one of m's components; autowant/colsim: no single renumbering or chain)
 * and the operand order of three products in t1 that follows them. Reordered or swapped cross
 * product terms, named copies of a's components, the m declaration order and separate locals for
 * the second m make it worse or leave it.
 * fn_80024AC8 397 -> 214 rows: Above(v, p, n) as in Game/UnkSphereSweep (its normal call is then
 * evaluated first), the contact's point and normal pointers as named locals before fn_8002483C
 * (retail moves them through r0), radius squared in place, the plane node taken in the loop
 * condition, and `#pragma opt_common_subs off` on the function: retail recomputes 0.001f + radius
 * in each case of the region switch, which GC/2.7 otherwise keeps in a register (an inline
 * helper, operand order and a first test written differently do not stop that). Left: 962
 * instructions against 958 (reloads of the normal and of a list position that CSE off adds),
 * &normal formed as node + 20 where retail adds 12 to &point (a sub-object and an inline helper
 * do not change it), and registers.
 * Wave 53 (agent G5, probes/Game_UnkSphereTriangle_8002483C_W53G5.py): fn_80025E2C's three float
 * nodes (autowant --cls 3: v54 a->z f31 for f27, v51 a->y f28 for f26, v40 f26 for f28; no single
 * renumbering and no greedy chain) do not move with the cross products as inline CrossTo helpers
 * (13 rows) or with lifetimes, loop invariants, pointer analysis, strength reduction or dead code
 * pragmas added to propagation off (13 to 22); a Vec3f-returning cross inline adds instructions. */
#include "Game/MathTypes.h"
#include "Game/RangeTriangle.h"
#include <algorithm>
#include <dolphin/types.h>

namespace std {
/* MSL's std::fabs for floats, which the game calls out of line. */
float fabs(float x);
} // namespace std

/* ---- The planes and results the tests skip ---- */

/* A plane touched before (struct name unknown): a node of a list of them, a point on it and its
 * normal. */
struct UnkPlaneNode_80023AA0 {
    /* 0x00 */ UnkPlaneNode_80023AA0 *m_prev;
    /* 0x04 */ UnkPlaneNode_80023AA0 *m_next;
    /* 0x08 */ Vec3f m_point;
    /* 0x14 */ Vec3f m_normal;
};

/* The list of planes: its size and the node that ends it. */
struct UnkPlaneList_80023AA0 {
    /* 0x0 */ u32 m_size;
    /* 0x4 */ UnkPlaneNode_80023AA0 *m_last;
    /* 0x8 */ UnkPlaneNode_80023AA0 *m_first;
};

/* A position in the list of planes. */
struct UnkPlaneIter_80023AA0 {
    UnkPlaneIter_80023AA0() {}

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

/* Room for a position that fn_8001EDFC constructs. */
struct UnkResultIterStorage_8001EDFC {
    CollisionResult *m_node;
};

typedef UnkResultIter_8001EDFC ResultIter;

extern "C" {
/* The list of planes: its first and end position, and it++ (Game/UnkSphereSweep_800221A8.cpp). */
PlaneIter fn_80023AF0(PlaneList *list);
PlaneIter fn_80023AA0(PlaneList *list);
PlaneIter fn_80023ADC(PlaneIter *it, int);
/* The distance between two points (the same unit). */
float fn_80024570(const Vec3f *a, const Vec3f *b);

/* A list of results: its first and end result, a position's constructor (Game/
 * UnkCollisionQuery_80020D40.cpp) and it++ (Game/CollisionResult.cpp). */
CollisionResult *fn_8001EE04(CollisionResultList *list);
CollisionResult *fn_8001EDEC(CollisionResultList *list);
ResultIter *fn_8001EDFC(ResultIter *it, CollisionResult *node);
ResultIter fn_80027374(ResultIter *it, int);
/* A contact's position and normal (Game/UnkCollisionQuery_80020D40.cpp, Game/CollisionResult.cpp). */
const Vec3f *fn_8001E9BC(UnkColliHit_8002686C *hit);
const Vec3f *fn_800266D4(UnkColliHit_8002686C *hit);

/* Where the lines a + s * b and t * d meet (Game/UnkCollisionQuery_80020D40.cpp; meaning inferred). */
void fn_80020F48(const Vec3f *a, const Vec3f *b, const Vec3f *c, const Vec3f *d, float *s, float *t);

/* a . b */
float fn_8040CF90(const Vec3f *a, const Vec3f *b);

bool fn_8002483C(const Vec3f *point, const Vec3f *normal, const Vec3f *planePoint, const Vec3f *planeNormal);
float fn_80024968(const Vec3f *point, const Vec3f *segment, Vec3f *nearest);
}

namespace ret {
extern "C" Vec3f fn_8040CDA8(const Vec3f *v, float scale);
extern "C" Vec3f fn_8040CD74(const Vec3f *a, const Vec3f *b);
extern "C" Vec3f fn_8040CDD0(const Vec3f *a, const Vec3f *b);
extern "C" Vec3f fn_8040CFB8(const Vec3f *a, const Vec3f *b);
} // namespace ret

/* A vector copied and assigned through the out-of-line copy constructor and assignment. */
struct ColliVector {
    ColliVector(const Vec3f &v) {
        fn_800091EC(reinterpret_cast<Vec3f *>(this), &v);
    }
    ColliVector &operator=(const Vec3f &v) {
        fn_800091D0(reinterpret_cast<Vec3f *>(this), &v);
        return *this;
    }
    const Vec3f *Ptr() const {
        return reinterpret_cast<const Vec3f *>(this);
    }

    float x;
    float y;
    float z;
};

/* The absolute value, inline. */
inline float Abs(float x) {
    return x >= 0.0f ? x : -x;
}

/* How far v lies above the plane through p with normal n (times the normal's length). */
inline float Above(const Vec3f &v, const Vec3f &p, const Vec3f &n) {
    return n.x * (v.x - p.x) + n.y * (v.y - p.y) + n.z * (v.z - p.z);
}

/* ---- The tests ---- */

/* Whether the segments from the origin to a and from b to b + c cross (meaning inferred), with
 * the vector routines inlined; nearest receives the crossing. */
#pragma opt_propagation off
extern "C" bool fn_80025E2C(const Vec3f *a, const Vec3f *b, const Vec3f *c, Vec3f *nearest) {
    Vec3f ab;
    ab.x = a->x + b->x;
    ab.y = a->y + b->y;
    ab.z = a->z + b->z;
    float ma = std::max(std::max(float(Abs(a->x)), float(Abs(a->y))), float(Abs(a->z)));
    float mb = std::max(std::max(float(Abs(b->x)), float(Abs(b->y))), float(Abs(b->z)));
    float mc = std::max(std::max(float(Abs(c->x)), float(Abs(c->y))), float(Abs(c->z)));
    Vec3f n;
    float mz;
    float my;
    float mx;
    n.x = c->y * b->z - c->z * b->y;
    n.y = c->z * b->x - c->x * b->z;
    n.z = c->x * b->y - c->y * b->x;
    float eps = 0.0001f * (mc * mb);
    if (Abs(n.x) <= eps && Abs(n.y) <= eps && Abs(n.z) <= eps) {
        n.x = c->y * a->z - c->z * a->y;
        n.y = c->z * a->x - c->x * a->z;
        n.z = c->x * a->y - c->y * a->x;
        float eps2 = 0.0001f * (mc * ma);
        if (Abs(n.x) <= eps2 && Abs(n.y) <= eps2 && Abs(n.z) <= eps2) {
            float da = c->x * a->x + c->y * a->y + c->z * a->z;
            float dab = c->x * ab.x + c->y * ab.y + c->z * ab.z;
            float cc = c->x * c->x + c->y * c->y + c->z * c->z;
            if ((da < 0.0f && dab < 0.0f) || (cc < da && cc < dab)) {
                return false;
            }
            if (0.0f <= da && da <= cc) {
                if (nearest != 0) {
                    *nearest = *a;
                }
                return true;
            }
            if (0.0f <= dab && dab <= cc) {
                if (da < 0.0f) {
                    if (nearest != 0) {
                        nearest->x = 0.0f;
                        nearest->y = 0.0f;
                        nearest->z = 0.0f;
                    }
                    return true;
                }
                if (nearest != 0) {
                    *nearest = *c;
                }
                return true;
            }
            if (da < 0.0f) {
                if (nearest != 0) {
                    nearest->x = nearest->y = nearest->z = 0.0f;
                }
            } else if (nearest != 0) {
                *nearest = *c;
            }
            return true;
        }
    }
    mx = c->y * n.z - c->z * n.y;
    my = c->z * n.x - c->x * n.z;
    mz = c->x * n.y - c->y * n.x;
    if ((a->x * mx + a->y * my + a->z * mz) * (ab.x * mx + ab.y * my + ab.z * mz) > 0.0f) {
        return false;
    }
    mx = b->y * n.z - b->z * n.y;
    my = b->z * n.x - b->x * n.z;
    mz = b->x * n.y - b->y * n.x;
    float t0 = -(a->x * mx + a->y * my + a->z * mz);
    float t1 = (c->x - a->x) * mx + (c->y - a->y) * my + (c->z - a->z) * mz;
    if (t0 * t1 > 0.0f) {
        return false;
    }
    if (nearest != 0) {
        nearest->x = c->x * (t0 / (t0 - t1) >= 0.0f ? t0 / (t0 - t1) : -(t0 / (t0 - t1)));
        nearest->y = c->y * (t0 / (t0 - t1) >= 0.0f ? t0 / (t0 - t1) : -(t0 / (t0 - t1)));
        nearest->z = c->z * (t0 / (t0 - t1) >= 0.0f ? t0 / (t0 - t1) : -(t0 / (t0 - t1)));
    }
    return true;
}
#pragma opt_propagation reset

/* The same through the game's vector routines. */
extern "C" bool fn_800259C0(const Vec3f *a, const Vec3f *b, const Vec3f *c, ColliVector *nearest) {
    ColliVector ab(ret::fn_8040CDD0(a, b));
    float eps;
    float ma = std::max(std::max(std::fabs(a->x), std::fabs(a->y)), std::fabs(a->z));
    float mb = std::max(std::max(std::fabs(b->x), std::fabs(b->y)), std::fabs(b->z));
    float mc = std::max(std::max(std::fabs(c->x), std::fabs(c->y)), std::fabs(c->z));
    ColliVector n(ret::fn_8040CFB8(c, b));
    eps = 0.0001f * (mc * mb);
    if (std::fabs(n.x) <= eps && std::fabs(n.y) <= eps && std::fabs(n.z) <= eps) {
        n = ret::fn_8040CFB8(c, a);
        eps = 0.0001f * (mc * ma);
        if (std::fabs(n.x) <= eps && std::fabs(n.y) <= eps && std::fabs(n.z) <= eps) {
            float da = fn_8040CF90(c, a);
            float dab = fn_8040CF90(c, reinterpret_cast<const Vec3f *>(&ab));
            float cc = fn_8040CF2C(c);
            if ((da < 0.0f && dab < 0.0f) || (cc < da && cc < dab)) {
                return false;
            }
            if (0.0f <= da && da <= cc) {
                if (nearest != 0) {
                    *nearest = *a;
                }
                return true;
            }
            if (0.0f <= dab && dab <= cc) {
                if (da < 0.0f) {
                    if (nearest != 0) {
                        *nearest = lbl_805E07A0;
                    }
                    return true;
                }
                if (nearest != 0) {
                    *nearest = *c;
                }
                return true;
            }
            if (da < 0.0f) {
                if (nearest != 0) {
                    *nearest = lbl_805E07A0;
                }
            } else if (nearest != 0) {
                *nearest = *c;
            }
            return true;
        }
    }
    ColliVector m(ret::fn_8040CFB8(c, reinterpret_cast<const Vec3f *>(&n)));
    float s0 = fn_8040CF90(a, reinterpret_cast<const Vec3f *>(&m));
    if (s0 * fn_8040CF90(reinterpret_cast<const Vec3f *>(&ab), reinterpret_cast<const Vec3f *>(&m)) > 0.0f) {
        return false;
    }
    m = ret::fn_8040CFB8(b, reinterpret_cast<const Vec3f *>(&n));
    ColliVector ca(ret::fn_8040CD74(c, a));
    float t0 = fn_8040CF90(a, reinterpret_cast<const Vec3f *>(&m));
    t0 = -t0;
    float t1 = fn_8040CF90(reinterpret_cast<const Vec3f *>(&ca), reinterpret_cast<const Vec3f *>(&m));
    if (t0 * t1 > 0.0f) {
        return false;
    }
    if (nearest != 0) {
        *nearest = ret::fn_8040CDA8(c, std::fabs(t0 / (t0 - t1)));
    }
    return true;
}

/* The squared distance from point to the segment from the origin to segment (the inline copy of
 * fn_80024968, without the nearest point). */
inline float SegmentDistanceSq(float x, float y, float z, const Vec3f &segment) {
    float t = x * segment.x + y * segment.y + z * segment.z;
    if (t > 0.0f) {
        float length = segment.x * segment.x + segment.y * segment.y + segment.z * segment.z;
        if (length < 0.001f) {
            return x * x + y * y + z * z;
        }
        if (t >= length) {
            float dx = x - segment.x;
            float dy = y - segment.y;
            float dz = z - segment.z;
            return dx * dx + dy * dy + dz * dz;
        }
        float f = t / length;
        float dx = x - f * segment.x;
        float dy = y - f * segment.y;
        float dz = z - f * segment.z;
        return dx * dx + dy * dy + dz * dz;
    }
    return x * x + y * y + z * z;
}

/* Whether a sphere of the given radius at center touches the triangle v; point, distance, type
 * (0: the face, 1: an edge, 2: a corner) and index (which edge or corner) describe the contact.
 * A triangle that lies on one of the planes, or on the triangles or contacts of results, is
 * skipped; so is one the sphere moves away from (move) or, unless both sides count, one the
 * sphere is behind (meanings inferred). */
#pragma opt_common_subs off
extern "C" bool fn_80024AC8(const Vec3f *center, const Vec3f **v, Vec3f *point, float *distance, s32 *type,
                            s32 *index, PlaneList *planes, CollisionResultList *results, const Vec3f *move,
                            bool contacts, bool bothSides, float radius) {
    Vec3f e1;
    Vec3f e2;
    Vec3f normal;
    Vec3f out;
    Vec3f q;
    Vec3f nearest;
    float s;
    float t;

    e1.x = v[1]->x - v[0]->x;
    float dx = center->x - v[0]->x;
    float dy = center->y - v[0]->y;
    e1.y = v[1]->y - v[0]->y;
    float dz = center->z - v[0]->z;
    e1.z = v[1]->z - v[0]->z;
    e2.x = v[2]->x - v[0]->x;
    e2.y = v[2]->y - v[0]->y;
    e2.z = v[2]->z - v[0]->z;
    normal.z = e1.x * e2.y - e1.y * e2.x;
    normal.x = e1.y * e2.z - e1.z * e2.y;
    normal.y = e1.z * e2.x - e1.x * e2.z;

    if (planes != 0) {
        PlaneIter it;
        PlaneNode *plane;
        for (it = fn_80023AF0(planes); (plane = it.m_node) != fn_80023AA0(planes).m_node; fn_80023ADC(&it, 0)) {
            if (!bothSides) {
                if (plane->m_normal.x * (v[0]->x - plane->m_point.x) + plane->m_normal.y * (v[0]->y - plane->m_point.y) +
                            plane->m_normal.z * (v[0]->z - plane->m_point.z) <
                        0.0001f &&
                    plane->m_normal.x * (v[1]->x - plane->m_point.x) + plane->m_normal.y * (v[1]->y - plane->m_point.y) +
                            plane->m_normal.z * (v[1]->z - plane->m_point.z) <
                        0.0001f &&
                    plane->m_normal.x * (v[2]->x - plane->m_point.x) + plane->m_normal.y * (v[2]->y - plane->m_point.y) +
                            plane->m_normal.z * (v[2]->z - plane->m_point.z) <
                        0.0001f) {
                    return false;
                }
            } else if (fn_8002483C(v[0], &normal, &plane->m_point, &plane->m_normal)) {
                return false;
            }
        }
    } else if (results != 0) {
        ResultIter it;
        UnkResultIterStorage_8001EDFC first;
        fn_8001EDFC(reinterpret_cast<ResultIter *>(&first), fn_8001EE04(results));
        for (it = reinterpret_cast<ResultIter &>(first); it.m_node != fn_8001EDEC(results); fn_80027374(&it, 0)) {
            RangeTriangle *shape = it.m_node->m_shape;
            if (shape->m_priority == -1) {
                if (!bothSides) {
                    if (it.m_node->m_hit != 0) {
                        const Vec3f *p = fn_8001E9BC(it.m_node->m_hit);
                        if (Above(*v[0], *p, *shape->GetNormal()) < 0.0001f && Above(*v[1], *p, *shape->GetNormal()) < 0.0001f &&
                            Above(*v[2], *p, *shape->GetNormal()) < 0.0001f) {
                            return false;
                        }
                    }
                } else {
                    UnkColliHit_8002686C *hit = it.m_node->m_hit;
                    if (hit != 0) {
                        const Vec3f *p = fn_8001E9BC(hit);
                        if (fn_8002483C(v[0], &normal, p, fn_800266D4(hit))) {
                            return false;
                        }
                    }
                }
            } else if (!bothSides) {
                if (contacts) {
                    UnkColliHit_8002686C *hit = it.m_node->m_hit;
                    if (hit != 0) {
                        const Vec3f *p = fn_8001E9BC(hit);
                        const Vec3f *n = fn_800266D4(hit);
                        if (n->x * (v[0]->x - p->x) + n->y * (v[0]->y - p->y) + n->z * (v[0]->z - p->z) < 0.0001f &&
                            n->x * (v[1]->x - p->x) + n->y * (v[1]->y - p->y) + n->z * (v[1]->z - p->z) < 0.0001f &&
                            n->x * (v[2]->x - p->x) + n->y * (v[2]->y - p->y) + n->z * (v[2]->z - p->z) < 0.0001f) {
                            return false;
                        }
                    }
                }
            } else {
                UnkColliHit_8002686C *hit = it.m_node->m_hit;
                if (hit != 0) {
                    const Vec3f *p = fn_8001E9BC(hit);
                    const Vec3f *n = fn_800266D4(hit);
                    if (fn_8002483C(v[0], &normal, p, n)) {
                        return false;
                    }
                }
            }
        }
    }

    if (move != 0 && move->x * normal.x + move->y * normal.y + move->z * normal.z >= -0.0001f) {
        return false;
    }
    float dn = dx * normal.x + dy * normal.y + dz * normal.z;
    if (!bothSides && dn < 0.0f) {
        return false;
    }
    float px;
    float py;
    float pz;
    float projection;
    float nn = normal.x * normal.x + normal.y * normal.y + normal.z * normal.z;
    if (nn > 0.001f) {
        float f = dn / nn;
        py = normal.y * f;
        px = normal.x * f;
        pz = normal.z * f;
        projection = px * px + py * py + pz * pz;
        q.x = dx - px;
        q.y = dy - py;
        q.z = dz - pz;
    } else {
        pz = 0.0f;
        py = pz;
        px = pz;
        q.x = dx;
        q.y = dy;
        q.z = dz;
        projection = pz;
    }
    radius *= radius;
    if (0.001f + radius < projection) {
        return false;
    }
    fn_80020F48(&e1, &e2, &q, &normal, &s, &t);

    int region;
    if (s < 0.0f) {
        if (t < 0.0f) {
            if (e1.x * e2.x + e1.y * e2.y + e1.z * e2.z < 0.0f) {
                if (e1.x * dx + e1.y * dy + e1.z * dz > 0.0f) {
                    region = 2;
                } else if (e2.x * dx + e2.y * dy + e2.z * dz > 0.0f) {
                    region = 4;
                } else {
                    region = 0x10;
                }
            } else {
                region = 0x10;
            }
        } else if (s + t > 1.0f) {
            float fx = e1.x - e2.x;
            float fy = e1.y - e2.y;
            float fz = e1.z - e2.z;
            if (e2.x * fx + e2.y * fy + e2.z * fz > 0.0f) {
                float wx = dx - e2.x;
                float wy = dy - e2.y;
                float wz = dz - e2.z;
                if (e2.x * wx + e2.y * wy + e2.z * wz < 0.0f) {
                    region = 4;
                } else if (fx * wx + fy * wy + fz * wz > 0.0f) {
                    region = 8;
                } else {
                    region = 0x40;
                }
            } else {
                region = 0x40;
            }
        } else {
            region = 4;
        }
    } else if (t < 0.0f) {
        if (s + t > 1.0f) {
            float fx = e2.x - e1.x;
            float fy = e2.y - e1.y;
            float fz = e2.z - e1.z;
            if (e1.x * fx + e1.y * fy + e1.z * fz > 0.0f) {
                float wx = dx - e1.x;
                float wy = dy - e1.y;
                float wz = dz - e1.z;
                if (e1.x * wx + e1.y * wy + e1.z * wz < 0.0f) {
                    region = 2;
                } else if (fx * wx + fy * wy + fz * wz > 0.0f) {
                    region = 8;
                } else {
                    region = 0x20;
                }
            } else {
                region = 0x20;
            }
        } else {
            region = 2;
        }
    } else if (s + t > 1.0f) {
        region = 8;
    } else {
        region = 1;
    }

    switch (region) {
    case 1:
        out.x = center->x - px;
        out.y = center->y - py;
        out.z = center->z - pz;
        if (type != 0) {
            *type = 0;
            if (index != 0) {
                *index = 0;
            }
        }
        break;
    case 0x10:
        if (0.001f + radius < dx * dx + dy * dy + dz * dz) {
            return false;
        }
        out.x = center->x - dx;
        out.y = center->y - dy;
        out.z = center->z - dz;
        if (type != 0) {
            *type = 2;
            if (index != 0) {
                *index = 0;
            }
        }
        break;
    case 0x20:
        dy -= e1.y;
        dx -= e1.x;
        dz -= e1.z;
        if (0.001f + radius < dx * dx + dy * dy + dz * dz) {
            return false;
        }
        out.x = center->x - dx;
        out.y = center->y - dy;
        out.z = center->z - dz;
        if (type != 0) {
            *type = 2;
            if (index != 0) {
                *index = 1;
            }
        }
        break;
    case 0x40:
        dy -= e2.y;
        dx -= e2.x;
        dz -= e2.z;
        if (0.001f + radius < dx * dx + dy * dy + dz * dz) {
            return false;
        }
        out.x = center->x - dx;
        out.y = center->y - dy;
        out.z = center->z - dz;
        if (type != 0) {
            *type = 2;
            if (index != 0) {
                *index = 2;
            }
        }
        break;
    case 2: {
        if (0.001f + radius < SegmentDistanceSq(dx, dy, dz, e1)) {
            return false;
        }
        Vec3f from(dx - px, dy - py, dz - pz);
        fn_80024968(&from, &e1, &nearest);
        out.x = nearest.x - dx;
        out.y = nearest.y - dy;
        out.z = nearest.z - dz;
        out.x += center->x;
        out.y += center->y;
        out.z += center->z;
        if (type != 0) {
            *type = 1;
            if (index != 0) {
                *index = 0;
            }
        }
        break;
    }
    case 4: {
        if (0.001f + radius < SegmentDistanceSq(dx, dy, dz, e2)) {
            return false;
        }
        Vec3f from(dx - px, dy - py, dz - pz);
        fn_80024968(&from, &e2, &nearest);
        out.x = nearest.x - dx;
        out.y = nearest.y - dy;
        out.z = nearest.z - dz;
        out.x += center->x;
        out.y += center->y;
        out.z += center->z;
        if (type != 0) {
            *type = 1;
            if (index != 0) {
                *index = 1;
            }
        }
        break;
    }
    case 8: {
        dy -= e1.y;
        e2.y -= e1.y;
        dx -= e1.x;
        e2.x -= e1.x;
        dz -= e1.z;
        e2.z -= e1.z;
        if (0.001f + radius < SegmentDistanceSq(dx, dy, dz, e2)) {
            return false;
        }
        Vec3f from(dx - px, dy - py, dz - pz);
        fn_80024968(&from, &e2, &nearest);
        out.x = nearest.x - dx;
        out.y = nearest.y - dy;
        out.z = nearest.z - dz;
        out.x += center->x;
        out.y += center->y;
        out.z += center->z;
        if (type != 0) {
            *type = 1;
            if (index != 0) {
                *index = 2;
            }
        }
        break;
    }
    }

    if (point != 0) {
        *point = out;
    }
    if (distance != 0) {
        *distance = fn_80024570(center, &out);
    }
    return true;
}
#pragma opt_common_subs reset

/* Where the lines a + s * b and t * d meet (an out-of-line call of fn_80020F48). */
extern "C" void fn_80024AA8(const Vec3f *a, const Vec3f *b, const Vec3f *c, const Vec3f *d, float *s, float *t) {
    fn_80020F48(a, b, c, d, s, t);
}

/* The squared distance from point to the segment from the origin to segment; nearest receives the
 * nearest point of the segment. */
extern "C" float fn_80024968(const Vec3f *point, const Vec3f *segment, Vec3f *nearest) {
    float t = point->x * segment->x + point->y * segment->y + point->z * segment->z;
    if (t > 0.0f) {
        float length = segment->x * segment->x + segment->y * segment->y + segment->z * segment->z;
        if (length < 0.001f) {
            if (nearest != 0) {
                nearest->x = nearest->y = nearest->z = 0.0f;
            }
            float x = point->x * point->x;
            float y = point->y * point->y;
            float z = point->z * point->z;
            return z + (x + y);
        }
        if (t >= length) {
            float dx = point->x - segment->x;
            float dy = point->y - segment->y;
            float dz = point->z - segment->z;
            if (nearest != 0) {
                *nearest = *segment;
            }
            return dx * dx + dy * dy + dz * dz;
        }
        float f = t / length;
        float nx = f * segment->x;
        float ny = f * segment->y;
        float nz = f * segment->z;
        if (nearest != 0) {
            nearest->x = nx;
            nearest->y = ny;
            nearest->z = nz;
        }
        float dx = point->x - nx;
        float dy = point->y - ny;
        float dz = point->z - nz;
        return dx * dx + dy * dy + dz * dz;
    }
    if (nearest != 0) {
        nearest->x = nearest->y = nearest->z = 0.0f;
    }
    float x = point->x * point->x;
    float y = point->y * point->y;
    float z = point->z * point->z;
    return z + (x + y);
}

/* Whether the plane through point with the given normal is the plane (planePoint, planeNormal):
 * the normals are parallel and the point lies on it, within a tolerance of its size. */
extern "C" bool fn_8002483C(const Vec3f *point, const Vec3f *normal, const Vec3f *planePoint,
                            const Vec3f *planeNormal) {
    float dot = normal->x * planeNormal->x + normal->y * planeNormal->y + normal->z * planeNormal->z;
    if (dot * dot > 0.9999f * (normal->x * normal->x + normal->y * normal->y + normal->z * normal->z)) {
        Vec3f offset(point->x - planePoint->x, point->y - planePoint->y, point->z - planePoint->z);
        float limit = 0.0001f * std::max(std::max(std::fabs(offset.x), std::fabs(offset.y)), std::fabs(offset.z));
        return std::fabs(fn_8040CF90(planeNormal, &offset)) < limit;
    }
    return false;
}
