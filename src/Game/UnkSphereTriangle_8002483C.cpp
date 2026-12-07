/* The tests of a sphere at rest against a triangle of the stage (class name unknown; the unit has
 * no data of its own but its constants): whether the triangle lies on a plane already touched
 * (fn_8002483C), the nearest point of a segment (fn_80024968), the sphere against the triangle
 * (fn_80024AC8, called by Game/UnkCollisionQuery_80020D40.cpp once the sphere has stopped), and
 * whether two segments from a common point cross (fn_800259C0 through the game's vector routines,
 * fn_80025E2C with them inlined). Other units call these functions by their C names; names and
 * meanings are inferred. Definitions are in reverse address order (deferred inlining emits
 * functions last-defined first).
 *
 * NonMatching: 5 of 6 functions match (wave 54: fn_80024AC8 matched; see the end of this comment);
 * fn_80025E2C differs in 13 rows (three float registers). Wave 43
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
 * pragmas added to propagation off (13 to 22); a Vec3f-returning cross inline adds instructions.
 * Wave 54 (agent G4, probes/Game_UnkSphereTriangle_8002483C_W54G4*.py): fn_80024AC8 MATCHES. The
 * common-subexpression pragma was wrong: with CSE on (the default) the shared loads of the region
 * cases become CSE temporaries, numbered just above the declared locals, which gives retail's
 * volatile registers; retail's recomputed 0.001f + radius is the first test written as
 * `0.001f + (radius *= radius) < projection` (an expression that is not available afterwards).
 * The other levers: s and t declared just before fn_80020F48 and the first result position as the
 * by-value result of fn_8001EDFC (its temporary is created last, so it sits lowest in the frame,
 * as retail's at 12); the plane loop's end position as a named PlaneIter (retail loads it.m_node
 * first); the result node taken in its loop condition; &normal as &point + 1; dx, dy and dz
 * computed after e1; the plane's point and normal as named locals assigned inside the first test
 * (declared n.y, n.x, n.z, p.y, p.x, p.z: their colouring order; assigning them in statements of
 * their own moves the loads ahead in the schedule); the two edge cases as the inline EdgeRegion
 * (an expanded inline's locals are numbered above the CSE temporaries; w declared before f, in
 * z, y, x order); SegmentDistanceSq's locals declared z, y, x (and before f); case 8's updates as
 * dx, dy, dz then e2.
 * fn_80025E2C (13 rows) is not register-only in the allocator's sense: on its traced graph no
 * renumbering of v36-v69, alone or with v49/v51/v54's degree lowered, gives retail's three
 * registers (searched with tools/colsim.py's colouring model, about 12000 variants), so retail's
 * interference graph differs; a->y, a->z as named locals, the pragma pairs
 * with and without propagation off, and the shapes in the W54G4 table give 13 rows or more.
 * Wave 55 (agent G1, probes/Game_UnkSphereTriangle_8002483C_W55G1*.py): c - a as a named Vec3f ca
 * (t1 = ca.x * mx + ...) gives retail's operand order in t1's three products, which no spelling of
 * the subtraction did, but 27 rows: autowant/colsim on it want ca.x as a late temporary and t0's
 * partial sum as a low node, and still leave the old three (a->z, a->y, my). m as a Vec3f (all
 * vectors as macros would expand them; their declaration order changes nothing) gives 47 rows with
 * block 2's a->z in mc's register as in retail but every saved float register one off; W54G4r's
 * Apart with ca named 48. ca's assignment order, ca before or after t0, eps reused: 27 to 43.
 * Wave 56 (agent G1, probes/Game_UnkSphereTriangle_8002483C_W56G1.py; colsim searches over the
 * traced graph): block 2's a->z can only take f27 if it is coloured after f28 and f27 are handed
 * out, i.e. after my, block 2's a->y and mc/mz, which as numbered here come after it. Every
 * renumbering that gives retail's three registers in the simulation puts my, block 2's a->y, mc,
 * mz and block 2's a->z above the struct fields (above v70-v80, the expansion band) in the order
 * a->z/mz < mc < a->y < my, with mx, block 3's a->y and the eps values left low; no permutation of
 * the declared locals (all 40320), no one or two renumberings among v37-v54 and no one or two nodes
 * given 1-6 extra coalesced neighbours reach them. Tried in source: block 2's cross product
 * through an inline whose locals take a's components (31 rows; the loads stay optimizer
 * temporaries), the 36 statement orders of block 2's cross product and the first m (13 at best),
 * the maxima through an inline MaxAbs (called out of line, 296 instructions), block 2's a->y and
 * a->z in the first m's variables, with and without opt_lifetimes off and with the second m in
 * variables of its own (31 to 37 rows). */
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

typedef UnkResultIter_8001EDFC ResultIter;

