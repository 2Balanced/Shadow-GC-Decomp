/* Half-float key tracks (no class with RTTI; file name and all names inferred). A track walks a
 * stream of keys packed as 16-bit words: a header word (the key's frame in bits 0-13, bit 14 set
 * when the key before it has no out tangent, bit 15 set when this key has none, so that its out
 * tangent repeats its in tangent), then the in tangent, the out tangent (if present) and the
 * value, each as a half float. A track keeps the two keys around the current time and moves its
 * cursor forwards or backwards, one key at a time, as the time moves; between two keys it uses
 * the Hermite functions of the shared state, and before the first or after the last key it holds
 * or extends the end key linearly. The shared state holds the time and the playback speed, whose
 * sign decides in which direction a track starts.
 * The unit was built with C++ exceptions on (its functions have extab entries). Definitions are
 * in reverse address order (deferred inlining emits functions last-defined first).
 * Matched in wave 50: the Hermite function fn_80415530 reads the four key values into named locals
 * (p0, m0, m1, p1) declared after the basis values and ahead of the factors, in the order written
 * there. tools/colsim.py on the traced graph showed why: retail colours next->m_in (f0) before
 * every temporary, which a value only gets as a low-numbered local of high degree (skipped by the
 * first simplification pass), and the other three loads late (f10 to f12); with the loads as
 * temporaries no declaration order of the other locals could give that. A search over the
 * declaration orders with the four loads named (build-free, on the simulator) found four orders,
 * and each compiles to retail (probes/Game_MotionHalfKeyTrack_W50.py); the orders that read
 * more naturally (p0, p1, m0, m1 first) do not (18 to 53 rows).
 * The notes below record the earlier attempts.
 * fn_80414120 and fn_804142B0 match since wave 47 (see the Wave 47 note below and MoveBack_).
 * Matched in wave 39: fn_8041575C keeps its four copies in load-store order because its parameter
 * points to non-const (through a pointer to const GC/2.7 hoists the loads above the stores), and
 * fn_804156D8 has retail's float registers with its locals declared at the top in the order
 * written there: the scratch float registers go to the locals in declaration order, so inv2, b
 * and inv have to be the last three, in that order.
 * fn_80415530 does not follow from that alone: over about 25,000 declaration orders of its twelve
 * locals (probes/Game_MotionHalfKeyTrack_R3.py: random orders, a hill climb, every order two moves
 * from the best) the best is 41 rows of 71, with retail's saved registers (b f31, inv f30,
 * inv2 f29, c6 f28) but s in f0 for retail's f13; the function is left as it was (48 rows).
 * Wave 43 (probes/Game_MotionHalfKeyTrack_W43.py): the time parameter declared at any place among
 * the pointer parameters (the EABI keeps it in f1) changes nothing. The wave-43 pragma sweep
 * (probes/Game_MotionHalfKeyTrack_W43p.py: each of opt_common_subs, opt_loop_invariants,
 * opt_lifetimes, opt_pointer_analysis on, opt_propagation, opt_strength_reduction,
 * opt_dead_assignments, scheduling and peephole around fn_80415530, eleven pairs, the whole-file
 * forms) leaves it at 52 rows or more (dead assignments off 52 of the 56 measured, propagation
 * off 74, scheduling off 72; the others do not change its code).
 * Wave 45 (probes/Game_MotionHalfKeyTrack_W45.py): with s written as the parameter itself
 * (`time -= prev->m_time;`, time used for s) the register-blind score is 0, which s as a local
 * never gave (38): retail's s is probably the parameter. The registers stay off: 48 rows in the
 * present order, and 3300 orders of the nineteen locals declared at the top on top of it (random
 * orders plus a hill climb, tools/shapesearch.py -m hoist,decl --climb) give 41 at best, as
 * before. */
