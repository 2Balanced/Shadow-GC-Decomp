/* RenderWare intersection toolkit (RtIntersection), 0x8047B720..0x8047CCF8: two triangle tests
 * (fn_8047B720, the sphere test the collision plugin's sphere query calls, and fn_8047BDD0, the box
 * test of its line query). Ordinary compiled C (standard prologues, the sign of a float read
 * through its bits).
 *
 * One source file: its .sdata2 is one constant (0.0f at 0x805FB298, padded to 0x805FB2A0), which
 * both functions use.
 *
 * Written in wave 42 from the retail code. The tests are written with macros, as the repeated
 * blocks of the retail code suggest; vector products that retail does not fuse into multiply-adds
 * are separate statements (a squared length summed from its squares, the projection on an edge
 * computed before it is subtracted).
 * The edge tests of fn_8047B720 are written with block-local scalars in the declaration orders
 * that give retail's float registers (wave 44, probes/RenderWare_RtIntersection_W44*.py: sampled
 * orders scored per edge; with RwV3d temporaries, waves 42-43, the edge, projection and closest
 * point traded f10-f13/f31 in every order tried). fn_8047BDD0's edge test `!(codeP & codeQ)` keeps
 * the first edge's common bits in the register the outcode test left them in.
 *
 * C, built with cflags_rw_r5 like the rest of the range. */
#include "Game/rw/r5.h"

f32 fn_80482394(f32 x); /* _rwInvSqrt */

/* A sphere: its centre and radius. */
typedef struct R5Sphere {
    RwV3d center;
    f32 radius;
} R5Sphere;

/* The bits of a real, read through memory: bit 31 is its sign. */
#define R5REALBITS(x) (*(s32 *)&(x))

/* The squared length of a vector, its three squares summed (no fused multiply-adds). */
#define R5LENGTHSQ(len, v)                    \
    {                                         \
        RwV3d sq_;                            \
                                              \
        sq_.x = (v).x * (v).x;                \
        sq_.y = (v).y * (v).y;                \
        sq_.z = (v).z * (v).z;                \
        (len) = sq_.x + sq_.y + sq_.z;        \
    }

#define R5DOT(a, b) ((a).x * (b).x + (a).y * (b).y + (a).z * (b).z)

/* Whether the three (centre-relative) vertices lie on one side of the sphere's slab along `axis`:
 * the signs of the coordinates are counted through their bits. */
#define R5AXISTEST(axis)                                                                          \
    {                                                                                             \
        s32 negatives = (R5REALBITS(a.axis) >> 31) + (R5REALBITS(b.axis) >> 31) +                 \
                        (R5REALBITS(c.axis) >> 31);                                               \
                                                                                                  \
        if (negatives == 0) {                                                                     \
            f32 ta = a.axis - sphere->radius;                                                     \
            f32 tb = b.axis - sphere->radius;                                                     \
            f32 tc = c.axis - sphere->radius;                                                     \
                                                                                                  \
            if ((R5REALBITS(ta) | R5REALBITS(tb) | R5REALBITS(tc)) >= 0) {                        \
                return 0;                                                                         \
            }                                                                                     \
        } else if (negatives == -3) {                                                             \
            f32 ta = a.axis + sphere->radius;                                                     \
            f32 tb = b.axis + sphere->radius;                                                     \
            f32 tc = c.axis + sphere->radius;                                                     \
                                                                                                  \
            if ((R5REALBITS(ta) & R5REALBITS(tb) & R5REALBITS(tc)) < 0) {                         \
                return 0;                                                                         \
            }                                                                                     \
        }                                                                                         \
    }

/* Whether the edge p-q keeps the sphere off the triangle: the point of its line closest to the
 * centre is outside the sphere and the third vertex r is beyond it. The test is written with
 * scalars local to its block: GC/2.7 numbers their float registers by their declaration order
 * (RwV3d temporaries take other registers in every order), so the declarations below are in the
 * order that gives retail's f10-f13/f31. */
