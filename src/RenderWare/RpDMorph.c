/* RenderWare: RpDMorph (plugin 0x122, rwID_DMORPHPLUGIN), 0x80443A74..0x804448B8: the atomic half
 * of the delta morph plugin (applying the target weights to the geometry's vertex arrays, the
 * atomic callbacks and attach, the weights and the animation playing them), the engine callbacks
 * that create and destroy the GameCube pipeline, and the plugin's attach (fn_8044484C). Its .sbss
 * is the atomic plugin offset alone (0x805F1430, padded to 8 bytes), its .sdata the engine
 * plugin's 8-byte block (0x805EDD68) and its .sdata2 pool 0x805FAFA0..0x805FAFB0 (padded); the
 * GameCube instance code after it (RenderWare/RpDMorphGameCube.c) has its own pool.
 * Built as C without lmw/stmw at -O4,p, inlining only what is declared inline, in definition order
 * (cflags_rw_c; the auto-inlining sets cflags_rw_r3, _r5 and _r6 lose one). Names are inferred from
 * behavior; the plugin's types are in Game/rw/r1.h.
 * Wave 42: fn_80444630 matches with the next frame looked up through *frames twice; the render
 * callback reads the delta arrays by a second index next to the point index (retail's per-run
 * copy of the source pointer), its colour loop reads the two weights once per point and masks
 * each converted byte with & 0xFF (retail keeps the clrlwi); the copy callback takes the source
 * atomic as a pointer to const (the render callback's load moves above the animation store).
 * NonMatching: fn_80443A74 (42 of 347 rows: the target loop's saved registers r16-r21 rotate, and
 * three of the four run loops copy the zeroed run counter into the point counter, which GC/2.7
 * only does for a loop in an inline function, where its scratch registers come out differently;
 * probes/RenderWare_RpDMorph_W42*), fn_80444088 (17 of 70: retail gives the destination atomic
 * r31 and the source r27; as an inline function behind the callback it is 13, the count and the
 * source's data still trading places), fn_804443A0 (20 of 164: retail loads the weights into r0
 * and moves them into the data pointer's r31 after the animation state is read, and its counters
 * take r26; GC/2.7 gives the weights r26 and the counter r31. Wave 44: the animation state's size
 * is a signed variable in R1DMorphAtomicCreateAnimation, which gives retail's order around its
 * allocation, 30 -> 20 rows, see RpDMorphGeometry.c). Wave 45 (probes/RenderWare_RpDMorph_W45e.py,
 * W45f): one exit for the stop and start paths and the stop loop written in place take it to 14
 * rows: retail still reads the weights pointer into r0 and copies it into the data pointer's r31
 * (one instruction more), and the new weights' byte size takes r26, ours r27; the body as an
 * inline copy helper keeps fn_80444088 at 13 rows (W45-W45d). Wave 47 (W47, W47b, alloctrace):
 * fn_80444088's destination atomic has degree 28 and is pushed in the first pass; one neighbour
 * more would colour it first (retail r31). Getters for the count and the data, and wrappers that
 * return memcpy's or memset's result, add none.
 * Wave 49: a `size = count * sizeof(float)` local live across the copy-or-clear test gives the
 * destination its 29th neighbour (retail's r31) but computes the size once where retail computes
 * it in each arm (14 rows); colsim then also wants the destination data numbered between the
 * byte size and the count. fn_804443A0: colsim finds no single change (values r31, i r26).
 * Wave 52 (R4): fn_80443A74's normal loop as a static inline with its own run/point/k gives
 * retail's `li run,0; mr point,run` (wave 51's lever; probes/RenderWare_RpDMorph_W52R4c.py) but
 * other volatile registers in the expansion (55 rows; no parameter or declaration order moves
 * them, W52R4e/f; colsim wants the column counter j numbered with the declared locals), and
 * walking the delta pointer itself loses retail's per-run copy (W52R4d). fn_804443A0: the start
 * loop as an inline stepping the weights parameter (60 rows) and spellings of the weights read
 * (casts, getters, an index, a u8/u32 pointer) leave the load in the variable, never retail's
 * `lwz r0` + `mr r31,r0` (W52R4.py, W52R4b.py). fn_80444088: the count's type and the byte
 * size's spelling at memcpy/memset change nothing (W52R4g).
 * Wave 53 (R4): fn_80444088 traced again: colsim wants the destination numbered above the count
 * (pushed last); no parameter, inline or copy form moves it (probes/RenderWare_RpDMorph_W53R4.py).
 * Wave 54 (R4): fn_80444088 MATCHES (see its comment). fn_804443A0 (14 rows): the weights' copy
 * as a second local, with or without opt_propagation/opt_lifetimes off, never gives retail's
 * `lwz r0` + `mr r31,r0` (probes/RenderWare_RpDMorph_W54R4e.py).
 * Wave 55 (R4): the unit LINKS. fn_80443A74: the run and point counters are function locals shared
 * by the four delta loops (the first loop's webs keep the declared numbers, the later loops' webs
 * are split off as temporaries, so their second zero is retail's `mr` copy of the first; colsim had
 * asked for loop 1's run numbered with the function's locals), k is stepped in the column loop's
 * header (retail's increment order), and the colour bytes are subtracted and added as
 * `(u8)(s32)(w * change[c])`: with `& 0xFF` the stores' truncations were deleted after allocation
 * and the block was scheduled again (probes/RenderWare_RpDMorph_W55R4e.py). fn_804443A0: the
 * weights stored as values[i] (a strength-reduced pointer started by retail's `mr r31,r0`) with
 * values declared after the state, and CreateValues' byte size a caller local written through a
 * pointer (W55R4c, W55R4d). */
