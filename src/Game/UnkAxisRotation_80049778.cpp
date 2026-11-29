/* Rotation matrices about an axis (file and function meanings inferred), which many units call by
 * their fn_ names: one returned by value and one written through the matrix's element accessor.
 * The unit is split by its .sdata2 (1.0 and 0.0, after the previous unit's own 0.0). Definitions
 * are in reverse address order (deferred inlining emits functions last-defined first).
 *
 * fn_80049778 returns its matrix built by a constructor from its twelve values, the shape of
 * Game/SonicteamMatrix.cpp and Game/SonicUSAEuler.cpp: the elements are then computed as the
 * constructor's arguments, which gives retail's schedule (wave 42,
 * probes/Game_UnkAxisRotation_80049778_W42.py). Stored element by element through the matrix
 * pointer, GC/2.7 scheduled y * z earlier than retail (about 21 shapes in waves 39 to 41, 11 rows
 * or more). */

#include "Game/MathTypes.h"
#include <cmath>
#include <dolphin/types.h>

extern "C" {
/* A matrix element by column and row. */
float &fn_8040C17C(Mtx34f *m, int column, int row);
}

/* Sets m to the rotation by angle about axis (a unit vector). */
extern "C" void fn_800498A0(Mtx34f *m, const Vec3f *axis, float angle) {
    float x = axis->x;
    float y = axis->y;
    float z = axis->z;
    float s = std::sin(angle);
    float c = std::cos(angle);
    float t = 1.0f - c;
    fn_8040C17C(m, 0, 0) = t * (x * x) + c;
    fn_8040C17C(m, 1, 0) = t * (x * y) + z * s;
    fn_8040C17C(m, 2, 0) = t * (z * x) - y * s;
    fn_8040C17C(m, 0, 1) = t * (x * y) - z * s;
    fn_8040C17C(m, 1, 1) = t * (y * y) + c;
    fn_8040C17C(m, 2, 1) = t * (y * z) + x * s;
    fn_8040C17C(m, 0, 2) = t * (z * x) + y * s;
    fn_8040C17C(m, 1, 2) = t * (y * z) - x * s;
    fn_8040C17C(m, 2, 2) = t * (z * z) + c;
    fn_8040C17C(m, 0, 3) = 0.0f;
    fn_8040C17C(m, 1, 3) = 0.0f;
    fn_8040C17C(m, 2, 3) = 0.0f;
}

/* A matrix built from its twelve values (as in Game/SonicteamMatrix.cpp; struct name invented). */
struct UnkMatrixValues_80049778 : public Mtx34f {
    UnkMatrixValues_80049778(float m00, float m01, float m02, float m03, float m10, float m11, float m12,
                             float m13, float m20, float m21, float m22, float m23) {
        values[0][0] = m00;
        values[0][1] = m01;
        values[0][2] = m02;
        values[0][3] = m03;
        values[1][0] = m10;
        values[1][1] = m11;
        values[1][2] = m12;
        values[1][3] = m13;
        values[2][0] = m20;
        values[2][1] = m21;
        values[2][2] = m22;
        values[2][3] = m23;
    }
};

/* The rotation by angle about axis (a unit vector; callers take it as a return value). */
extern "C" UnkMatrixValues_80049778 fn_80049778(const Vec3f *axis, float angle) {
    float x = axis->x;
    float y = axis->y;
    float z = axis->z;
    float s = std::sin(angle);
    float c = std::cos(angle);
    float t = 1.0f - c;
    return UnkMatrixValues_80049778(t * (x * x) + c, t * (x * y) - z * s, t * (z * x) + y * s, 0.0f,
                                    t * (x * y) + z * s, t * (y * y) + c, t * (y * z) - x * s, 0.0f,
                                    t * (z * x) - y * s, t * (y * z) + x * s, t * (z * z) + c, 0.0f);
}