/* Wave 47 (agent g1, probes/Game_MotionHalfKeyTrack_W47g1.py to _W47g1c.py): GC/2.7 emits the weak
 * copy of an inline function right after the first emitted function that calls it (fn_80413B30),
 * whatever the definition order, so the two key walkers could not stay inline functions. They are
 * ordinary functions whose body is an expanded inline (MoveBack_, MoveForward_): the inline's
 * early return gives retail's branch over a dead jump, and the functions keep their places. That
 * takes two levels of inlining (the walkers expand HalfToFloat), hence the file-wide
 * `#pragma inline_depth(2)`, which changes no other function. The cursor, index, next pointer and
 * header are the functions' own locals passed by reference: as the inline's locals they were
 * numbered above HalfToFloat's parameters and lost the volatile registers retail gives them
 * (35 and 15 rows; tools/colsim.py). fn_80415530: with s as the parameter itself (48 rows), a
 * colouring simulator shows that no declaration order of the twelve locals gives retail's float
 * registers (24 of 50 values wrong at best); the temporaries' numbering (expression shapes) would
 * have to change too. */
/* Two levels of inlining for fn_80414120 and fn_804142B0 (see the Wave 47 note above). */
#pragma inline_depth(2)
/* fn_8041575C takes a pointer to non-const here (see Game/MotionHalfKeyTrack.h). */
#define MOTIONHALFKEYTRACK_IMPL
#include <dolphin/types.h>
#include <string.h>
#include "Game/MotionHalfKeyTrack.h"
#include "size_assert.h"

typedef float (*HalfKeyEvalFn)(const HalfKey *prev, const HalfKey *next, float time);
typedef void (*HalfKeyEvalBothFn)(float *value, float *slope, const HalfKey *prev,
                                  const HalfKey *next, float time);

/* The state shared by all tracks. */
struct HalfKeyState {
    /* 0x00 */ float field_0x0;
    /* 0x04 */ float field_0x4;
    /* 0x08 */ float m_speed;
    /* 0x0C */ float m_time;
    /* 0x10 */ u32 field_0x10;
    /* 0x14 */ HalfKeyEvalFn m_value;
    /* 0x18 */ HalfKeyEvalFn m_slope;
    /* 0x1C */ HalfKeyEvalBothFn m_valueAndSlope;
};
SIZE_ASSERT(HalfKeyState, 0x20);

HalfKeyState lbl_805E12C0;

/* A half float (1 sign, 5 exponent, 10 mantissa bits) as a float; 0 stays 0. */
inline float HalfToFloat(u16 half) {
    float result = 0.0f;
    if (half != 0) {
        *(u32 *)&result = ((half & 0x8000) << 16) | (((half & 0x7FFF) << 13) + 0x38000000);
    } else {
        return result;
    }
    return result;
}

/* Decodes the key at words into key; next is left after it. */
#define READ_KEY(key, words, next, header)                                                         \
    header = (words)[0];                                                                           \
    next = (words) + 2;                                                                            \
    (key).m_time = (header & 0x3FFF);                                                              \
    (key).m_in = HalfToFloat((words)[1]);                                                          \
    (key).m_out = (header & 0x8000) ? (key).m_in : HalfToFloat(*next++);                           \
    (key).m_value = HalfToFloat(*next++);

/* The number of words of the key before the one with this header word. */
#define PREV_KEY_SIZE(header) ((header & 0x4000) ? 3 : 4)

extern "C" {
void fn_80413B30(HalfKeyTrack *track);
void fn_80414120(HalfKeyTrack *track);
void fn_804142B0(HalfKeyTrack *track);
void fn_80415530(float *value, float *slope, const HalfKey *prev, const HalfKey *next, float time);
float fn_8041564C(const HalfKey *prev, const HalfKey *next, float time);
float fn_804156D8(const HalfKey *prev, const HalfKey *next, float time);
}

/* Resets the shared state to the Hermite functions. */
extern "C" void fn_80415784(void) {
    memset(&lbl_805E12C0, 0, sizeof(HalfKeyState));
    lbl_805E12C0.m_value = fn_804156D8;
    lbl_805E12C0.m_slope = fn_8041564C;
    lbl_805E12C0.m_valueAndSlope = fn_80415530;
    lbl_805E12C0.field_0x10 = 0;
}