#include <dolphin/types.h>
#include "Game/rw/r1.h"

extern u8 *lbl_805F15B4;

s32 lbl_805F1430;

/* The engine plugin's block: the pipeline is created with the first engine instance. */
static s32 s_engine[2] = {0, 0};

typedef void (*R1Callback)(void);

u32 fn_80443A54(const void *geometry);
u32 fn_8047DC28(u32, ...);
void fn_8047DB84(void *);
void fn_80445CE0(u32 *, u32);
void fn_8045916C(R1Geometry *, u32);
void fn_804591C4(R1Geometry *);
s32 fn_80458B6C(u32, u32, R1Callback, R1Callback, R1Callback);
s32 fn_80458C28(u32, R1Callback);
s32 fn_80458C5C(u32, R1Callback);
void fn_80445C38(u32);
void fn_80445C9C(void);
s32 fn_80485D78(u32, u32, R1Callback, R1Callback);
s32 fn_804437B0(void);
void fn_80444284(u32 *);
void fn_804442A4(u32 *, u32);

/* The atomic's render callback: adds each target whose weight changed since the last render,
 * scaled by the change, to the geometry's vertex arrays (a target's runs byte: bit 7 set, the next
 * count points carry deltas; clear, skip count points), then calls the atomic's own callback. */
