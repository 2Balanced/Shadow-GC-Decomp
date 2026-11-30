#ifndef SHADOW_GAME_VECTOR3_H
#define SHADOW_GAME_VECTOR3_H

#include "Game/MathTypes.h"
#include "size_assert.h"

/* The game's three-float vector class (the class's own name is not known; "Vector3" follows the
 * effect commands EffCmdVector3Exec, whose names RTTI gives). Vec3f in Game/MathTypes.h is the same
 * three floats without the class's copy semantics, and most units still spell the class's
 * out-of-line functions as the C functions fn_800091EC, fn_800091D0, fn_80008E1C and fn_800091A4
 * (see the transitional aliases in Game/MathTypes.h).
 *
 * What retail shows (docs/research-notes.md, "The vector class (wave 44)"):
 * - The copy constructor (0x800091EC) and the assignment (0x800091D0) are inline members that are
 *   never expanded: under "-inline level=1" a function whose body calls another inline function is
 *   called out of line, and both go through an inline setter. Each unit that uses them gets a weak
 *   copy, which the link folds into the first one (Game/CameraModeMtnViewer.cpp, the first game
 *   unit). They are written that way here, so a copy made by the compiler (a by-value argument or
 *   return, a member copy, a bound value) is the same call retail has, and a class with a vector
 *   member gets an implicit copy constructor that is itself kept out of line, as retail's are.
 * - The component constructor (0x80008E1C) is an ordinary inline member: expanded in place, and
 *   called out of line only where the level limit says so (as an argument of an inline call).
 * - The product with a float (0x800091A4) is an inline function around the library's scaling
 *   routine fn_8040CDA8, called out of line in the same circumstances.
 * - The default constructor does nothing and is expanded everywhere. */
struct Vector3 {
    Vector3() {}
    Vector3(float x_, float y_, float z_) : x(x_), y(y_), z(z_) {}
    Vector3(const Vector3 &from) {
        Set(from.x, from.y, from.z);
    }
    Vector3 &operator=(const Vector3 &from) {
        Set(from.x, from.y, from.z);
        return *this;
    }

    /* (name inferred) */
    void Set(float x_, float y_, float z_) {
        x = x_;
        y = y_;
        z = z_;
    }

    float x;
    float y;
    float z;
};
SIZE_ASSERT(Vector3, 0xC);

/* vector * scale (operator inferred: retail has an inline function that hands its arguments to
 * fn_8040CDA8 unchanged). Units declare fn_8040CDA8 for themselves, and GC/2.7 refuses a second
 * declaration of an extern "C" function with other types; so it is declared here the way most of
 * them have it, on Vec3f, and called through a cast. A unit that declares it otherwise changes
 * its own declaration when it starts to include this header. */
extern "C" Vec3f fn_8040CDA8(const Vec3f *vector, float scale);
inline Vector3 operator*(const Vector3 &vector, float scale) {
    return ((Vector3 (*)(const Vector3 *, float))fn_8040CDA8)(&vector, scale);
}

/* A plain vector seen as the class (same layout), for code that still holds a Vec3f. */
inline const Vector3 &AsVector3(const Vec3f &v) {
    return *reinterpret_cast<const Vector3 *>(&v);
}
inline Vector3 &AsVector3(Vec3f &v) {
    return *reinterpret_cast<Vector3 *>(&v);
}

/* The class as the routines declared with Vec3f take it. */
inline const Vec3f *AsVec3f(const Vector3 &v) {
    return reinterpret_cast<const Vec3f *>(&v);
}
inline Vec3f *AsVec3f(Vector3 &v) {
    return reinterpret_cast<Vec3f *>(&v);
}

#endif