/* Sets the first four words of the shared state. */
extern "C" void fn_8041575C(float *params) {
    lbl_805E12C0.field_0x0 = params[0];
    lbl_805E12C0.field_0x4 = params[1];
    lbl_805E12C0.m_speed = params[2];
    lbl_805E12C0.m_time = params[3];
}

/* The Hermite value between two keys. */
extern "C" float fn_804156D8(const HalfKey *prev, const HalfKey *next, float time) {
    float h00, h01, h10, h11;
    float s;
    float len;
    float s2;
    float s3;
    float a;
    float d;
    float c;
    float inv2;
    float b;
    float inv;
    s = time - prev->m_time;
    len = next->m_time - prev->m_time;
    inv = 1.0f / len;
    s2 = s * s;
    inv2 = inv * inv;
    s3 = s2 * s;
    a = inv2 * s3;
    b = s2 * inv;
    d = 2.0f * a * inv;
    c = 3.0f * s2 * inv2;
    h11 = a - b;
    h10 = s + (h11 - b);
    h00 = 1.0f + (d - c);
    h01 = -d + c;
    return prev->m_value * h00 + next->m_value * h01 + prev->m_out * h10 + next->m_in * h11;
}


/* The Hermite slope between two keys. */
extern "C" float fn_8041564C(const HalfKey *prev, const HalfKey *next, float time) {
    float h00, h01, h10, h11;
    float s = time - prev->m_time;
    float s2 = s * s;
    float inv = 1.0f / (next->m_time - prev->m_time);
    float inv2 = inv * inv;
    float c = 6.0f * s2 * inv2 * inv;
    float d = 6.0f * s * inv2;
    float b = 3.0f * s2 * inv2;
    float f = 2.0f * s * inv;
    h00 = c - d;
    h01 = -c + d;
    h11 = b - f;
    h10 = 1.0f + (h11 - f);
    return prev->m_value * h00 + next->m_value * h01 + prev->m_out * h10 + next->m_in * h11;
}

/* The Hermite value and slope between two keys (the key values read into locals first; see the
 * file comment for the declaration order). */
extern "C" void fn_80415530(float *value, float *slope, const HalfKey *prev, const HalfKey *next,
                            float time) {
    float h00, h01, h10, h11;
    float dh00, dh01, dh10, dh11;
    float p0 = prev->m_value;
    float m0 = prev->m_out;
    float m1 = next->m_in;
    float p1 = next->m_value;
    float s;
    float a;
    float d;
    float c;
    float b;
    float s2;
    float inv;
    float inv2;
    float c6;
    float d6;
    float f;
    float s3;
    s = time - prev->m_time;
    s2 = s * s;
    inv = 1.0f / (next->m_time - prev->m_time);
    inv2 = inv * inv;
    s3 = s2 * s;
    a = inv2 * s3;
    b = s2 * inv;
    d = 2.0f * a * inv;
    c = 3.0f * s2 * inv2;
    c6 = 6.0f * s2 * inv2 * inv;
    d6 = 6.0f * s * inv2;
    f = 2.0f * s * inv;
    h11 = a - b;
    h10 = s + (h11 - b);
    h00 = 1.0f + (d - c);
    h01 = -d + c;
    dh00 = c6 - d6;
    dh01 = -c6 + d6;
    dh11 = c - f;
    dh10 = 1.0f + (dh11 - f);
    *value = p0 * h00 + p1 * h01 + m0 * h10 + m1 * h11;
    *slope = p0 * dh00 + p1 * dh01 + m0 * dh10 + m1 * dh11;
}