R1Atomic *fn_80443A74(R1Atomic *atomic) {
    R1DMorphAtomicData *atomicData;
    R1DMorphGeometryData *data;
    R1Geometry *geometry;
    R1DMorphTarget *target;
    R1V3d *vertices;
    R1V3d *normals;
    u8 *preLitLum;
    float *texCoords;
    u32 run;
    u32 point;
    R1V3d *deltaVertices;
    R1V3d *deltaNormals;
    u8 *deltaPreLitLum;
    float *deltaTexCoords;
    u32 i;
    atomicData = (R1DMorphAtomicData *)((u8 *)atomic + lbl_805F1430);
    data = *(R1DMorphGeometryData **)((u8 *)atomic->m_geometry + lbl_805F1428);
    if (data != NULL && atomicData->m_values != NULL) {
        geometry = atomic->m_geometry;
        vertices = geometry->m_morphTarget->m_vertices;
        normals = geometry->m_morphTarget->m_normals;
        preLitLum = geometry->m_preLitLum;
        texCoords = geometry->m_texCoords;
        for (i = 0; i < data->m_numTargets; i++) {
            if (atomicData->m_values[i] != data->m_currentValues[i]) {
                float delta = atomicData->m_values[i] - data->m_currentValues[i];
                target = &data->m_targets[i];
                deltaVertices = target->m_vertices;
                deltaNormals = target->m_normals;
                deltaPreLitLum = (u8 *)target->m_preLitLum;
                deltaTexCoords = target->m_texCoords;
                fn_8045916C(geometry, target->m_lockFlags);
                if (target->m_flags & 2) {
                    u32 k = 0;
                    run = 0;
                    point = 0;
                    for (; run < target->m_runsSize; run++) {
                        u8 code = target->m_runs[run];
                        if (code & 0x80) {
                            u8 j;
                            for (j = 0; j < (target->m_runs[run] & 0x7F); j++, k++) {
                                vertices[point].x += delta * deltaVertices[k].x;
                                vertices[point].y += delta * deltaVertices[k].y;
                                vertices[point].z += delta * deltaVertices[k].z;
                                point++;
                            }
                        } else {
                            point += code & 0x7F;
                        }
                    }
                }
                if (target->m_flags & 0x10) {
                    u32 k = 0;
                    run = 0;
                    point = 0;
                    for (; run < target->m_runsSize; run++) {
                        u8 code = target->m_runs[run];
                        if (code & 0x80) {
                            u8 j;
                            for (j = 0; j < (target->m_runs[run] & 0x7F); j++, k++) {
                                normals[point].x += delta * deltaNormals[k].x;
                                normals[point].y += delta * deltaNormals[k].y;
                                normals[point].z += delta * deltaNormals[k].z;
                                point++;
                            }
                        } else {
                            point += code & 0x7F;
                        }
                    }
                }
                if (target->m_flags & 8) {
                    u32 k = 0;
                    run = 0;
                    point = 0;
                    for (; run < target->m_runsSize; run++) {
                        u8 code = target->m_runs[run];
                        if (code & 0x80) {
                            u8 j;
                            for (j = 0; j < (target->m_runs[run] & 0x7F); j++, k++) {
                                u8 *change = &deltaPreLitLum[k * 4];
                                u8 *colour = &preLitLum[point * 4];
                                float current = data->m_currentValues[i];
                                float value = atomicData->m_values[i];
                                colour[3] -= (u8)(s32)(current * change[3]);
                                colour[2] -= (u8)(s32)(current * change[2]);
                                colour[1] -= (u8)(s32)(current * change[1]);
                                colour[0] -= (u8)(s32)(current * change[0]);
                                colour[3] += (u8)(s32)(value * change[3]);
                                colour[2] += (u8)(s32)(value * change[2]);
                                colour[1] += (u8)(s32)(value * change[1]);
                                colour[0] += (u8)(s32)(value * change[0]);
                                point++;
                            }
                        } else {
                            point += code & 0x7F;
                        }
                    }
                }
                if (target->m_flags & 4) {
                    u32 k = 0;
                    run = 0;
                    point = 0;
                    for (; run < target->m_runsSize; run++) {
                        u8 code = target->m_runs[run];
                        if (code & 0x80) {
                            u8 j;
                            for (j = 0; j < (target->m_runs[run] & 0x7F); j++, k++) {
                                texCoords[point * 2] += delta * deltaTexCoords[k * 2];
                                texCoords[point * 2 + 1] += delta * deltaTexCoords[k * 2 + 1];
                                point++;
                            }
                        } else {
                            point += code & 0x7F;
                        }
                    }
                }
                fn_804591C4(geometry);
            }
            data->m_currentValues[i] = atomicData->m_values[i];
        }
    }
    atomicData->m_renderCallBack(atomic);
    return atomic;
}

u8 *fn_80443FE0(u8 *base) {
    u32 *target = (u32 *)(base + lbl_805F1430);
    target[0] = 0;
    target[1] = 0;
    target[2] = 0;
    return base;
}

void *fn_80443FFC(u8 *base) {
    u32 *target = (u32 *)(base + lbl_805F1430);
    if (target[0] != 0) {
        ((void (*)(void *))*(u32 *)(lbl_805F15B4 + 0x10C))((void *)target[0]);
        target[0] = 0;
    }
    if (target[1] != 0) {
        ((void (*)(void *))*(u32 *)(lbl_805F15B4 + 0x10C))((void *)target[1]);
        target[1] = 0;
    }
    target[2] = 0;
    return base;
}

/* Gives an atomic's plugin data a cleared weight per target of its geometry. The byte size is
 * written through a pointer to the caller's local (wave 55: as the caller's own declared local it
 * takes retail's register in fn_804443A0, and `*&bytes` folds back into it). */
static inline R1Atomic *R1DMorphAtomicCreateValues(R1Atomic *atomic, R1DMorphAtomicData *data, u32 *bytes) {
    *bytes = fn_80443A54(atomic->m_geometry) * sizeof(float);
    data->m_values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(*bytes, 0x30122);
    if (data->m_values == NULL) {
        u32 error[2];
        error[0] = 0x122;
        error[1] = fn_8047DC28(0x80000013, *bytes);
        fn_8047DB84(error);
        return NULL;
    }
    memset(data->m_values, 0, *bytes);
    return atomic;
}

/* R1DMorphAtomicCreateValues with the byte size computed by the caller (source-only helper: the copy
 * callback's size is a local of its own, which gives retail's registers). */
