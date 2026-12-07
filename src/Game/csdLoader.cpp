/* csdLoader.cpp (file name from the allocator's records): the run-time core of the Chao CSD 2D
 * library. It evaluates the animation tracks of a scene's casts (constant, linear, Hermite and
 * color keys, and texture patterns packed as index + 10000 * next index), updates the casts' state
 * and geometry down each layer's cast tree, draws the layers through a cached render state and the
 * platform layer, and loads and relocates project files. All names are inferred.
 *
 * Code generation (see Game/csdAccess.cpp for the library's flags and for the weak first .rodata
 * object, kCsdWeakRodataHead, that makes GC/2.7 address every string and float constant on its
 * own while the statics keep their pooled base; until wave 44 `#pragma pool_data off` around the
 * file and `on` around GetRenderState stood in for it). The library's compiler
 * did not inline calls made inside loops, nor Invalidate into Begin; #pragma dont_inline marks
 * those callers, as GC/2.7 would inline them.
 *
 * Wave 39 finding, measured but not kept: the five interpolators and EvaluateTrack very probably
 * return UnkCValue_8035C414 by value, and UnkCValue_8035C414 has a constructor. A class with a user-declared constructor
 * is returned through a result pointer in r3 (a plain 4-byte union comes back in r3 itself), and
 * that is the only shape that gives retail's Interpolate, which saves the result pointer in r31
 * and reloads it for the return after the switch only. With `struct UnkCValue_8035C414 { UnkCValue_8035C414() {} union
 * { s32 m_int; f32 m_float; }; };` in Game/CsdLib.h, `UnkCValue_8035C414 Interpolate(float, const UnkSKey_8035C7D4 *,
 * const UnkSKey_8035C7D4 *)` with `case N: return InterpolateX(frame, k0, k1);` and a trailing `return
 * InterpolateConst(...)`, Interpolate matches, EvaluateTrack has retail's size, and
 * InterpolateColor matches with `*(s32 *)&v = *(s32 *)c;`. It was reverted because EvaluateTrack
 * and EvaluateCast, which match as written here, then each keep 4 rows: retail puts the result
 * temporary of the call between the named locals in the frame (v 16, temporary 12, r 8), GC/2.7
 * after them, and EvaluateCast needs GetAttribute (Game/csdAccess.cpp, outside this unit) to
 * return by value too. The constructor also renumbers the @N locals of every unit that includes
 * the header. InterpolateHermite (24 rows) is a scheduling difference either way: retail squares
 * t late and loads the conversion constant through an addi (d, dv, t2 and t3 as locals or inline,
 * six combinations). SwapEndian matches since wave 42 with its swaps written in C (see there;
 * probes/Game_csdLoader_W42.py).
 *
 * Wave 44 (NonMatching, 47 of 53 functions):
 * - RelocateFile matches: the chunk pointer is a byte pointer formed first (the base is its copy)
 *   and advanced with `+=` twice; two cast assignments are merged into a temporary and lose the
 *   variable's register (15 rows, probes/Game_csdLoader_W44c.py).
 * - LoadFile, 8 rows left of 67 (probes/Game_csdLoader_W44d.py, _W44e.py): each branch has its
 *   own pointer and sizes (retail reuses the registers of the parameters that are dead in the
 *   branch), the pointer is declared ahead of the size in the plain branch and the texture size
 *   at the top of the function; SwapEndian is called, not expanded (#pragma dont_inline). Left is
 *   scheduling only: retail reads the file id after the six parameter copies and forms the
 *   swapped branch's pointer after loading the size. The id as a local, through a typed pointer or
 *   as a signed word, the declarations split from their values, and the optimizer pragmas change
 *   nothing; `#pragma peephole off` gives the entry's order but leaves the load on the copy (5
 *   rows), `#pragma scheduling off` 50 rows.
 * - DrawLayer (3 rows, scheduling), Interpolate (the by-value shape of wave 39),
 *   InterpolateHermite, DrawQuads and DrawSprite are as before; hoisted loads in place of
 *   DrawLayer's named locals are worse (probes/Game_csdLoader_W44b.py).
 * - Wave 45 (agent t2), InterpolateHermite: GC/2.7 writes every product with the source's operands
 *   turned round (t2 * B, t3 * A, t * (d * in)) whatever their order in the source, so the operand
 *   order is not the difference. Retail's `addi` for the conversion constant is a peephole that did
 *   not fire: r8 is reused by a later lis before the lfd. Counted as differing rows of a plain
 *   diff (30 as written): t2 and t3 as `t * t2`, `t * t * t` or inline in the sum, all products
 *   reversed, the sum flattened or reordered and the hermite weights in locals give 30 to 57;
 *   t2, d, t3, dv declared in that order 28 (scheduling only, not kept).
 * Wave 52 (agent G5, NonMatching, 51 of 53 functions): DrawLayer, DrawSprite, DrawQuads and
 * LoadFile match. Three of them were the scheduler's memory edges (tools/schedtrace.py): a load
 * through a pointer to const has no edge to the stmw, so DrawLayer, DrawSprite and DrawQuads take
 * their layer or cast as a pointer to const (retail reads it before or right after the parameter
 * copies) and LoadFile its file as a pointer to non-const (retail reads the id after them); their
 * symbols were renamed for the new parameter types. Open: Interpolate (the by-value UnkCValue_8035C414 shape of
 * wave 39, which reaches EvaluateTrack and Game/csdAccess.cpp's GetAttribute) and
 * InterpolateHermite (scheduling, as above).
 * Wave 53 (agent G4, NonMatching, 51 of 53): InterpolateHermite 29 rows to 9 (see there).
 * Interpolate matches when the interpolators return by value through a type with a constructor
 * declared in this unit (`struct CValueR { CValueR() {} union { s32 m_int; f32 m_float; }; };`,
 * probes/Game_csdLoader_W53G4i..l.py): Const, Linear, Color and Interpolate then all match, and
 * with EvaluateTrack returning CValueR too (`return Interpolate(frame, k0, k1);` passes its result
 * pointer straight on, as retail does) EvaluateTrack and EvaluateCast are left with 4 rows each,
 * both frame offsets only: GC/2.7 gives the call's result temporary a slot below every named local
 * of the function, retail in the order the objects appear (EvaluateTrack's case 6: retail v 16,
 * temporary 12, r 8, ours v 16, r 12, temporary 8; EvaluateCast: EvaluateTrack's temporary 12 above
 * GetAttribute's named v 8). Declaration orders, nested blocks, r as an inline's local or the
 * temporary of a float constructor do not move it (the inline returning CValueR is not expanded,
 * the constructor builds straight into the result). Not kept: it would need GetAttribute
 * (Game/csdAccess.cpp) by value as well and still leaves EvaluateTrack's case 6.
 * Wave 54 (agent G3, Matching, linked): InterpolateHermite matches written out with the Hermite
 * weights as named locals (see there). The interpolators, Interpolate and EvaluateTrack return
 * UnkCValue_8035C414 by value, UnkCValue_8035C414 having a constructor in this unit only (CSD_CVALUE_CTOR in
 * Game/CsdLib.h, so no other unit's @N locals move). The two frame orders wave 53 left are both
 * GC/2.7 placing named locals above every temporary while an inline's locals and a temporary
 * bound to a reference are placed with the temporaries, in source order: EvaluateTrack's case 6
 * binds MakePatternFrame's result to a const reference (retail's word at 8, below the call's
 * temporary at 12) and EvaluateCast reads GetAttribute's value through an inline's local word
 * (GetAttributeTo; as a UnkCValue_8035C414 the copy is folded into the destination), so GetAttribute keeps its
 * pointer form and Game/csdAccess.cpp and Game/csdmNode.cpp are untouched
 * (probes/Game_csdLoader_W54G3l..p.py). Linking it needed Game/AdvSynopsis.cpp to stop
 * instantiating RCPtr<CTexList>::operator=(CTexList *), whose weak copy there was kept ahead of
 * this unit's (0x8035EC38).
 */
#include <string.h>

#include <dolphin/types.h>

#define CSD_CVALUE_CTOR
#include "Game/CsdLib.h"

