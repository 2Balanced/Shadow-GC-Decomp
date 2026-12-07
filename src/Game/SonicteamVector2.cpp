/* The game's two-component vector routines (UnkVec2f_8000A9E8, Game/MathTypes.h): sum, difference, scaling,
 * length, normalization, dot product, and the zero vector built when the game starts. Other units
 * call them by their fn_ names, so they keep them; the file name is invented and everything here
 * is named from what the code does. Definitions are in reverse address order (deferred inlining
 * emits functions last-defined first). */
#include "Game/MathTypes.h"
#include <dolphin/types.h>

extern "C" {
float fn_8000FEE4(float x); /* square root */

UnkVec2f_8000A9E8 fn_8040CBF8(const UnkVec2f_8000A9E8 *a, const UnkVec2f_8000A9E8 *b);
UnkVec2f_8000A9E8 fn_8040CC1C(const UnkVec2f_8000A9E8 *v, float scale);
UnkVec2f_8000A9E8 fn_8040CC38(const UnkVec2f_8000A9E8 *a, const UnkVec2f_8000A9E8 *b);
void fn_8040CC5C(UnkVec2f_8000A9E8 *v);
void fn_8040CC6C(UnkVec2f_8000A9E8 *v);
float fn_8040CCD4(const UnkVec2f_8000A9E8 *v);
float fn_8040CCEC(const UnkVec2f_8000A9E8 *v);
float fn_8040CD20(const UnkVec2f_8000A9E8 *a, const UnkVec2f_8000A9E8 *b);
void fn_8040CD3C(UnkVec2f_8000A9E8 *v, const UnkVec2f_8000A9E8 *value);
}

UnkVec2f_8000A9E8 lbl_805F1358(0.0f, 0.0f);

void fn_8040CD3C(UnkVec2f_8000A9E8 *v, const UnkVec2f_8000A9E8 *value) {
    v->x += value->x;
    v->y += value->y;
}

float fn_8040CD20(const UnkVec2f_8000A9E8 *a, const UnkVec2f_8000A9E8 *b) {
    return a->x * b->x + a->y * b->y;
}

float fn_8040CCEC(const UnkVec2f_8000A9E8 *v) {
    return fn_8000FEE4(v->x * v->x + v->y * v->y);
}

float fn_8040CCD4(const UnkVec2f_8000A9E8 *v) {
    return v->x * v->x + v->y * v->y;
}

void fn_8040CC6C(UnkVec2f_8000A9E8 *v) {
    float length = fn_8040CCEC(v);
    if (length < 0.000001f) {
        *v = lbl_805F1358;
    } else {
        v->x /= length;
        v->y /= length;
    }
}

void fn_8040CC5C(UnkVec2f_8000A9E8 *v) {
    v->x = v->y = 0.0f;
}

UnkVec2f_8000A9E8 fn_8040CC38(const UnkVec2f_8000A9E8 *a, const UnkVec2f_8000A9E8 *b) {
    return UnkVec2f_8000A9E8(a->x + b->x, a->y + b->y);
}

UnkVec2f_8000A9E8 fn_8040CC1C(const UnkVec2f_8000A9E8 *v, float scale) {
    return UnkVec2f_8000A9E8(v->x * scale, v->y * scale);
}

UnkVec2f_8000A9E8 fn_8040CBF8(const UnkVec2f_8000A9E8 *a, const UnkVec2f_8000A9E8 *b) {
    return UnkVec2f_8000A9E8(a->x - b->x, a->y - b->y);
}