static inline R1Atomic *R1DMorphAtomicCreateValuesSized(R1Atomic *atomic, R1DMorphAtomicData *data, u32 bytes) {
    data->m_values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);
    if (data->m_values == NULL) {
        u32 error[2];
        error[0] = 0x122;
        error[1] = fn_8047DC28(0x80000013, bytes);
        fn_8047DB84(error);
        return NULL;
    }
    memset(data->m_values, 0, bytes);
    return atomic;
}

/* Atomic copy callback: the weights (cleared when the source has none) and the render callback;
 * the animation is not copied. Wave 54 (R4): the memcpy size as a local kept by opt_propagation off
 * gives the destination its 29th neighbour (retail's r31), the byte size as a caller local passed
 * to the sized helper numbers it between srcData and dstData (colsim), and the dead `count = 0`
 * kept by opt_dead_assignments off is deleted by the allocator, so the entry block is scheduled
 * again and the geometry load goes ahead of the source's copy, as in retail
 * (probes/RenderWare_RpDMorph_W54R4*.py). */
#pragma opt_propagation off
#pragma opt_dead_assignments off
void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {
    u32 count = 0;
    R1DMorphAtomicData *dstData;
    u32 bytes;
    u32 size;
    const R1DMorphAtomicData *srcData;
    if (src->m_geometry != NULL) {
        count = fn_80443A54(src->m_geometry);
        if (count != 0) {
            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);
            dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);
            bytes = fn_80443A54(dst->m_geometry) * sizeof(float);
            if (R1DMorphAtomicCreateValuesSized(dst, dstData, bytes) != NULL) {
                if (srcData->m_values != NULL) {
                    size = count * sizeof(float);
                    memcpy(dstData->m_values, srcData->m_values, size);
                } else {
                    memset(dstData->m_values, 0, count * sizeof(float));
                }
            }
            dstData->m_animation = NULL;
            dstData->m_renderCallBack = srcData->m_renderCallBack;
        }
    }
    return dst;
}
#pragma opt_dead_assignments reset
#pragma opt_propagation reset


u32 fn_804441A0(u32 *object) {
    if (fn_80443A54((u8 *)object[6]) != 0) {
        fn_80444284(object);
    }
    return 1;
}

u32 fn_804441E4(u32 *first) {
    fn_804442A4(first, 1);
    return 1;
}

u32 fn_8044420C(void) {
    s32 result = fn_80458B6C(0xC, 0x122, (R1Callback)fn_80443FE0,
                             (R1Callback)fn_80443FFC, (R1Callback)fn_80444088);
    lbl_805F1430 = result;
    if (result < 0) return 0;
    fn_80458C28(0x122, (R1Callback)fn_804441A0);
    fn_80458C5C(0x122, (R1Callback)fn_804441E4);
    return 1;
}

void fn_80444284(u32 *object) {
    u32 previous = object[0x12];
    *(u32 *)((u8 *)object + lbl_805F1430 + 8) = previous;
    object[0x12] = (u32)fn_80443A74;
}

void fn_804442A4(u32 *object, u32 value) {
    u32 *target = (u32 *)((u8 *)object + lbl_805F1430);
    if (target[2] != 0) {
        object[0x12] = target[2];
        target[2] = 0;
    }
    fn_80445CE0(object, value);
}

void *fn_804442E4(u32 *object) {
    u32 *target = (u32 *)((u8 *)object + lbl_805F1430);
    if (target[0] == 0) {
        u32 bytes = fn_80443A54((u8 *)object[6]) * 4;
        target[0] = (u32)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);
        if (target[0] == 0) {
            u32 error[2];
            error[0] = 0x122;
            error[1] = fn_8047DC28(0x80000013, bytes);
            fn_8047DB84(error);
        } else {
            memset((void *)target[0], 0, bytes);
        }
    }
    return (void *)target[0];
}

#define R1DMorphAtomicGetData(atomic) ((R1DMorphAtomicData *)((u8 *)(atomic) + lbl_805F1430))

/* The animation state block of an atomic: the frame pointers behind the frame times. */
static inline R1Atomic *R1DMorphAtomicCreateAnimation(R1Atomic *atomic) {
    u32 count = fn_80443A54(atomic->m_geometry);
    s32 bytes = count * (sizeof(float) + sizeof(R1DMorphFrame *)) + sizeof(R1DMorphAtomicAnimation);
    R1DMorphAtomicAnimation *animation =
        (R1DMorphAtomicAnimation *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);
    if (animation == NULL) {
        u32 error[2];
        error[0] = 0x122;
        error[1] = fn_8047DC28(0x80000013, bytes);
        fn_8047DB84(error);
        return NULL;
    }
    memset(animation, 0, bytes);
    animation->m_frameTimes = (float *)(animation + 1);
    animation->m_currentFrames = (R1DMorphFrame **)(animation->m_frameTimes + count);
    R1DMorphAtomicGetData(atomic)->m_animation = animation;
    return atomic;
}