/* The value of a track at the time, moving forwards. */
extern "C" float fn_8041525C(HalfKeyTrack *track) {
    HalfKey *prev = &track->m_prev;
    HalfKey *nextKey = &track->m_next;
    u32 flags = track->m_flags;
    u16 *words = track->m_cursor;
    s16 index = track->m_index;
    s16 count = track->m_count;
    u16 *next;
    u16 header;
    float out;

    if (flags & 1) {
        return track->m_value;
    }
    if (lbl_805E12C0.m_time < 0.0001f + prev->m_time) {
        return prev->m_value;
    }
    if (lbl_805E12C0.m_time < nextKey->m_time - 0.0001f) {
        if (flags & 8) {
            return track->m_value;
        }
        return lbl_805E12C0.m_value(prev, nextKey, lbl_805E12C0.m_time);
    }
    if (lbl_805E12C0.m_time < 0.0001f + nextKey->m_time) {
        return nextKey->m_value;
    }
    while (index < count) {
        *prev = *nextKey;
        READ_KEY(*nextKey, words, next, header);
        words = next;
        index++;
        if (lbl_805E12C0.m_time < 0.0001f + nextKey->m_time) {
            track->m_index = index;
            track->m_cursor = next;
            track->m_flags &= ~1;
            if (lbl_805E12C0.m_time < nextKey->m_time - 0.0001f) {
                if (0.0f == prev->m_out && 0.0f == nextKey->m_in &&
                    prev->m_value == nextKey->m_value) {
                    track->m_flags |= 8;
                    return track->m_value = nextKey->m_value;
                }
                track->m_flags &= ~8;
                return lbl_805E12C0.m_value(prev, nextKey, lbl_805E12C0.m_time);
            }
            return nextKey->m_value;
        }
    }
    track->m_index = index;
    track->m_cursor = words;
    out = nextKey->m_out;
    if (0.0f == out) {
        track->m_flags |= 1;
        return track->m_value = nextKey->m_value;
    }
    return nextKey->m_value + out * (lbl_805E12C0.m_time - nextKey->m_time);
}

/* The slope of a track at the time, moving forwards. */
extern "C" float fn_80414FD0(HalfKeyTrack *track) {
    HalfKey *prev = &track->m_prev;
    HalfKey *nextKey = &track->m_next;
    u16 *words = track->m_cursor;
    s16 index = track->m_index;
    s16 count = track->m_count;
    u16 *next;
    u16 header;

    if (track->m_flags & 2) {
        return track->m_slope;
    }
    if (lbl_805E12C0.m_time < 0.0001f + prev->m_time) {
        if (lbl_805E12C0.m_time < prev->m_time - 0.0001f) {
            return prev->m_in;
        }
        return 0.5f * (prev->m_in + prev->m_out);
    }
    if (lbl_805E12C0.m_time < nextKey->m_time - 0.0001f) {
        return lbl_805E12C0.m_slope(prev, nextKey, lbl_805E12C0.m_time);
    }
    if (lbl_805E12C0.m_time < 0.0001f + nextKey->m_time) {
        return 0.5f * (nextKey->m_in + nextKey->m_out);
    }
    while (index < count) {
        *prev = *nextKey;
        READ_KEY(*nextKey, words, next, header);
        words = next;
        index++;
        if (lbl_805E12C0.m_time < 0.0001f + nextKey->m_time) {
            track->m_index = index;
            track->m_cursor = next;
            track->m_flags &= ~2;
            if (lbl_805E12C0.m_time < nextKey->m_time - 0.0001f) {
                return lbl_805E12C0.m_slope(prev, nextKey, lbl_805E12C0.m_time);
            }
            return 0.5f * (nextKey->m_in + nextKey->m_out);
        }
    }
    track->m_index = index;
    track->m_cursor = words;
    track->m_flags |= 2;
    return track->m_slope = nextKey->m_out;
}