#define R5EDGETEST(p, q, r)                                                                       \
    {                                                                                             \
        f32 t;                                                                                    \
        f32 nearSq;                                                                               \
        f32 nearX;                                                                                \
        f32 projY;                                                                                \
        f32 edgeX;                                                                                \
        f32 edgeY;                                                                                \
        f32 edgeZ;                                                                                \
        f32 projX;                                                                                \
        f32 nearY;                                                                                \
        f32 nearZ;                                                                                \
        f32 projZ;                                                                                \
                                                                                                  \
        edgeX = (q).x - (p).x;                                                                    \
        edgeY = (q).y - (p).y;                                                                    \
        edgeZ = (q).z - (p).z;                                                                    \
        t = (edgeX * (p).x + edgeY * (p).y + edgeZ * (p).z) /                                     \
            (edgeX * edgeX + edgeY * edgeY + edgeZ * edgeZ);                                      \
        projX = edgeX * t;                                                                        \
        projY = edgeY * t;                                                                        \
        projZ = edgeZ * t;                                                                        \
        nearY = (p).y - projY;                                                                    \
        nearX = (p).x - projX;                                                                    \
        nearZ = (p).z - projZ;                                                                    \
        nearSq = nearX * nearX + nearY * nearY + nearZ * nearZ;                                   \
        if (nearSq > radiusSq && nearSq < nearX * (r).x + nearY * (r).y + nearZ * (r).z) {        \
            return 0;                                                                             \
        }                                                                                         \
    }

/* The same test as the first edge has it: retail keeps the y product in the register of the y
 * difference there (one variable for both) and numbers the others differently. */
#define R5EDGETEST_FIRST(p, q, r)                                                                 \
    {                                                                                             \
        f32 nearX;                                                                                \
        f32 projZ;                                                                                \
        f32 edgeX;                                                                                \
        f32 projX;                                                                                \
        f32 nearY;                                                                                \
        f32 edgeY;                                                                                \
        f32 t;                                                                                    \
        f32 nearZ;                                                                                \
        f32 edgeZ;                                                                                \
        f32 nearSq;                                                                               \
                                                                                                  \
        edgeY = (q).y - (p).y;                                                                    \
        edgeX = (q).x - (p).x;                                                                    \
        edgeZ = (q).z - (p).z;                                                                    \
        t = (edgeX * (p).x + edgeY * (p).y + edgeZ * (p).z) /                                     \
            (edgeX * edgeX + edgeY * edgeY + edgeZ * edgeZ);                                      \
        nearY = edgeY * t;                                                                        \
        projX = edgeX * t;                                                                        \
        projZ = edgeZ * t;                                                                        \
        nearY = (p).y - nearY;                                                                    \
        nearX = (p).x - projX;                                                                    \
        nearZ = (p).z - projZ;                                                                    \
        nearSq = nearX * nearX + nearY * nearY + nearZ * nearZ;                                   \
        if (nearSq > radiusSq && nearSq < nearX * (r).x + nearY * (r).y + nearZ * (r).z) {        \
            return 0;                                                                             \
        }                                                                                         \
    }

/* RtIntersectionSphereTriangle: whether the sphere touches the triangle v0 v1 v2. The triangle's
 * unit normal and the signed distance of the centre from its plane are returned through
 * `normal` and `distance`. */