/* The weak first object of the unit's .rodata (see Game/csdAccess.cpp): with it GC/2.7 addresses
 * every string and float constant on its own and still pools the statics. */
__declspec(weak) extern const s32 kCsdWeakRodataHead = 0;

#define FP_NAN 1
#define FP_INFINITE 2
#define FP_ZERO 3
#define FP_NORMAL 4
#define FP_SUBNORMAL 5

inline int __fpclassifyf(float x) {
    switch ((*(s32 *)&x) & 0x7F800000) {
    case 0x7F800000:
        if ((*(s32 *)&x) & 0x007FFFFF) {
            return FP_NAN;
        }
        return FP_INFINITE;
    case 0:
        if ((*(s32 *)&x) & 0x007FFFFF) {
            return FP_SUBNORMAL;
        }
        return FP_ZERO;
    }
    return FP_NORMAL;
}


extern "C" double fmod(double x, double y);
inline float fmodf(float x, float y) {
    return (float)fmod((double)x, (double)y);
}

inline float modff(float x, float *iptr) {
    float frac;
    int i;
    switch (__fpclassifyf(x)) {
    case FP_NAN:
    case FP_ZERO:
        *iptr = x;
        return x;
    case FP_INFINITE:
        *iptr = x;
        return 0.0f;
    case FP_SUBNORMAL:
        *iptr = 0.0f;
        return x;
    }
    i = (int)x;
    frac = x - (float)i;
    if (*(s32 *)&frac == 0 || (*(s32 *)&x & 0x7F800000) >= 0x4B800000) {
        *iptr = x;
        return 0.0f;
    }
    *iptr = (float)i;
    return frac;
}