/* The value and the slope of a track at the time, moving forwards. */
extern "C" void fn_80414CBC(float *value, float *slope, HalfKeyTrack *track) {
    HalfKey *prev = &track->m_prev;
    HalfKey *nextKey = &track->m_next;
    u16 *words = track->m_cursor;
    s16 index = track->m_index;
    s16 count = track->m_count;
    u16 *next;
    u16 header;
    float out;

    if (track->m_flags & 4) {
        *value = track->m_value;
        *slope = track->m_slope;
        return;
    }
    if (lbl_805E12C0.m_time < 0.0001f + prev->m_time) {
        *value = prev->m_value;
        if (lbl_805E12C0.m_time < prev->m_time - 0.0001f) {
            *slope = prev->m_in;
        } else {
            *slope = 0.5f * (prev->m_in + prev->m_out);
        }
        return;
    }
    if (lbl_805E12C0.m_time < nextKey->m_time - 0.0001f) {
        lbl_805E12C0.m_valueAndSlope(value, slope, prev, nextKey, lbl_805E12C0.m_time);
        return;
    }
    if (lbl_805E12C0.m_time < 0.0001f + nextKey->m_time) {
        *value = nextKey->m_value;
        *slope = 0.5f * (nextKey->m_in + nextKey->m_out);
        return;
    }
    while (index < count) {
        *prev = *nextKey;
        READ_KEY(*nextKey, words, next, header);
        words = next;
        index++;
        if (lbl_805E12C0.m_time < 0.0001f + nextKey->m_time) {
            track->m_index = index;
            track->m_cursor = next;
            track->m_flags &= ~4;
            if (lbl_805E12C0.m_time < nextKey->m_time - 0.0001f) {
                lbl_805E12C0.m_valueAndSlope(value, slope, prev, nextKey, lbl_805E12C0.m_time);
                return;
            }
            *value = nextKey->m_value;
            *slope = 0.5f * (nextKey->m_in + nextKey->m_out);
            return;
        }
    }
    track->m_index = index;
    track->m_cursor = words;
    out = nextKey->m_out;
    if (0.0f == out) {
        track->m_flags |= 4;
        *value = track->m_value = nextKey->m_value;
        *slope = track->m_slope = nextKey->m_out;
        return;
    }
    *value = nextKey->m_value + out * (lbl_805E12C0.m_time - nextKey->m_time);
    *slope = nextKey->m_out;
}

/* The value of a track at the time, moving backwards. */
extern "C" float fn_804149E0(HalfKeyTrack *track) {
    HalfKey *prev = &track->m_prev;
    HalfKey *nextKey = &track->m_next;
    u32 flags = track->m_flags;
    u16 *words = track->m_cursor;
    s16 index = track->m_index;
    u16 *next;
    u16 header;
    float in;

    if (flags & 1) {
        return track->m_value;
    }
    if (lbl_805E12C0.m_time > nextKey->m_time - 0.0001f) {
        return nextKey->m_value;
    }
    if (lbl_805E12C0.m_time > 0.0001f + prev->m_time) {
        if (flags & 8) {
            return track->m_value;
        }
        return lbl_805E12C0.m_value(prev, nextKey, lbl_805E12C0.m_time);
    }
    if (lbl_805E12C0.m_time > prev->m_time - 0.0001f) {
        return prev->m_value;
    }
    while (index > -1) {
        *nextKey = *prev;
        READ_KEY(*prev, words, next, header);
        index--;
        words -= PREV_KEY_SIZE(header);
        if (lbl_805E12C0.m_time > prev->m_time - 0.0001f) {
            track->m_flags &= ~1;
            if (lbl_805E12C0.m_time > 0.0001f + prev->m_time) {
                if (0.0f == prev->m_out && 0.0f == nextKey->m_in &&
                    prev->m_value == nextKey->m_value) {
                    track->m_flags |= 8;
                    return track->m_value = prev->m_value;
                }
                track->m_flags &= ~8;
                return lbl_805E12C0.m_value(prev, nextKey, lbl_805E12C0.m_time);
            }
            return prev->m_value;
        }
    }
    track->m_index = index;
    track->m_cursor = words;
    in = prev->m_in;
    if (0.0f == in) {
        track->m_flags |= 1;
        return track->m_value = prev->m_value;
    }
    return prev->m_value + in * (lbl_805E12C0.m_time - prev->m_time);
}