RwBool fn_8047B720(const R5Sphere *sphere, const RwV3d *v0, const RwV3d *v1, const RwV3d *v2, RwV3d *normal,
                   f32 *distance) {
    RwV3d a;
    RwV3d b;
    RwV3d c;
    f32 dist;
    f32 radiusSq;
    f32 aSq;
    f32 bSq;
    f32 cSq;

    a.x = v0->x - sphere->center.x;
    a.y = v0->y - sphere->center.y;
    a.z = v0->z - sphere->center.z;
    b.x = v1->x - sphere->center.x;
    b.y = v1->y - sphere->center.y;
    b.z = v1->z - sphere->center.z;
    c.x = v2->x - sphere->center.x;
    c.y = v2->y - sphere->center.y;
    c.z = v2->z - sphere->center.z;
    R5AXISTEST(x)
    R5AXISTEST(y)
    R5AXISTEST(z)
    {
        RwV3d e1;
        RwV3d e2;
        f32 lengthSq;
        f32 scale;

        e1.x = v1->x - v0->x;
        e1.y = v1->y - v0->y;
        e1.z = v1->z - v0->z;
        e2.x = v2->x - v0->x;
        e2.y = v2->y - v0->y;
        e2.z = v2->z - v0->z;
        normal->x = e1.y * e2.z - e1.z * e2.y;
        normal->y = e1.z * e2.x - e1.x * e2.z;
        normal->z = e1.x * e2.y - e1.y * e2.x;
        R5LENGTHSQ(lengthSq, *normal)
        if (lengthSq <= 0.0f) {
            return 0;
        }
        scale = fn_80482394(lengthSq);
        normal->x *= scale;
        normal->y *= scale;
        normal->z *= scale;
    }
    dist = R5DOT(a, *normal);
    if (dist < -sphere->radius || dist > sphere->radius) {
        return 0;
    }
    *distance = -dist;
    radiusSq = sphere->radius * sphere->radius;
    R5LENGTHSQ(aSq, a)
    if (aSq <= radiusSq) {
        return 1;
    }
    R5LENGTHSQ(bSq, b)
    if (bSq <= radiusSq) {
        return 1;
    }
    R5LENGTHSQ(cSq, c)
    if (cSq <= radiusSq) {
        return 1;
    }
    if (aSq < bSq) {
        if (cSq < aSq) {
            if (R5DOT(c, a) > cSq && R5DOT(c, b) > cSq) {
                return 0;
            }
        } else if (R5DOT(a, b) > aSq && R5DOT(a, c) > aSq) {
            return 0;
        }
    } else if (cSq < bSq) {
        if (R5DOT(c, a) > cSq && R5DOT(c, b) > cSq) {
            return 0;
        }
    } else if (R5DOT(b, a) > bSq && R5DOT(b, c) > bSq) {
        return 0;
    }
    R5EDGETEST_FIRST(a, b, c)
    R5EDGETEST(b, c, a)
    R5EDGETEST(c, a, b)
    return 1;
}

/* An axis-aligned bounding box: its upper and lower corners. */
typedef struct R5BBox {
    RwV3d sup;
    RwV3d inf;
} R5BBox;

/* The outcode of a point against the box: a bit for each face plane it lies beyond. */
#define R5OUTCODE(v)                                                                              \
    ((((v)->x > box->sup.x) ? 1 : (((v)->x < box->inf.x) ? 2 : 0)) |                              \
     (((v)->y > box->sup.y) ? 4 : (((v)->y < box->inf.y) ? 8 : 0)) |                              \
     (((v)->z > box->sup.z) ? 16 : (((v)->z < box->inf.z) ? 32 : 0)))

/* Whether the edge (from p, along d) crosses the face of the box whose plane is `off.a` away
 * from p (`off` is p - sup or p - inf) inside the face: the crossing's other two coordinates are
 * compared with the face's edges, multiplied through by d.a instead of divided. */
#define R5FACETEST(off, a, b, c)                                                                  \
    {                                                                                             \
        f32 cross = off.a * d.b;                                                                  \
                                                                                                  \
        if (d.a < 0.0f) {                                                                         \
            if (cross < s.b * d.a && cross > i.b * d.a) {                                         \
                cross = off.a * d.c;                                                              \
                if (cross < s.c * d.a && cross > i.c * d.a) {                                     \
                    return 1;                                                                     \
                }                                                                                 \
            }                                                                                     \
        } else if (cross > s.b * d.a && cross < i.b * d.a) {                                      \
            cross = off.a * d.c;                                                                  \
            if (cross > s.c * d.a && cross < i.c * d.a) {                                         \
                return 1;                                                                         \
            }                                                                                     \
        }                                                                                         \
    }