/* Sets the animation playing the atomic's target weights (each interpolator starts on its first
 * frame), or with NULL stops it. 
 * Wave 55: matches (see the file comment). */
static inline void R1DMorphAtomicStopAnimation(R1Atomic *atomic, R1DMorphAtomicData *data) {
    u32 i;
    u32 offset;
    for (offset = 0, i = 0; i < fn_80443A54(atomic->m_geometry); i++, offset += sizeof(R1DMorphFrame *)) {
        *(R1DMorphFrame **)((u8 *)data->m_animation->m_currentFrames + offset) = NULL;
    }
    data->m_animation->m_animation = NULL;
}

R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {
    R1DMorphAtomicData *data = R1DMorphAtomicGetData(atomic);
    if (animation == NULL) {
        if (data->m_animation != NULL) {
            u32 i;
            for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {
                data->m_animation->m_currentFrames[i] = NULL;
            }
            data->m_animation->m_animation = NULL;
        }
    } else {
    u32 bytes;
    if (data->m_animation == NULL && R1DMorphAtomicCreateAnimation(atomic) == NULL) return NULL;
    if (data->m_values == NULL && R1DMorphAtomicCreateValues(atomic, R1DMorphAtomicGetData(atomic), &bytes) == NULL) {
        return NULL;
    }
    {
        u32 i;
        R1DMorphAtomicAnimation *state;
        float *values;
        values = data->m_values;
        state = data->m_animation;
        state->m_animation = animation;
        state->m_time = 0.0f;
        for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {
            if (i < animation->m_numInterpolators && animation->m_interpolators[i].m_frames != NULL) {
                state->m_currentFrames[i] = animation->m_interpolators[i].m_frames;
                state->m_frameTimes[i] = 0.0f;
                values[i] = animation->m_interpolators[i].m_frames->m_startValue;
            } else {
                state->m_currentFrames[i] = NULL;
                state->m_frameTimes[i] = 0.0f;
                values[i] = 0.0f;
            }
        }
    }
    }
    return atomic;
}

/* Advances the atomic's animation by delta: each interpolator moves along its frame chain (a
 * frame with no successor ends it) and sets its target's weight; the animation's callback is
 * called when any of them looped back to an earlier frame. */
R1Atomic *fn_80444630(R1Atomic *atomic, float delta) {
    R1DMorphAtomicData *data = R1DMorphAtomicGetData(atomic);
    R1DMorphAtomicAnimation *state = data->m_animation;
    R1DMorphFrame **frames;
    float *times;
    s32 looped = 0;
    u32 i;
    state->m_time += delta;
    frames = state->m_currentFrames;
    times = state->m_frameTimes;
    for (i = 0; i < fn_80443A54(atomic->m_geometry); i++) {
        if (*frames != NULL) {
            *times += delta;
            while (*times > (*frames)->m_duration) {
                R1DMorphFrame *frame;
                *times -= (*frames)->m_duration;
                if ((*frames)->m_nextFrame == (u32)-1) {
                    *frames = NULL;
                    break;
                }
                frame = &state->m_animation->m_interpolators[i].m_frames[(*frames)->m_nextFrame];
                looped |= *frames > frame;
                *frames = frame;
            }
            if (*frames != NULL) {
                R1DMorphFrame *frame = *frames;
                data->m_values[i] =
                    frame->m_startValue + *times * frame->m_recipDuration * (frame->m_endValue - frame->m_startValue);
            }
        }
        frames++;
        times++;
    }
    if (looped && state->m_callBack != NULL) {
        state->m_callBack(atomic, state->m_callBackData);
    }
    return atomic;
}

void *fn_804447B0(u32 *object) {
    if (s_engine[1] == 0) {
        fn_80445C38(1);
    }
    s_engine[1]++;
    return object;
}

void *fn_80444808(u32 *object) {
    if (--s_engine[1] == 0) {
        fn_80445C9C();
    }
    return object;
}

u32 fn_8044484C(void) {
    s32 result = fn_80485D78(0, 0x122, (R1Callback)fn_804447B0, (R1Callback)fn_80444808);
    u32 initialized;
    if (result < 0) return 0;
    if (fn_804437B0() == 0) return 0;
    initialized = fn_8044420C();
    return ((0 - initialized) | initialized) >> 31;
}