/* The slope of a track at the time, moving backwards. */
extern "C" float fn_8041474C(HalfKeyTrack *track) {
    HalfKey *prev = &track->m_prev;
    HalfKey *nextKey = &track->m_next;
    u16 *words = track->m_cursor;
    s16 index = track->m_index;
    u16 *next;
    u16 header;

    if (track->m_flags & 2) {
        return track->m_slope;
    }
    if (lbl_805E12C0.m_time > nextKey->m_time - 0.0001f) {
        if (lbl_805E12C0.m_time > 0.0001f + nextKey->m_time) {
            return nextKey->m_out;
        }
        return 0.5f * (nextKey->m_in + nextKey->m_out);
    }
    if (lbl_805E12C0.m_time > 0.0001f + prev->m_time) {
        return lbl_805E12C0.m_slope(prev, nextKey, lbl_805E12C0.m_time);
    }
    if (lbl_805E12C0.m_time > prev->m_time - 0.0001f) {
        return 0.5f * (prev->m_in + prev->m_out);
    }
    while (index > -1) {
        *nextKey = *prev;
        READ_KEY(*prev, words, next, header);
        index--;
        words -= PREV_KEY_SIZE(header);
        if (lbl_805E12C0.m_time > prev->m_time - 0.0001f) {
            track->m_flags &= ~2;
            if (lbl_805E12C0.m_time > 0.0001f + prev->m_time) {
                return lbl_805E12C0.m_slope(prev, nextKey, lbl_805E12C0.m_time);
            }
            return 0.5f * (prev->m_in + prev->m_out);
        }
    }
    track->m_index = index;
    track->m_cursor = words;
    track->m_flags |= 2;
    return track->m_slope = prev->m_in;
}

/* The value and the slope of a track at the time, moving backwards. */
extern "C" void fn_80414438(float *value, float *slope, HalfKeyTrack *track) {
    HalfKey *prev = &track->m_prev;
    HalfKey *nextKey = &track->m_next;
    u16 *words = track->m_cursor;
    s16 index = track->m_index;
    u16 *next;
    u16 header;
    float in;

    if (track->m_flags & 4) {
        *value = track->m_value;
        *slope = track->m_slope;
        return;
    }
    if (lbl_805E12C0.m_time > nextKey->m_time - 0.0001f) {
        *value = nextKey->m_value;
        if (lbl_805E12C0.m_time > 0.0001f + nextKey->m_time) {
            *slope = nextKey->m_out;
        } else {
            *slope = 0.5f * (nextKey->m_in + nextKey->m_out);
        }
        return;
    }
    if (lbl_805E12C0.m_time > 0.0001f + prev->m_time) {
        lbl_805E12C0.m_valueAndSlope(value, slope, prev, nextKey, lbl_805E12C0.m_time);
        return;
    }
    if (lbl_805E12C0.m_time > prev->m_time - 0.0001f) {
        *value = prev->m_value;
        *slope = 0.5f * (prev->m_in + prev->m_out);
        return;
    }
    while (index > -1) {
        *nextKey = *prev;
        READ_KEY(*prev, words, next, header);
        index--;
        words -= PREV_KEY_SIZE(header);
        if (lbl_805E12C0.m_time > prev->m_time - 0.0001f) {
            track->m_flags &= ~4;
            if (lbl_805E12C0.m_time > 0.0001f + prev->m_time) {
                lbl_805E12C0.m_valueAndSlope(value, slope, prev, nextKey, lbl_805E12C0.m_time);
                return;
            }
            *value = prev->m_value;
            *slope = 0.5f * (prev->m_in + prev->m_out);
            return;
        }
    }
    track->m_index = index;
    track->m_cursor = words;
    in = prev->m_in;
    if (0.0f == in) {
        track->m_flags |= 4;
        *value = track->m_value = prev->m_value;
        *slope = track->m_slope = prev->m_in;
        return;
    }
    *value = prev->m_value + in * (lbl_805E12C0.m_time - prev->m_time);
    *slope = prev->m_in;
}

/* Moves a track's keys forwards until the later one is at or after the time. */
/* (name inferred; expanded into fn_804142B0, see the Wave 47 note at the top) */
static inline void MoveForward_(HalfKeyTrack *track, u16 *&words, s16 &index, s16 count, u16 *&next,
                                u16 &header) {
    if (lbl_805E12C0.m_time < 0.0001f + track->m_next.m_time) {
        return;
    }
    while (index < count) {
        track->m_prev = track->m_next;
        READ_KEY(track->m_next, words, next, header);
        words = next;
        index++;
        if (lbl_805E12C0.m_time < 0.0001f + track->m_next.m_time) {
            break;
        }
    }
    track->m_index = index;
    track->m_cursor = words;
}