/* Whether the edge p-q passes through the box, unless both ends are beyond one face. */
#define R5EDGEBOXTEST(p, q, codeP, codeQ)                                                         \
    if (!((codeP) & (codeQ))) {                                                                   \
        s32 crossed = (codeP) ^ (codeQ);                                                          \
        RwV3d d;                                                                                  \
        RwV3d i;                                                                                  \
        RwV3d s;                                                                                  \
                                                                                                  \
        d.x = (q)->x - (p)->x;                                                                    \
        d.y = (q)->y - (p)->y;                                                                    \
        d.z = (q)->z - (p)->z;                                                                    \
        i.x = (p)->x - box->inf.x;                                                                \
        i.y = (p)->y - box->inf.y;                                                                \
        i.z = (p)->z - box->inf.z;                                                                \
        s.x = (p)->x - box->sup.x;                                                                \
        s.y = (p)->y - box->sup.y;                                                                \
        s.z = (p)->z - box->sup.z;                                                                \
        if (crossed & 1) R5FACETEST(s, x, y, z)                                                   \
        if (crossed & 2) R5FACETEST(i, x, y, z)                                                   \
        if (crossed & 4) R5FACETEST(s, y, z, x)                                                   \
        if (crossed & 8) R5FACETEST(i, y, z, x)                                                   \
        if (crossed & 16) R5FACETEST(s, z, x, y)                                                  \
        if (crossed & 32) R5FACETEST(i, z, x, y)                                                  \
    }

/* RtIntersectionBBoxTriangle: whether the triangle v0 v1 v2 touches the box: a vertex inside it,
 * an edge through one of its faces, or the box's diagonal facing the triangle through the
 * triangle. */
RwBool fn_8047BDD0(const R5BBox *box, const RwV3d *v0, const RwV3d *v1, const RwV3d *v2) {
    s32 code0;
    s32 code1;
    s32 code2;

    code0 = R5OUTCODE(v0);
    if (code0 == 0) {
        return 1;
    }
    code1 = R5OUTCODE(v1);
    if (code1 == 0) {
        return 1;
    }
    code2 = R5OUTCODE(v2);
    if (code2 == 0) {
        return 1;
    }
    if (code0 & code1 & code2) {
        return 0;
    }
    R5EDGEBOXTEST(v0, v1, code0, code1)
    R5EDGEBOXTEST(v0, v2, code0, code2)
    R5EDGEBOXTEST(v1, v2, code1, code2)
    {
        RwV3d e1;
        RwV3d e2;
        RwV3d n;
        RwV3d dir;
        RwV3d org;
        f32 den;
        f32 num;

        e1.x = v1->x - v0->x;
        e1.y = v1->y - v0->y;
        e1.z = v1->z - v0->z;
        e2.x = v2->x - v0->x;
        e2.y = v2->y - v0->y;
        e2.z = v2->z - v0->z;
        n.x = e1.y * e2.z - e1.z * e2.y;
        n.y = e1.z * e2.x - e1.x * e2.z;
        n.z = e1.x * e2.y - e1.y * e2.x;
        dir.x = box->sup.x - box->inf.x;
        org.x = box->inf.x - v0->x;
        if ((R5REALBITS(n.x) ^ R5REALBITS(n.y)) < 0) {
            dir.y = box->inf.y - box->sup.y;
            org.y = box->sup.y - v0->y;
        } else {
            dir.y = box->sup.y - box->inf.y;
            org.y = box->inf.y - v0->y;
        }
        if ((R5REALBITS(n.x) ^ R5REALBITS(n.z)) < 0) {
            dir.z = box->inf.z - box->sup.z;
            org.z = box->sup.z - v0->z;
        } else {
            dir.z = box->sup.z - box->inf.z;
            org.z = box->inf.z - v0->z;
        }
        den = -R5DOT(dir, n);
        num = R5DOT(org, n);
        if (den < 0.0f) {
            if (0.0f > num && num > den) {
                RwV3d c;
                f32 u;
                f32 v;

                c.x = org.y * dir.z - org.z * dir.y;
                c.y = org.z * dir.x - org.x * dir.z;
                c.z = org.x * dir.y - org.y * dir.x;
                u = R5DOT(e2, c);
                if (0.0f > u && u > den) {
                    v = -R5DOT(e1, c);
                    if (0.0f > v && u + v > den) {
                        return 1;
                    }
                }
            }
        } else if (0.0f < num && num < den) {
            RwV3d c;
            f32 u;
            f32 v;

            c.x = org.y * dir.z - org.z * dir.y;
            c.y = org.z * dir.x - org.x * dir.z;
            c.z = org.x * dir.y - org.y * dir.x;
            u = R5DOT(e2, c);
            if (0.0f < u && u < den) {
                v = -R5DOT(e1, c);
                if (0.0f < v && u + v < den) {
                    return 1;
                }
            }
        }
    }
    return 0;
}