namespace Chao {
namespace CSD {

/* The owner of a motion name table (name inferred). */
struct UnkSScene2_8035E104 {
    u8 field_0x0[0x34];
    s32 m_motionCount;
    u8 field_0x38[4];
    UnkSNameIndex_8035BA28 *m_motionNames;
};





// fn_8035C5CC: split pattern frame
void fn_8035C5CC(float frame, s32 *index, s32 *pattern, float *frac) {
    float ip;
    *frac = modff(frame, &ip);
    s32 i = (s32)ip;
    *pattern = i / 10000;
    *index = i % 10000;
}

/* Packs a pattern index and the fraction towards the next pattern into a pattern frame. The
 * parameters are in SplitPatternFrame's order (wave 43): Game/csdmNode.cpp's ApplyLink loads them
 * index, pattern, fraction, which GC/2.7 does only with the fraction declared last. */
// fn_8035C770: make pattern frame
float fn_8035C770(s32 index, s32 pattern, float frac) {
    if (index > 10000) {
        fn_80361DC4("Large PatternIndex Error.\n");
        for (;;) {
        }
    }
    return frac + (float)(index + pattern * 10000);
}

// fn_8035C7D4: interpolate color
UnkCValue_8035C414 fn_8035C7D4(float frame, const UnkSKey_8035C7D4 *k0, const UnkSKey_8035C7D4 *k1) {
    u8 c0[4];
    u8 c1[4];
    *(s32 *)c0 = k0->m_value.m_int;
    *(s32 *)c1 = k1->m_value.m_int;
    float t;
    if (k1->m_frame - k0->m_frame <= 0) {
        t = 0.0f;
    } else {
        t = (frame - (float)k0->m_frame) / (float)(k1->m_frame - k0->m_frame);
    }
    u8 c[4];
    for (s32 i = 0; i < 4; i++) {
        c[i] = (u8)((float)c0[i] * (1.0f - t) + (float)c1[i] * t);
    }
    UnkCValue_8035C414 v;
    *(s32 *)&v = *(s32 *)c;
    return v;
}

/* Wave 53 (agent G4, probes/Game_csdLoader_W53G4b..h.py) took this from 29 rows to 9 with the
 * polynomial as an inline taking the key values as floats. Wave 54 (agent G3, matching,
 * probes/Game_csdLoader_W54G3c..k.py): written out in the function, the Hermite weights as named
 * locals (`a`, `b` and `d * in`), which alone gives retail's operand order in the products (no
 * spelling of the products moves it, as earlier waves found), the tangent read into a local before
 * out's (its load comes first), the value difference as a local and t*t as one declared right
 * after t (later positions swap its register with the difference's; as an expression the cube's
 * operands turn round). */
inline float KeyRatio(float frame, const UnkSKey_8035C7D4 *k0, const UnkSKey_8035C7D4 *k1) {
    if (k1->m_frame - k0->m_frame <= 0) {
        return 0.0f;
    }
    return (frame - (float)k0->m_frame) / (float)(k1->m_frame - k0->m_frame);
}

// fn_8035C8D8: interpolate hermite
UnkCValue_8035C414 fn_8035C8D8(float frame, const UnkSKey_8035C7D4 *k0, const UnkSKey_8035C7D4 *k1) {
    float t = KeyRatio(frame, k0, k1);
    float t2 = t * t;
    float v0 = k0->m_value.m_float;
    float in = k0->m_tangentIn;
    float d = (float)(k1->m_frame - k0->m_frame); /* the key interval, scaling the tangents */
    float tout = k0->m_tangentOut;
    float dv = k1->m_value.m_float - v0;
    float di = d * in;
    float a = -2.0f * dv + d * (in + tout); /* weight of t^3 */
    float b = 3.0f * dv - d * (2.0f * in + tout); /* weight of t^2 */
    UnkCValue_8035C414 v;
    v.m_float = v0 + (di * t + (a * (t2 * t) + b * t2));
    return v;
}

// fn_8035C9D4: interpolate linear
UnkCValue_8035C414 fn_8035C9D4(float frame, const UnkSKey_8035C7D4 *k0, const UnkSKey_8035C7D4 *k1) {
    float t;
    if (k1->m_frame - k0->m_frame <= 0) {
        t = 0.0f;
    } else {
        t = (frame - (float)k0->m_frame) / (float)(k1->m_frame - k0->m_frame);
    }
    UnkCValue_8035C414 v;
    v.m_float = k0->m_value.m_float * (1.0f - t) + k1->m_value.m_float * t;
    return v;
}

// fn_8035CA64: interpolate const
UnkCValue_8035C414 fn_8035CA64(float frame, const UnkSKey_8035C7D4 *k0, const UnkSKey_8035C7D4 *k1) {
    UnkCValue_8035C414 v;
    v.m_int = k0->m_value.m_int;
    return v;
}

// fn_8035CA70: interpolate
UnkCValue_8035C414 fn_8035CA70(float frame, const UnkSKey_8035C7D4 *k0, const UnkSKey_8035C7D4 *k1) {
    switch (k0->m_interp) {
    case 0:
        return fn_8035CA64(frame, k0, k1);
    case 1:
        return fn_8035C9D4(frame, k0, k1);
    case 2:
        return fn_8035C8D8(frame, k0, k1);
    }
    return fn_8035CA64(frame, k0, k1);
}


// fn_8035CAE0: evaluate track
UnkCValue_8035C414 fn_8035CAE0(float frame, float speed, const UnkSTrack_8035CAE0 *track, s32 attr, s32 *playing) {
    if ((float)track->m_keys[track->m_keyCount - 1].m_frame <= frame) {
        if (track->m_loop == 2) {
            s32 last = track->m_keys[track->m_keyCount - 1].m_frame;
            if (last == 0) {
                frame = 0.0f;
                if (speed > frame) {
                    *playing = 0;
                }
            } else {
                frame = fmodf(frame, (float)last);
            }
        } else {
            if (speed > 0.0f) {
                *playing = 0;
            }
            return track->m_keys[track->m_keyCount - 1].m_value;
        }
    }
    if ((float)track->m_keys[0].m_frame > frame) {
        if (speed < 0.0f) {
            *playing = 0;
        }
        return track->m_keys[0].m_value;
    }
    const UnkSKey_8035C7D4 *k0 = 0;
    const UnkSKey_8035C7D4 *k1 = 0;
    for (s32 i = 0; i < track->m_keyCount; i++) {
        k0 = k1;
        k1 = &track->m_keys[i];
        if ((float)k1->m_frame > frame) {
            break;
        }
    }
    if (k0 == 0) {
        k0 = k1;
    }
    switch (attr) {
    case 0:
    case 12:
    case 13:
    case 14:
        return fn_8035CA64(frame, k0, k1);
    case 1:
    case 2:
    case 3:
    case 4:
    case 5:
        return fn_8035CA70(frame, k0, k1);
    case 6: {
        UnkCValue_8035C414 tmp = fn_8035CA70(frame, k0, k1);
        UnkCValue_8035C414 v;
        v.m_int = tmp.m_int;
        float t;
        if (k1->m_value.m_float == k0->m_value.m_float) {
            t = 0.0f;
        } else {
            t = (v.m_float - k0->m_value.m_float) / (k1->m_value.m_float - k0->m_value.m_float);
        }
        const float &r = fn_8035C770((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);
        return *(const UnkCValue_8035C414 *)&r;
    }
    case 7:
    case 8:
    case 9:
    case 10:
    case 11:
        return fn_8035C7D4(frame, k0, k1);
    }
    return fn_8035CA64(frame, k0, k1);
}




/* A texture pattern: the texture and its rectangle. */






void fn_8035CDCC(UnkSCast_8035CDCC *cast, const UnkSCastInfo_8035CDCC *info, const UnkSSceneInfo_8035CDCC *data) {
    SVertexT texTmp0[4];
    SVertexT texTmp1[4];
    SVertex tmp0[4];
    SVertex tmp1[4];
    UnkSVec2_8035E9B4 uv[2];
    s32 index0;
    s32 index1;
    float frac;
    if (info->m_type != 1) {
        return;
    }
    const SPattern *pattern = 0;
    fn_8035C5CC(cast->m_pattern, &index0, &index1, &frac);
    if (index0 >= 0 && index0 < info->m_patternCount) {
        s32 n = info->m_patternTable[index0];
        if (n >= 0) {
            pattern = &data->m_patterns[n];
            if (frac != 0.0f || index1 < info->m_patternCount) {
                const SPattern *next = &data->m_patterns[info->m_patternTable[index1]];
                for (s32 i = 0; i < 2; i++) {
                    uv[i].m_x = pattern->m_uv[i].m_x * (1.0f - frac) + next->m_uv[i].m_x * frac;
                    uv[i].m_y = pattern->m_uv[i].m_y * (1.0f - frac) + next->m_uv[i].m_y * frac;
                }
            } else {
                uv[0] = pattern->m_uv[0];
                uv[1] = pattern->m_uv[1];
            }
        }
    }
    if (pattern != 0) {
        if (fn_80361708(info)) {
            float t = uv[0].m_x;
            uv[0].m_x = uv[1].m_x;
            uv[1].m_x = t;
        }
        if (fn_803616FC(info)) {
            float t = uv[0].m_y;
            uv[0].m_y = uv[1].m_y;
            uv[1].m_y = t;
        }
        if (cast->m_vertices == 0) {
            cast->m_vertices = cast->m_vertexBuffer;
            cast->m_transformed = cast->m_transformedBuffer;
            cast->m_textures = &cast->m_textureBuffer;
            cast->m_allocated = 0;
            cast->m_quadCount = 1;
        } else if (cast->m_textures == 0) {
            for (s32 i = 0; i < 4; i++) {
                tmp0[i] = ((SVertex *)cast->m_vertices)[i];
                tmp1[i] = ((SVertex *)cast->m_transformed)[i];
            }
            if (cast->m_allocated != 0) {
                fn_80360528(cast->m_vertices);
                fn_80360528(cast->m_transformed);
            }
            cast->m_vertices = cast->m_vertexBuffer;
            cast->m_transformed = cast->m_transformedBuffer;
            cast->m_textures = &cast->m_textureBuffer;
            for (s32 i = 0; i < 4; i++) {
                ((SVertexT *)cast->m_vertices)[i].m_pos = tmp0[i].m_pos;
                ((SVertexT *)cast->m_vertices)[i].m_color = tmp0[i].m_color;
                ((SVertexT *)cast->m_transformed)[i].m_pos = tmp1[i].m_pos;
                ((SVertexT *)cast->m_transformed)[i].m_color = tmp1[i].m_color;
            }
            cast->m_allocated = 0;
        }
        cast->m_textures[0] = pattern->m_texture;
        ((SVertexT *)cast->m_vertices)[0].m_uv.m_x = uv[0].m_x;
        ((SVertexT *)cast->m_vertices)[0].m_uv.m_y = uv[0].m_y;
        ((SVertexT *)cast->m_vertices)[1].m_uv.m_x = uv[0].m_x;
        ((SVertexT *)cast->m_vertices)[1].m_uv.m_y = uv[1].m_y;
        ((SVertexT *)cast->m_vertices)[2].m_uv.m_x = uv[1].m_x;
        ((SVertexT *)cast->m_vertices)[2].m_uv.m_y = uv[0].m_y;
        ((SVertexT *)cast->m_vertices)[3].m_uv.m_x = uv[1].m_x;
        ((SVertexT *)cast->m_vertices)[3].m_uv.m_y = uv[1].m_y;
        for (s32 i = 0; i < 4; i++) {
            ((SVertexT *)cast->m_transformed)[i].m_uv = ((SVertexT *)cast->m_vertices)[i].m_uv;
        }
    } else {
        if (cast->m_vertices == 0) {
            cast->m_vertices = cast->m_vertexBuffer;
            cast->m_transformed = cast->m_transformedBuffer;
            cast->m_textures = 0;
            cast->m_allocated = 0;
            cast->m_quadCount = 1;
        } else if (cast->m_textures != 0) {
            if (cast->m_allocated != 0) {
                fn_80360528(cast->m_textures);
            }
            cast->m_textures = 0;
            for (s32 i = 0; i < 4; i++) {
                texTmp0[i] = ((SVertexT *)cast->m_vertices)[i];
                texTmp1[i] = ((SVertexT *)cast->m_transformed)[i];
            }
            if (cast->m_allocated != 0) {
                fn_80360528(cast->m_vertices);
                fn_80360528(cast->m_transformed);
            }
            cast->m_vertices = cast->m_vertexBuffer;
            cast->m_transformed = cast->m_transformedBuffer;
            for (s32 i = 0; i < 4; i++) {
                ((SVertex *)cast->m_vertices)[i].m_pos = texTmp0[i].m_pos;
                ((SVertex *)cast->m_vertices)[i].m_color = texTmp0[i].m_color;
                ((SVertex *)cast->m_transformed)[i].m_pos = texTmp1[i].m_pos;
                ((SVertex *)cast->m_transformed)[i].m_color = texTmp1[i].m_color;
            }
            cast->m_allocated = 0;
        }
    }
}

void fn_8035E9B4(UnkSVec2_8035E9B4 *out, const UnkSCast_8035CDCC *cast, const UnkSVec2_8035E9B4 *in);

// fn_8035D2C8: transform cast
void fn_8035D2C8(UnkSCast_8035CDCC *cast, const UnkSSceneInfo_8035CDCC *info) {
    float aspect = 1.3333f;
    if (info->m_version >= 1) {
        aspect = info->m_aspect;
    }
    aspect /= fn_80361A24();
    float ox;
    float oy;
    fn_80361A78(&ox, &oy);
    if (cast->m_textures != 0) {
        SVertexT *src = (SVertexT *)cast->m_vertices;
        SVertexT *dst = (SVertexT *)cast->m_transformed;
        s32 n = 0;
        for (s32 q = 0; q < cast->m_quadCount; q++) {
            for (s32 i = 0; i < 4; i++, n++) {
                src[n].m_pos.m_y /= aspect;
                fn_8035E9B4(&dst[n].m_pos, cast, &src[n].m_pos);
                dst[n].m_pos.m_y *= aspect;
                src[n].m_pos.m_y *= aspect;
                dst[n].m_pos.m_x += ox;
                dst[n].m_pos.m_y += oy;
            }
        }
    } else {
        SVertex *src = (SVertex *)cast->m_vertices;
        SVertex *dst = (SVertex *)cast->m_transformed;
        s32 n = 0;
        for (s32 q = 0; q < cast->m_quadCount; q++) {
            for (s32 i = 0; i < 4; i++, n++) {
                src[n].m_pos.m_y /= aspect;
                fn_8035E9B4(&dst[n].m_pos, cast, &src[n].m_pos);
                dst[n].m_pos.m_y *= aspect;
                src[n].m_pos.m_y *= aspect;
                dst[n].m_pos.m_x += ox;
                dst[n].m_pos.m_y += oy;
            }
        }
    }
}


// fn_8035D464: apply cast color
void fn_8035D464(UnkSCast_8035CDCC *cast) {
    u32 color = cast->m_color;
    if (cast->m_textures != 0) {
        SVertexT *src = (SVertexT *)cast->m_vertices;
        SVertexT *dst = (SVertexT *)cast->m_transformed;
        s32 n = 0;
        for (s32 q = 0; q < cast->m_quadCount; q++) {
            for (s32 i = 0; i < 4; i++, n++) {
                u32 c = src[n].m_color;
                u8 *a = (u8 *)&c;
                u8 *b = (u8 *)&color;
                for (s32 k = 0; k < 4; k++) {
                    a[k] = (a[k] * b[k]) / 255;
                }
                dst[n].m_color = c;
            }
        }
    } else {
        SVertex *src = (SVertex *)cast->m_vertices;
        SVertex *dst = (SVertex *)cast->m_transformed;
        s32 n = 0;
        for (s32 q = 0; q < cast->m_quadCount; q++) {
            for (s32 i = 0; i < 4; i++, n++) {
                u32 c = src[n].m_color;
                u8 *a = (u8 *)&c;
                u8 *b = (u8 *)&color;
                for (s32 k = 0; k < 4; k++) {
                    a[k] = (a[k] * b[k]) / 255;
                }
                dst[n].m_color = c;
            }
        }
    }
}
// fn_8035D5A8: set corner colors
void fn_8035D5A8(UnkSCast_8035CDCC *cast) {
    if (cast->m_textures != 0) {
        for (s32 q = 0; q < cast->m_quadCount; q++) {
            for (s32 i = 0; i < 4; i++) {
                ((SVertexT *)cast->m_vertices)[i + q * 4].m_color = cast->m_cornerColors[i];
            }
        }
    } else {
        for (s32 q = 0; q < cast->m_quadCount; q++) {
            for (s32 i = 0; i < 4; i++) {
                ((SVertex *)cast->m_vertices)[i + q * 4].m_color = cast->m_cornerColors[i];
            }
        }
    }
}

// fn_8035D66C: update cast
void fn_8035D66C(UnkSCast_8035CDCC *cast, const UnkSCastInfo_8035CDCC *info, const UnkSCast_8035CDCC *parent, const UnkSSceneInfo_8035CDCC *scene) {
    u32 mode = info->m_mode;
    if (cast->m_changed & 0x10000) {
        UnkSMatrix_8035F84C *m = GetMatrix();
        float x = cast->m_x;
        float y = cast->m_y;
        fn_80361A34(&x, &y);
        float aspect = 1.3333f;
        if (scene->m_version >= 1) {
            aspect = scene->m_aspect;
        }
        float screen = fn_80361A24();
        y *= screen / aspect;

        switch (mode & 0x300) {
        case 0x300:
            fn_80360000(x, y);
            break;
        case 0x100:
            fn_8035FBFC(x, y);
            break;
        case 0x200:
            fn_8035FD58(x, y);
            break;
        case 0x0:
            fn_8035FEB4(x, y);
            break;
        }
        if (!(mode & 2)) {
            m->m[0] = m->m_scale[0];
            m->m[1] = m->m_scale[1];
            m->m[3] = m->m_scale[3];
            m->m[4] = m->m_scale[4];
            m->m_base[0] = 1.0f;
            m->m_base[1] = 0.0f;
            m->m_base[3] = 0.0f;
            m->m_base[4] = 1.0f;
        }
        float sx = 1.0f;
        float sy = sx;
        s32 rescale = 0;
        switch (mode & 0xC00) {
        case 0x400:
            if (!(mode & 2)) {
                m->m[1] = 0.0f;
                m->m[3] = 0.0f;
                m->m[4] = sx;
                m->m_scale[1] = 0.0f;
                m->m_scale[3] = 0.0f;
                m->m_scale[4] = sx;
            } else {
                rescale = 1;
                m->m[0] = m->m_base[0];
                m->m[1] = m->m_base[1];
                m->m[3] = m->m_base[3];
                m->m[4] = m->m_base[4];
                m->m_scale[4] = sx;
                sx = m->m_scale[0];
            }
            break;
        case 0x800:
            if (!(mode & 2)) {
                m->m[0] = sx;
                m->m[1] = 0.0f;
                m->m[3] = 0.0f;
                m->m_scale[0] = sx;
                m->m_scale[1] = 0.0f;
                m->m_scale[3] = 0.0f;
            } else {
                rescale = 1;
                m->m[0] = m->m_base[0];
                m->m[1] = m->m_base[1];
                m->m[3] = m->m_base[3];
                m->m[4] = m->m_base[4];
                m->m_scale[0] = sx;
                sy = m->m_scale[4];
            }
            break;
        case 0x0:
            if (!(mode & 2)) {
                m->m[0] = sx;
                m->m[1] = 0.0f;
                m->m[3] = 0.0f;
                m->m[4] = sx;
                m->m_scale[0] = sx;
                m->m_scale[1] = 0.0f;
                m->m_scale[3] = 0.0f;
                m->m_scale[4] = sx;
            } else {
                m->m[0] = m->m_base[0];
                m->m[1] = m->m_base[1];
                m->m[3] = m->m_base[3];
                m->m[4] = m->m_base[4];
                m->m_scale[0] = sx;
                m->m_scale[1] = 0.0f;
                m->m_scale[3] = 0.0f;
                m->m_scale[4] = sx;
            }
            break;
        }
        fn_80360144();
        fn_8035FA00(cast->m_rotation);
        fn_8035F8A4(cast->m_scaleX, cast->m_scaleY);
        if (rescale) {
            fn_8035F8A4(sx, sy);
        }
        fn_8035D2C8(cast, scene);
    }
    if (cast->m_changed & 0x20000) {
        cast->m_hide = cast->m_attrHide;
        if (parent != 0 && (mode & 0x10)) {
            cast->m_hide = cast->m_attrHide | parent->m_hide;
        }
    }
    if (cast->m_changed & 0x40000) {
        cast->m_color = cast->m_attrColor;
        if (parent != 0 && (mode & 0x8)) {
            u32 a = cast->m_attrColor;
            u32 b = parent->m_color;
            u32 r;
            for (s32 k = 0; k < 4; k++) {
                ((u8 *)&r)[k] = (((u8 *)&a)[k] * ((u8 *)&b)[k]) / 255;
            }
            cast->m_color = r;

        }
        fn_8035D464(cast);
    }
}


/* Reads attribute attr into dst through a local word (wave 54, agent G3, probes/Game_csdLoader_W54G3o.py,
 * _W54G3p.py): as the inline's local it is placed below EvaluateTrack's result temporary, as in
 * retail (a named local in EvaluateCast is placed above it); as a UnkCValue_8035C414, which has a constructor
 * in this unit, the copy is folded into dst. */
inline void GetAttributeTo(UnkCValue_8035C414 *dst, s32 attr, u32 mask, const UnkCValue_8035C414 *present) {
    s32 v;
    fn_8035C414((UnkCValue_8035C414 *)&v, attr, mask, present);
    dst->m_int = v;
}

// fn_8035DAA8: evaluate cast
void fn_8035DAA8(float frame, float speed, UnkSCast_8035CDCC *cast, const UnkSCastInfo_8035CDCC *info, const UnkSCastMotion_8035DAA8 *motion,
                  const UnkSSceneInfo_8035CDCC *scene) {
    UnkCValue_8035C414 *values = (UnkCValue_8035C414 *)&cast->m_attrHide;
    s32 track = 0;
    s32 pending = 0x7FFF;
    for (s32 i = 0; i < 15; i++) {
        if (cast->m_overrides & (1 << i)) {
            values[i] = cast->m_overrideValues[i];
            cast->m_changed |= (1 << i);
            if (motion != 0 && (motion->m_attributes & (1 << i))) {
                track++;
            }
        } else if (motion != 0 && (motion->m_attributes & (1 << i))) {
            if (!(cast->m_changed & (1 << i))) {
                s32 playing = 1;
                values[i] = fn_8035CAE0(frame, speed, &motion->m_tracks[track], i, &playing);
                if (playing == 0) {
                    cast->m_changed |= (1 << i);
                }
            }
            track++;
        } else if (!(cast->m_changed & (1 << i))) {
            if (info->m_attributes == fn_8035C574()) {
                values[i] = info->m_values[i];
            } else {
                GetAttributeTo(&values[i], i, info->m_attributes, info->m_values);
            }
            cast->m_changed |= (1 << i);
        }
        pending &= ~(1 << i);
        if (pending == (pending & (cast->m_changed & 0x7FFF))) {
            break;
        }
    }
    if (!(cast->m_changed & 0x200000) && (cast->m_changed & 0x3E) == 0x3E) {
        cast->m_changed |= 0x200000;
    }
    if ((cast->m_changed & 0x7FFF) == 0x7FFF) {
        cast->m_changed |= 0x80000;
    }
}



// fn_8035DC68: update cast frame
void fn_8035DC68(float frame, float speed, UnkSCast_8035CDCC *cast, const UnkSCastInfo_8035CDCC *info, const UnkSCastMotion_8035DAA8 *motion,
                     const UnkSCast_8035CDCC *parent, const UnkSSceneInfo_8035CDCC *scene, s32 force) {
    if (cast->m_vertices == 0) {
        return;
    }
    if (info->field_0x8 == 0) {
        return;
    }
    if (!(force & 1)) {
        s32 changed = cast->m_changed;
        if (!(changed & 0x80000)) {
            s32 hide = cast->m_attrHide;
            u32 color = cast->m_attrColor;
            float pattern = cast->m_pattern;
            s32 corners = (changed & 0xF00) == 0xF00;
            fn_8035DAA8(frame, speed, cast, info, motion, scene);
            if (!(changed & 0x200000)) {
                cast->m_changed |= 0x18000;
            }
            if (hide != cast->m_attrHide) {
                cast->m_changed |= 0x28000;
            }
            if (color != cast->m_attrColor) {
                cast->m_changed |= 0x48000;
            }
            if (pattern != cast->m_pattern) {
                fn_8035CDCC(cast, info, scene);
            }
            if (!corners) {
                fn_8035D5A8(cast);
                cast->m_changed |= 0x48000;
            }
        }
    }
    if (cast->m_changed & 0x8000) {
        fn_8035D66C(cast, info, parent, scene);
    }
}








// fn_8035DE60: update cast tree
void fn_8035DE60(float frame, float speed, UnkSLayer_8035DE60 *layer, s32 index, const UnkSLayerInfo_8035DE60 *info,
                    const UnkSLayerMotion_8035DE60 *motion, void *texList, UnkSCast_8035CDCC *parent, const UnkSSceneInfo_8035CDCC *scene, s32 force,
                    s32 depth) {
    UnkSCast_8035CDCC *cast = &layer->m_casts[index];
    if (depth > 0) {
        cast->m_parent = parent;
    } else {
        cast->m_parent = 0;
    }
    if (force & 8) {
        fn_80361380(&layer->m_casts[index], info->m_casts[index], scene, texList);
        layer->m_casts[index].m_changed = 0;
    }
    if (force & 2) {
        layer->m_casts[index].m_changed = 0;
    }
    s32 skip = 0;
    if (parent != 0 && (parent->m_changed & 0x8000)) {
        cast->m_changed &= ~0x78000;
        cast->m_changed |= parent->m_changed & 0x78000;
    } else if (cast->m_changed & 0x100000) {
        skip = 1;
    } else {
        cast->m_changed &= ~0x78000;
    }
    if (!skip) {
        fn_8036025C(&layer->m_casts[index].m_matrix);
        if (motion != 0) {
            fn_8035DC68(frame, speed, &layer->m_casts[index], info->m_casts[index], &motion->m_casts[index], parent,
                            scene, force);
        } else {
            fn_8035DC68(frame, speed, &layer->m_casts[index], info->m_casts[index], 0, parent, scene, force);
        }
        if (cast->m_changed & 0x80000) {
            cast->m_changed |= 0x100000;
        } else {
            cast->m_changed &= ~0x100000;
            if (parent != 0) {
                cast->m_changed &= ~0x100000;
            }
        }
        s32 child = info->m_tree[index].m_child;
        if (child >= 0) {
            fn_8035DE60(frame, speed, layer, child, info, motion, texList, cast, scene, force,
                           depth + 1);
        }
        if (!(cast->m_changed & 0x100000)) {
            if (parent != 0) {
                parent->m_changed &= ~0x100000;
            }
            layer->m_updated = 0;
        }
        fn_80360200();
    }
    s32 sibling = info->m_tree[index].m_sibling;
    if (sibling >= 0) {
        fn_8035DE60(frame, speed, layer, sibling, info, motion, texList, parent, scene, force,
                       depth);
    }
    cast->m_updated = 1;
}

// fn_8035E104: find motion index
s32 fn_8035E104(const UnkSScene2_8035E104 *owner, const char *name) {
    UnkSNameIndex_8035BA28 key;
    key.m_name = name;
    key.m_index = -1;
    UnkSNameIndex_8035BA28 *found =
        (UnkSNameIndex_8035BA28 *)fn_803A7B40(&key, owner->m_motionNames, owner->m_motionCount, sizeof(UnkSNameIndex_8035BA28), fn_8035C3C4);
    if (found != 0) {
        return found->m_index;
    }
    return -1;
}

// fn_8035E15C: update scene
void fn_8035E15C(UnkSSceneState_8035E15C *state, const UnkSSceneInfo_8035CDCC *info, const UnkSMotion_8035E15C *motion, void *texList, UnkSCast_8035CDCC *parent,
                 float frame) {
    if (frame < 0.0f) {
        frame = 0.0f;
    }
    float speed = frame - state->m_frame;
    s32 force = 0;
    if (state->m_motion != motion || state->m_texList != texList) {
        force |= 2;
    } else if (0.0f == speed && state->m_refresh == 0) {
        force |= 1;
    }
    state->m_refresh = 0;
    {
        float x;
        float y;
        fn_80361ACC(&x, &y);
        if (x != state->m_screenSize[0] || y != state->m_screenSize[1]) {
            state->m_screenSize[0] = x;
            force |= 8;
            force &= ~1;
            force |= 2;
            state->m_screenSize[1] = y;
        }
        fn_80361AB4(&x, &y);
        if (x != state->m_screenBase[0] || y != state->m_screenBase[1]) {
            state->m_screenBase[0] = x;
            force |= 8;
            force &= ~1;
            force |= 2;
            state->m_screenBase[1] = y;
        }
    }
    {
        float x;
        float y;
        fn_80361A78(&x, &y);
        if (x != state->m_screenOffset[0] || y != state->m_screenOffset[1]) {
            state->m_screenOffset[0] = x;
            force |= 8;
            force &= ~1;
            force |= 2;
            state->m_screenOffset[1] = y;
        }
    }
    if (state->m_parent != parent || (parent != 0 && (parent->m_changed & 0x8000))) {
        force |= 4;
    }
    if (speed * state->m_speed < 0.0f) {
        force |= 2;
    }
    state->m_frame = frame;
    state->m_motion = motion;
    state->m_texList = texList;
    if (0.0f != speed) {
        state->m_speed = speed;
    }
    state->m_parent = parent;
    if (!(force & 4) && ((force & 1) || (!(force & 2) && state->m_updated != 0))) {
        return;
    }
    s32 changed = 0;
    if (parent != 0) {
        changed = parent->m_changed;
        fn_8036025C(&parent->m_matrix);
    }
    state->m_updated = 1;
    if (motion != 0) {
        for (s32 i = 0; i < info->m_layerCount; i++) {
            const UnkSLayerMotion_8035DE60 *layerMotion = &motion->m_layers[i];
            const UnkSLayerInfo_8035DE60 *layerInfo = &info->m_layers[i];
            s32 root = layerInfo->m_root;
            UnkSLayer_8035DE60 *layer = &state->m_layers[i];
            if (root >= 0) {
                if ((force & 4) || (force & 2) || (!(force & 1) && layer->m_updated == 0)) {
                    layer->m_updated = 1;
                    fn_8035DE60(frame, speed, layer, root, layerInfo, layerMotion, texList, parent, info, force, 0);
                }
            }
            if (state->m_layers[i].m_updated == 0) {
                state->m_updated = 0;
            }
        }
    } else {
        for (s32 i = 0; i < info->m_layerCount; i++) {
            const UnkSLayerInfo_8035DE60 *layerInfo = &info->m_layers[i];
            s32 root = layerInfo->m_root;
            UnkSLayer_8035DE60 *layer = &state->m_layers[i];
            if (root >= 0) {
                if ((force & 4) || (force & 2) || (!(force & 1) && layer->m_updated == 0)) {
                    layer->m_updated = 1;
                    fn_8035DE60(frame, speed, layer, root, layerInfo, 0, texList, parent, info, force, 0);
                }
            }
            if (state->m_layers[i].m_updated == 0) {
                state->m_updated = 0;
            }
        }
    }
    if (parent != 0) {
        parent->m_changed = changed;
        fn_80360200();
    }
}




/* Swaps the byte order of a value of size bytes. The swaps are written in C: GC/2.7 turns these
 * shift-and-mask forms into lhz/sthbrx and lwz/stwbrx with the value in a free argument register
 * (r4), as retail has it, where the __sthbrx/__stwbrx intrinsics use r0 (wave 42, as in
 * Game/TExpandBG.cpp's helpers). */
// fn_8035E528: swap endian
void fn_8035E528(void *p, s32 size) {
    switch (size) {
    case 2: {
        u16 *h = (u16 *)p;
        *h = ((*h >> 8) & 0xFF) | ((*h << 8) & 0xFF00);
        break;
    }
    case 3:
        break;
    case 4: {
        u32 *w = (u32 *)p;
        *w = (*w >> 24) | ((*w >> 8) & 0xFF00) | ((*w << 8) & 0xFF0000) | (*w << 24);
        break;
    }
    }
}




/* The cached render state (names inferred). */
struct UnkSRenderState_8035EB70 {
    UnkSRenderState_8035EB70() : m_beginCount(0), m_valid(0), m_dirty(0) {
        m_texture = 0;
        m_wrapS = -1;
        m_wrapT = -1;
        m_filter = -1;
        m_blend = -1;
        m_alpha = -1;
        m_textured = 0;
        m_lastTextured = 0;
        ClearParams();
    }

    void ClearParams() {
        for (s32 i = 0; i < 3; i++) {
            m_lastParams[i] = 0;
            m_params[i] = 0;
        }
    }

    void fn_8035EB70(const s32 *params);
    void fn_8035EBA8();
    void fn_8035EE80();
    void fn_8035EEC0();
    void fn_8035EEF8();
    void fn_8035EF3C(s32 textured);
    void fn_8035EF58();
    void fn_8035F148(s32 alpha);
    void fn_8035F164(s32 blend);
    void fn_8035F180(s32 filter);
    void fn_8035F19C(s32 s, s32 t);
    void fn_8035F1C8(const RCPtr<CTexList> &texList, s32 index);

    /* 0x00 */ s32 m_beginCount;
    /* 0x04 */ s32 m_valid;
    /* 0x08 */ s32 m_dirty;
    /* 0x0C */ RCPtr<CTexList> m_texList;
    /* 0x10 */ s32 m_texture;
    /* 0x14 */ s32 m_wrapS;
    /* 0x18 */ s32 m_wrapT;
    /* 0x1C */ s32 m_filter;
    /* 0x20 */ s32 m_blend;
    /* 0x24 */ s32 m_alpha;
    /* 0x28 */ s32 m_textured;
    /* 0x2C */ s32 m_lastTextured;
    /* 0x30 */ s32 m_params[3];
    /* 0x3C */ s32 m_lastParams[3];
};

UnkSRenderState_8035EB70 *fn_8035F25C();


/* Wave 52 (agent G5, probes/Game_csdLoader_W52G5g.py): matches. The cast is a pointer to const
 * (its texture list is read ahead of the stmw, as in DrawSprite); the untextured quad copies each
 * position as an UnkSVec2_8035E9B4 read through the vertex's address (`*(UnkSVec2_8035E9B4 *)&v[n + k]`: retail forms
 * (n + k) * 20 with a mulli for k > 0) and each colour as a plain field of the transformed vertex
 * (n * 20 + 20k + 8 off the loop's offset, read with lwzx); the quad count is read in the loop
 * test (hoisted by the optimizer, so it ranks below the named locals), the texture list is
 * declared first and n is stepped before q. */
// fn_8035E564: draw quads
void fn_8035E564(void *scene, const UnkSCastInfo_8035CDCC *info, const RCPtr<CTexList> &texList, void *unused, const UnkSCast_8035CDCC *cast) {
    s32 *textures;
    if (cast->m_textures == 0) {
        return;
    }
    const s32 *params = cast->m_params;
    fn_8035F25C()->fn_8035EB70(params);
    if (cast->m_textures != 0) {
        s32 filter = fn_80361714(info);
        fn_8035F25C()->fn_8035F180(filter);
        fn_8035F25C()->fn_8035F19C(fn_803616F0(info), fn_803616E4(info));
    }
    switch (fn_8036172C(info)) {
    case 0:
        fn_8035F25C()->fn_8035F164(1);
        break;
    case 1:
        fn_8035F25C()->fn_8035F164(0);
        break;
    }
    s32 alpha;
    switch (fn_80361720(info)) {
    case 0:
    case 2:
        alpha = 1;
        break;
    case 1:
        alpha = 0;
        break;
    case 3:
        alpha = 0;
        break;
    default:
        alpha = 1;
        break;
    }
    fn_8035F25C()->fn_8035F148(alpha);
    textures = cast->m_textures;
    s32 n = 0;
    for (s32 q = 0; q < cast->m_quadCount; n += 4, q++) {
        if (textures[q] >= 0) {
            fn_8035F25C()->fn_8035EF3C(1);
            fn_8035F25C()->fn_8035F1C8(texList, cast->m_textures[q]);
            fn_8035F25C()->fn_8035EF58();
            fn_80361F14()->fn_803631DC(&((SVertexT *)cast->m_transformed)[n], 4, params, 3);
        } else {
            SVertex vertices[4];
            vertices[0].m_pos = *(UnkSVec2_8035E9B4 *)&((SVertexT *)cast->m_transformed)[n];
            vertices[0].m_color = ((const SVertexT *)cast->m_transformed)[n].m_color;
            vertices[1].m_pos = *(UnkSVec2_8035E9B4 *)&((SVertexT *)cast->m_transformed)[n + 1];
            vertices[1].m_color = ((const SVertexT *)cast->m_transformed)[n + 1].m_color;
            vertices[2].m_pos = *(UnkSVec2_8035E9B4 *)&((SVertexT *)cast->m_transformed)[n + 2];
            vertices[2].m_color = ((const SVertexT *)cast->m_transformed)[n + 2].m_color;
            vertices[3].m_pos = *(UnkSVec2_8035E9B4 *)&((SVertexT *)cast->m_transformed)[n + 3];
            vertices[3].m_color = ((const SVertexT *)cast->m_transformed)[n + 3].m_color;
            fn_8035F25C()->fn_8035EF3C(0);
            fn_8035F25C()->fn_8035EF58();
            fn_80361F14()->Draw(vertices, 4, params, 3);
        }
    }
}

/* Wave 52 (agent G5, probes/Game_csdLoader_W52G5d..f.py): matches with the cast taken as a pointer
 * to const (its texture list is then read before the parameter copies: no memory edge to the
 * stmw), the parameter block kept in a local for the platform calls (the render state's copy reads
 * the cast again) and the wrap modes read in SetWrap's argument list (evaluated right to left: T,
 * then S). */
// fn_8035E7F8: draw sprite
void fn_8035E7F8(void *scene, const UnkSCastInfo_8035CDCC *info, const RCPtr<CTexList> &texList, const UnkSCast_8035CDCC *cast) {
    s32 *textures = cast->m_textures;
    const s32 *params = cast->m_params;
    if (textures != 0) {
        fn_8035F25C()->fn_8035F1C8(texList, *textures);
    }
    fn_8035F25C()->fn_8035EB70(cast->m_params);
    if (cast->m_textures != 0) {
        s32 filter = fn_80361714(info);
        fn_8035F25C()->fn_8035F180(filter);
        fn_8035F25C()->fn_8035F19C(fn_803616F0(info), fn_803616E4(info));
    }
    switch (fn_8036172C(info)) {
    case 0:
        fn_8035F25C()->fn_8035F164(1);
        break;
    case 1:
        fn_8035F25C()->fn_8035F164(0);
        break;
    }
    s32 alpha;
    switch (fn_80361720(info)) {
    case 0:
    case 2:
        alpha = 1;
        break;
    case 1:
        alpha = 0;
        break;
    case 3:
        alpha = 0;
        break;
    default:
        alpha = 1;
        break;
    }
    fn_8035F25C()->fn_8035F148(alpha);
    if (cast->m_textures != 0) {
        fn_8035F25C()->fn_8035EF3C(1);
        fn_8035F25C()->fn_8035EF58();
        fn_80361F14()->fn_803631DC(cast->m_transformed, 4, params, 3);
    } else {
        fn_8035F25C()->fn_8035EF3C(0);
        fn_8035F25C()->fn_8035EF58();
        fn_80361F14()->Draw(cast->m_transformed, 4, params, 3);
    }
}


// fn_8035E9B4: transform vertex
void fn_8035E9B4(UnkSVec2_8035E9B4 *out, const UnkSCast_8035CDCC *cast, const UnkSVec2_8035E9B4 *in) {
    float y = in->m_y;
    float x = in->m_x;
    float rx = cast->m_matrix.m[2] + (cast->m_matrix.m[0] * x + cast->m_matrix.m[1] * y);
    float ry = cast->m_matrix.m[5] + (cast->m_matrix.m[3] * x + cast->m_matrix.m[4] * y);
    out->m_x = rx;
    out->m_y = ry;
}


// fn_8035E9F8: draw cast
void fn_8035E9F8(void *scene, const UnkSCastInfo_8035CDCC *info, const RCPtr<CTexList> &texList, void *unused, UnkSCast_8035CDCC *cast) {
    if (info->field_0x8 != 0 && cast->m_hide == 0 && cast->m_updated != 0) {
        switch (info->m_type) {
        case 0:
            return;
        case 1:
            fn_8035E7F8(scene, info, texList, cast);
            break;
        case 2:
            fn_8035E564(scene, info, texList, unused, cast);
            break;
        }
    }
}


/* Wave 52 (agent G5, probes/Game_csdLoader_W52G5.py, _W52G5b.py): matches with the layer taken as
 * a pointer to const. The entry block is scheduled after allocation only, and a load through a
 * pointer to non-const has a memory edge to the stmw (latency 11), so the layer's casts were read
 * after the loop's three zeros; through a const parameter the load has no edge and goes right
 * after the info's casts, as in retail. Casts, a const local, opt_propagation off and
 * opt_pointer_analysis on do not drop the edge (the alias object is the parameter's). */
#pragma dont_inline on
void fn_8035EA74(void *scene, const UnkSLayerInfo_8035DE60 *info, const RCPtr<CTexList> &texList, void *unused, const UnkSLayer_8035DE60 *layer) {
    s32 count;
    UnkSCast_8035CDCC *states;
    UnkSCastInfo_8035CDCC **casts;
    s32 i;
    casts = info->m_casts;
    states = layer->m_casts;
    count = info->m_castCount;
    for (i = 0; i < count; i++) {
        fn_8035E9F8(scene, casts[i], texList, unused, &states[i]);
    }
}
#pragma dont_inline reset


// fn_8035EAEC: draw scene
void fn_8035EAEC(UnkSSceneInfo_8035CDCC *scene, const RCPtr<CTexList> &texList, void *unused, UnkSSceneState_8035E15C *state) {
    s32 count;
    UnkSLayer_8035DE60 *states;
    UnkSLayerInfo_8035DE60 *layers;
    fn_8035F25C()->fn_8035EEF8();
    layers = scene->m_layers;
    states = state->m_layers;
    count = scene->m_layerCount;
    for (s32 i = 0; i < count; i++) {
        fn_8035EA74(scene, &layers[i], texList, unused, &states[i]);
    }
    fn_8035F25C()->fn_8035EEC0();
}


void UnkSRenderState_8035EB70::fn_8035EB70(const s32 *params) {
    for (s32 i = 0; i < 3; i++) {
        if (m_params[i] != params[i]) {
            m_params[i] = params[i];
            m_dirty = 1;
        }
    }
}

void UnkSRenderState_8035EB70::fn_8035EBA8() {
    fn_80361E80(fn_80361F14());
    m_texList = (CTexList *)0;
    if (m_valid != 0) {
        if (m_lastTextured != 0) {
            fn_80361F14()->fn_80362E74(m_params, 3);
        } else {
            fn_80361F14()->fn_80362E78(m_params, 3);
        }
    }
}

// fn_8035EE80: invalidate
void UnkSRenderState_8035EB70::fn_8035EE80() {
    fn_80361EC4(fn_80361F14());
    m_valid = 0;
    m_dirty = 1;
}

void UnkSRenderState_8035EB70::fn_8035EEC0() {
    m_beginCount--;
    if (m_beginCount == 0) {
        fn_8035EBA8();
    }
}

#pragma dont_inline on
void UnkSRenderState_8035EB70::fn_8035EEF8() {
    if (m_beginCount == 0) {
        fn_8035EE80();
    }
    m_beginCount++;
}
#pragma dont_inline reset

// fn_8035EF3C: set textured
void UnkSRenderState_8035EB70::fn_8035EF3C(s32 textured) {
    if (m_textured == textured) {
        return;
    }
    m_textured = textured;
    m_dirty = 1;
}

void UnkSRenderState_8035EB70::fn_8035EF58() {
    if (m_dirty == 0) {
        return;
    }
    if (m_valid != 0) {
        if (m_lastTextured != 0) {
            fn_80361F14()->fn_80362E74(m_lastParams, 3);
        } else {
            fn_80361F14()->fn_80362E78(m_lastParams, 3);
        }
    }
    if (m_texList.Get() != 0) {
        m_texList.Get()->SetTexture(m_texture, m_params, 3);
        m_texList.Get()->SetWrap(m_wrapS, m_wrapT, m_params, 3);
        m_texList.Get()->SetFilter(m_texture, m_filter, m_params, 3);
    }
    fn_80361F14()->SetBlend(m_blend, m_params, 3);
    if (m_textured != 0) {
        fn_80361F14()->fn_803632A0(m_alpha, m_params, 3);
    } else {
        fn_80361F14()->fn_80363198(m_alpha, m_params, 3);
    }
    for (s32 i = 0; i < 3; i++) {
        m_lastParams[i] = m_params[i];
    }
    m_lastTextured = m_textured;
    m_valid = 1;
    m_dirty = 0;
}

void UnkSRenderState_8035EB70::fn_8035F148(s32 alpha) {
    if (m_alpha == alpha) {
        return;
    }
    m_alpha = alpha;
    m_dirty = 1;
}

void UnkSRenderState_8035EB70::fn_8035F164(s32 blend) {
    if (m_blend == blend) {
        return;
    }
    m_blend = blend;
    m_dirty = 1;
}

void UnkSRenderState_8035EB70::fn_8035F180(s32 filter) {
    if (m_filter == filter) {
        return;
    }
    m_filter = filter;
    m_dirty = 1;
}

void UnkSRenderState_8035EB70::fn_8035F19C(s32 s, s32 t) {
    if (m_wrapS == s && m_wrapT == t) {
        return;
    }
    m_wrapS = s;
    m_wrapT = t;
    m_dirty = 1;
}

inline int SameTexList(const RCPtr<CTexList> &a, const RCPtr<CTexList> &b) {
    if (a.m_object != 0 && b.m_object != 0) {
        return a.m_object->m_object == b.m_object->m_object;
    }
    return a.m_object == b.m_object;
}

void UnkSRenderState_8035EB70::fn_8035F1C8(const RCPtr<CTexList> &texList, s32 index) {
    if (!SameTexList(m_texList, texList) || m_texture != index) {
        m_texList = texList;
        m_texture = index;
        m_dirty = 1;
    }
}

// fn_8035F25C: get render state
UnkSRenderState_8035EB70 *fn_8035F25C() {
    static UnkSRenderState_8035EB70 s_state;
    return &s_state;
}


/* Shuts the library down (name inferred). */
// fn_8035F394: shutdown
void fn_8035F394() {
    fn_803602F8();
    fn_80362328();
}

/* Starts the library up (name inferred). */
void fn_8035F3B8() {
    fn_803603F4();
    fn_80362444();
}

/* Copies a loaded project file: the project part, and the texture part when the file has one (a
 * "CPAF" file, in either byte order).
 * Wave 52 (agent G5, probes/Game_csdLoader_W52G5c.py): matches. The file is a pointer to non-const:
 * through a const parameter the id load has no memory edge to the stmw and is scheduled before the
 * parameter copies (retail reads it after them); the swapped branch steps one byte pointer from the
 * file (`p = data; n = p[1]; p += 8;`), which puts its addi after the call's &n as in retail. */
#pragma dont_inline on
void fn_8035F3DC(void **project, u32 *projectSize, void **textures, u32 *texturesSize, void *data, u32 size) {
    u32 texturesLen;
    if (*(const u32 *)data == 'CPAF') {
        const u8 *p = (const u8 *)data + 8;
        u32 projectLen = ((const u32 *)data)[1];
        *project = fn_80360564(projectLen, "csdLoader.cpp", 0x1D7);
        *projectSize = projectLen;
        memcpy(*project, p, projectLen);
        p += projectLen;
        texturesLen = *(const u32 *)p;
        *textures = fn_80360564(texturesLen, "csdLoader.cpp", 0x1E0);
        *texturesSize = texturesLen;
        memcpy(*textures, p + 4, texturesLen);
    } else if (*(const u32 *)data == 'FAPC') {
        const u8 *p = (const u8 *)data;
        u32 n = ((const u32 *)p)[1];
        p += 8;
        fn_8035E528(&n, 4);
        *project = fn_80360564(n, "csdLoader.cpp", 0x1EE);
        *projectSize = n;
        memcpy(*project, p, n);
        p += n;
        n = *(const u32 *)p;
        fn_8035E528(&n, 4);
        *textures = fn_80360564(n, "csdLoader.cpp", 0x1F8);
        *texturesSize = n;
        memcpy(*textures, p + 4, n);
    } else {
        *textures = 0;
        *project = fn_80360564(size, "csdLoader.cpp", 0x200);
        *projectSize = size;
        *texturesSize = 0;
        memcpy(*project, data, size);
    }
}
#pragma dont_inline reset


/* A chunk of a project file. */
struct SChunk {
    u32 m_id;
    u32 m_size;
    u32 m_offset;
};

/* The header of a project file. */
struct SFileHeader {
    u32 m_id;
    u32 field_0x4;
    s32 m_chunkCount;
    u32 m_dataOffset;
    u32 field_0x10;
    u32 m_relocOffset;
};

/* The relocation table of a project file. */
struct SRelocTable {
    u32 field_0x0;
    u32 field_0x4;
    s32 m_count;
    u32 field_0xC;
    u32 m_offsets[1];
};

/* Relocates a loaded project file in place and finds its project chunk. */
// fn_8035F574: relocate file
void fn_8035F574(void **project, void *data) {
    s32 count;
    u8 *base;
    u8 *ptr;
    s32 i;
    u32 size;
    if (project == 0) {
        return;
    }
    if (project != 0) {
        *project = 0;
    }
    if (((SFileHeader *)data)->m_id != lbl_805859E0) {
        return;
    }
    count = ((SFileHeader *)data)->m_chunkCount;
    ptr = (u8 *)data + ((SFileHeader *)data)->m_dataOffset;
    base = ptr;
    {
        SRelocTable *relocs = (SRelocTable *)((u8 *)data + ((SFileHeader *)data)->m_relocOffset);
        u32 *offset = relocs->m_offsets;
        for (i = relocs->m_count; i > 0; i--) {
            u32 *p = (u32 *)(base + (*offset++ & ~3));
            *p += (u32)base;
        }
    }

    for (i = 0; i < count; i++) {
        if (((SChunk *)ptr)->m_id == 'nCPJ') {
            if (project != 0) {
                *project = base + ((SChunk *)ptr)->m_offset;
            }
        } else if (((SChunk *)ptr)->m_id == lbl_80585A14) {
            return;
        }
        if (fn_80361F14()->fn_80363BE8()) {
            u32 v = ((SChunk *)ptr)->m_size;
            size = (v >> 24) | ((v >> 8) & 0xFF00) | ((v & 0xFF00) << 8) | (v << 24);
        } else {
            size = ((SChunk *)ptr)->m_size;
        }
        ptr += size;
        ptr += 8;
    }
}


struct UnkSProjectNode_8035F778;
void fn_8035F778(UnkSProjectNode_8035F778 *node);

struct UnkSProjectRoot_8035F694 {
    UnkSProjectNode_8035F778 *m_root;
};

void fn_8035F7F8(UnkSProjectRoot_8035F694 *project);

/* Relocates a loaded project file and prepares its casts. */
void fn_8035F694(UnkSProjectRoot_8035F694 **project, void *data) {
    fn_8035F574((void **)project, data);
    fn_8035F7F8(*project);
}

/* Sets the derived flags of a layer's casts. */
// fn_8035F6C8: prepare layer
void fn_8035F6C8(UnkSLayerInfo_8035DE60 *layer) {
    UnkSCastInfo_8035CDCC *cast;
    s32 i;
    u32 flags;
    for (i = 0; i < layer->m_castCount; i++) {
        cast = layer->m_casts[i];
        flags = cast->m_mode;
        if ((flags & 0xD000) == 0) {
            if (flags & 1) {
                cast->m_mode = flags | 0x300;
            }
            if (cast->m_mode & 4) {
                cast->m_mode |= 0xC00;
            }
        }
    }
}


#pragma dont_inline on
// fn_8035F724: prepare scene
void fn_8035F724(UnkSSceneInfo_8035CDCC *scene) {
    for (s32 i = 0; i < scene->m_layerCount; i++) {
        fn_8035F6C8(&scene->m_layers[i]);
    }
}
#pragma dont_inline reset

/* A node of a project's scene tree (see Game/csdAccess.cpp). */
struct UnkSProjectNode_8035F778 {
    s32 m_sceneCount;
    UnkSSceneInfo_8035CDCC **m_scenes;
    void *m_sceneIndex;
    s32 m_childCount;
    UnkSProjectNode_8035F778 *m_children;
    void *m_childIndex;
};

#pragma dont_inline on
// fn_8035F778: prepare tree
void fn_8035F778(UnkSProjectNode_8035F778 *node) {
    for (s32 i = 0; i < node->m_sceneCount; i++) {
        fn_8035F724(node->m_scenes[i]);
    }
    for (s32 i = 0; i < node->m_childCount; i++) {
        fn_8035F778(&node->m_children[i]);
    }
}
#pragma dont_inline reset

// fn_8035F7F8: prepare project
void fn_8035F7F8(UnkSProjectRoot_8035F694 *project) {
    fn_8035F778(project->m_root);
}

} // namespace CSD
} // namespace Chao
