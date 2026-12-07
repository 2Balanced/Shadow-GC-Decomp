#ifndef GAME_QUATERNION_H
#define GAME_QUATERNION_H

#include <dolphin/types.h>

/* A quaternion of four floats (x, y, z, w; name invented, as Vec3f's is). Its copy constructor is
 * out of line (0x801B1DD4). The operators are inline functions in the original that the game
 * calls out of line: their one copy is ThrowBomb's (0x8020B9C8 and 0x8020B9F4), and another unit
 * (0x8028B5AC) calls the same copies. */
struct UnkQuatf_801B1DD4 {
    UnkQuatf_801B1DD4() {}
    UnkQuatf_801B1DD4(float x_, float y_, float z_, float w_) : x(x_), y(y_), z(z_), w(w_) {}
    /* 0x801B1DD4 */
    UnkQuatf_801B1DD4(const UnkQuatf_801B1DD4 &q);

    float x;
    float y;
    float z;
    float w;
};

/* q * scale, a * b (the product of two quaternions), q += value and q made unit length
 * (behaviour inferred). The first two store their result through their first argument. */
extern "C" {
void fn_8040C924(UnkQuatf_801B1DD4 *result, const UnkQuatf_801B1DD4 *q, float scale);
void fn_8040CA10(UnkQuatf_801B1DD4 *result, const UnkQuatf_801B1DD4 *a, const UnkQuatf_801B1DD4 *b);
void fn_8040CAB4(UnkQuatf_801B1DD4 *q, const UnkQuatf_801B1DD4 *value);
void fn_8040C958(UnkQuatf_801B1DD4 *q);
}

/* fn_8040C924 and fn_8040CA10 called as returning their result by value. */
typedef UnkQuatf_801B1DD4 (*QuatScaleFn)(const UnkQuatf_801B1DD4 *q, float scale);
typedef UnkQuatf_801B1DD4 (*QuatMultiplyFn)(const UnkQuatf_801B1DD4 *a, const UnkQuatf_801B1DD4 *b);

/* The calls behind the operators (names inferred). The operators call them as inline functions,
 * which keeps the operators themselves out of line, as in retail. */
inline UnkQuatf_801B1DD4 ScaleQuat(const UnkQuatf_801B1DD4 &q, float scale) {
    return ((QuatScaleFn)fn_8040C924)(&q, scale);
}

inline UnkQuatf_801B1DD4 MultiplyQuat(const UnkQuatf_801B1DD4 &a, const UnkQuatf_801B1DD4 &b) {
    return ((QuatMultiplyFn)fn_8040CA10)(&a, &b);
}

inline UnkQuatf_801B1DD4 operator*(const UnkQuatf_801B1DD4 &q, float scale) {
    return ScaleQuat(q, scale);
}

inline UnkQuatf_801B1DD4 operator*(const UnkQuatf_801B1DD4 &a, const UnkQuatf_801B1DD4 &b) {
    return MultiplyQuat(a, b);
}

#endif