/* Moves a track's keys backwards until the earlier one is at or before the time. */
/* (name inferred; expanded into fn_80414120, see the Wave 47 note at the top) */
static inline void MoveBack_(HalfKeyTrack *track, u16 *&words, s16 &index, u16 *&next, u16 &header) {
    if (lbl_805E12C0.m_time > track->m_prev.m_time - 0.0001f) {
        return;
    }
    while (index > -1) {
        track->m_next = track->m_prev;
        READ_KEY(track->m_prev, words, next, header);
        index--;
        words -= PREV_KEY_SIZE(header);
        if (lbl_805E12C0.m_time > track->m_prev.m_time - 0.0001f) {
            break;
        }
    }
    track->m_index = index;
    track->m_cursor = words;
}

/* Moves a track's keys forwards until the later one is at or after the time. */
extern "C" void fn_804142B0(HalfKeyTrack *track) {
    u16 *words = track->m_cursor;
    s16 index = track->m_index;
    s16 count = track->m_count;
    u16 *next;
    u16 header;

    MoveForward_(track, words, index, count, next, header);
}

/* Moves a track's keys backwards until the earlier one is at or before the time. */
extern "C" void fn_80414120(HalfKeyTrack *track) {
    u16 *words = track->m_cursor;
    s16 index = track->m_index;
    u16 *next;
    u16 header;

    MoveBack_(track, words, index, next, header);
}

/* Starts a track on the packed keys data. */
extern "C" void fn_80413E38(HalfKeyTrack *track, HalfKeyTrackData *data) {
    u16 *words;
    u16 *next;
    u16 header;

    track->m_flags = 0;
    track->m_count = data->m_count;
    track->m_data = data;
    if (lbl_805E12C0.m_speed < 0.0f) {
        track->m_index = track->m_count - 1;
        track->m_cursor = (u16 *)((u8 *)data + data->m_size - data->m_padding) -
                          PREV_KEY_SIZE(data->m_keys[0]);
        words = track->m_cursor;
        READ_KEY(track->m_next, words, next, header);
        track->m_cursor -= PREV_KEY_SIZE(header);
        track->m_prev = track->m_next;
        track->m_index--;
        fn_80414120(track);
    } else {
        track->m_index = 0;
        track->m_cursor = data->m_keys;
        words = track->m_cursor;
        READ_KEY(track->m_prev, words, next, header);
        track->m_cursor = next;
        track->m_next = track->m_prev;
        track->m_index++;
        fn_804142B0(track);
    }
}

/* Clears a track. */
extern "C" void fn_80413E10(HalfKeyTrack *track) {
    memset(track, 0, sizeof(HalfKeyTrack));
}

/* Restarts a track at its first key, or at its last when the speed is negative. */
extern "C" void fn_80413B30(HalfKeyTrack *track) {
    HalfKeyTrackData *data = track->m_data;
    u16 *words;
    u16 *next;
    u16 header;

    track->m_flags = 0;
    if (lbl_805E12C0.m_speed < 0.0f) {
        track->m_index = track->m_count - 1;
        track->m_cursor = (u16 *)((u8 *)data + data->m_size - data->m_padding) -
                          PREV_KEY_SIZE(data->m_keys[0]);
        words = track->m_cursor;
        READ_KEY(track->m_next, words, next, header);
        track->m_cursor -= PREV_KEY_SIZE(header);
        track->m_prev = track->m_next;
        track->m_index--;
        fn_80414120(track);
    } else {
        track->m_index = 0;
        track->m_cursor = data->m_keys;
        words = track->m_cursor;
        READ_KEY(track->m_prev, words, next, header);
        track->m_cursor = next;
        track->m_next = track->m_prev;
        track->m_index++;
        fn_804142B0(track);
    }
}