extern "C" {
/* The list of planes: its first and end position, and it++ (Game/UnkSphereSweep_800221A8.cpp). */
PlaneIter fn_80023AF0(PlaneList *list);
PlaneIter fn_80023AA0(PlaneList *list);
PlaneIter fn_80023ADC(PlaneIter *it, int);
/* The distance between two points (the same unit). */
float fn_80024570(const Vec3f *a, const Vec3f *b);

/* A list of results: its first and end result, a position's constructor (Game/
 * UnkCollisionQuery_80020D40.cpp; declared here as returning the position, which it builds in the
 * caller's temporary) and it++ (Game/CollisionResult.cpp). */
CollisionResult *fn_8001EE04(CollisionResultList *list);
CollisionResult *fn_8001EDEC(CollisionResultList *list);
ResultIter fn_8001EDFC(CollisionResult *node);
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

/* Which part of the triangle near the edge from the corner p to the corner q (p and q relative
 * to the first corner) the point d is nearest: the corner p, the edge between the far corners
 * (8), or the edge itself (meaning inferred). */
inline int EdgeRegion(const Vec3f &p, const Vec3f &q, float dx, float dy, float dz, int corner, int edge) {
    float wz;
    float wy;
    float wx;
    float fx = q.x - p.x;
    float fy = q.y - p.y;
    float fz = q.z - p.z;
    if (p.x * fx + p.y * fy + p.z * fz > 0.0f) {
        wx = dx - p.x;
        wy = dy - p.y;
        wz = dz - p.z;
        if (p.x * wx + p.y * wy + p.z * wz < 0.0f) {
            return corner;
        } else if (fx * wx + fy * wy + fz * wz > 0.0f) {
            return 8;
        } else {
            return edge;
        }
    } else {
        return edge;
    }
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
            float dz;
            float dy;
            float dx;
            dx = x - segment.x;
            dy = y - segment.y;
            dz = z - segment.z;
            return dx * dx + dy * dy + dz * dz;
        }
        float dz;
        float dy;
        float dx;
        float f = t / length;
        dx = x - f * segment.x;
        dy = y - f * segment.y;
        dz = z - f * segment.z;
        return dx * dx + dy * dy + dz * dz;
    }
    return x * x + y * y + z * z;
}

/* Whether a sphere of the given radius at center touches the triangle v; point, distance, type
 * (0: the face, 1: an edge, 2: a corner) and index (which edge or corner) describe the contact.
 * A triangle that lies on one of the planes, or on the triangles or contacts of results, is
 * skipped; so is one the sphere moves away from (move) or, unless both sides count, one the
 * sphere is behind (meanings inferred). */
extern "C" bool fn_80024AC8(const Vec3f *center, const Vec3f **v, Vec3f *point, float *distance, s32 *type,
                            s32 *index, PlaneList *planes, CollisionResultList *results, const Vec3f *move,
                            bool contacts, bool bothSides, float radius) {
    Vec3f e1;
    Vec3f e2;
    Vec3f normal;
    Vec3f out;
    Vec3f q;
    Vec3f nearest;

    e1.x = v[1]->x - v[0]->x;
    e1.y = v[1]->y - v[0]->y;
    e1.z = v[1]->z - v[0]->z;
    float dx = center->x - v[0]->x;
    float dy = center->y - v[0]->y;
    float dz = center->z - v[0]->z;
    e2.x = v[2]->x - v[0]->x;
    e2.y = v[2]->y - v[0]->y;
    e2.z = v[2]->z - v[0]->z;
    normal.z = e1.x * e2.y - e1.y * e2.x;
    normal.x = e1.y * e2.z - e1.z * e2.y;
    normal.y = e1.z * e2.x - e1.x * e2.z;

    if (planes != 0) {
        PlaneIter it;
        PlaneNode *plane;
        PlaneIter end;
        for (it = fn_80023AF0(planes); (plane = it.m_node) != (end = fn_80023AA0(planes)).m_node; fn_80023ADC(&it, 0)) {
            if (!bothSides) {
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
            } else {
                /* The normal is addressed from the point (it follows it in the node). */
                const Vec3f *planePoint = &plane->m_point;
                if (fn_8002483C(v[0], &normal, planePoint, planePoint + 1)) {
                    return false;
                }
            }
        }
    } else if (results != 0) {
        ResultIter it;
        CollisionResult *node;
        for (it = fn_8001EDFC(fn_8001EE04(results)); (node = it.m_node) != fn_8001EDEC(results); fn_80027374(&it, 0)) {
            RangeTriangle *shape = node->m_shape;
            if (shape->m_priority == -1) {
                if (!bothSides) {
                    if (node->m_hit != 0) {
                        const Vec3f *p = fn_8001E9BC(node->m_hit);
                        if (Above(*v[0], *p, *shape->fn_80035E2C()) < 0.0001f && Above(*v[1], *p, *shape->fn_80035E2C()) < 0.0001f &&
                            Above(*v[2], *p, *shape->fn_80035E2C()) < 0.0001f) {
                            return false;
                        }
                    }
                } else {
                    UnkColliHit_8002686C *hit = node->m_hit;
                    if (hit != 0) {
                        const Vec3f *p = fn_8001E9BC(hit);
                        if (fn_8002483C(v[0], &normal, p, fn_800266D4(hit))) {
                            return false;
                        }
                    }
                }
            } else if (!bothSides) {
                if (contacts) {
                    UnkColliHit_8002686C *hit = node->m_hit;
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
                UnkColliHit_8002686C *hit = node->m_hit;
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
    if (0.001f + (radius *= radius) < projection) {
        return false;
    }
    float s;
    float t;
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
            region = EdgeRegion(e2, e1, dx, dy, dz, 4, 0x40);
        } else {
            region = 4;
        }
    } else if (t < 0.0f) {
        if (s + t > 1.0f) {
            region = EdgeRegion(e1, e2, dx, dy, dz, 2, 0x20);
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
        dx -= e1.x;
        dy -= e1.y;
        dz -= e1.z;
        e2.x -= e1.x;
        e2.y -= e1.y;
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
