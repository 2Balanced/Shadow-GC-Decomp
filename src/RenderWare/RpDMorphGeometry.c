/* RenderWare: RpDMorph (plugin 0x122, rwID_DMORPHPLUGIN), 0x80442B98..0x80443A74: a delta morph
 * animation's destroy and stream read functions, then the plugin's geometry extension (named delta
 * targets: vertex, normal, colour and texture-coordinate delta arrays with a bounding sphere), its
 * geometry callbacks, the geometry half of the attach and the target array's create and destroy.
 * Its .sbss is the geometry plugin offset alone (0x805F1428, padded to 8 bytes); the atomic half
 * (RenderWare/RpDMorph.c) has its own offset after it. The animation functions may be a file of
 * their own: they reach no data, so nothing in the binary places a cut there.
 * Built as C without lmw/stmw at -O4,p, inlining only what is declared inline, in definition order
 * (cflags_rw_c; cflags_rw_r3, _r5 and _r6 give the same code here). Names are inferred from
 * behavior; the types are in Game/rw/r1.h.
 * Wave 42: the stream reader keeps one size variable for every allocation and array of a target
 * (retail's r23), and computes the delta block's size as the stride first, then `*=` the point
 * count (the count then stays in r11 as retail has it); the geometry is a typed local made from
 * the callback's object.
 * Wave 44: the frame allocation's size is a signed variable (fn_80442C24). Passing it to the
 * allocator's unsigned parameter sends the argument through a temporary, so the multiplication no
 * longer outranks the allocation hint's lis when the block is scheduled: retail's order (hint,
 * size, interpolator; address before the argument move). The unit links. */
#include <dolphin/types.h>
#include "Game/rw/r1.h"

extern u8 *lbl_805F15B4;

s32 lbl_805F1428;

int fn_8047CF50(void *, u32, void *, void *);
u32 fn_8047D350(void *, void *, u32);
u32 fn_8047D458(void *, void *, u32);
u32 fn_8047D784(void *, void *, u32);
u32 fn_8047D868(void *, void *, u32);
u32 fn_80480D4C(void *, void *, u32);
u32 fn_80480ED0(void *, void *, u32);
u32 fn_8047DC28(u32, ...);
void fn_8047DB84(void *);
s32 fn_8045994C(u32, u32, void *, void *, void *);
s32 fn_8045998C(u32, void *, void *, void *);
void *fn_8044382C(void *geometry, u32 numTargets);
void *fn_80443908(void *geometry);
void *fn_804439A8(void *geometry, u32 index);

typedef struct R1Error {
    s32 pluginID;
    s32 errorCode;
} R1Error;

static inline void *rwAlloc(u32 size, u32 tag) {
    return ((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(size, tag);
}
static inline void rwFree(void *memory) {
    ((void (*)(void *))*(u32 *)(lbl_805F15B4 + 0x10C))(memory);
}

#define R1DMorphGetData(geometry) (*(R1DMorphGeometryData **)((u8 *)(geometry) + lbl_805F1428))

u32 fn_80442B98(R1DMorphAnimation *animation) {
    u32 i;
    R1DMorphInterpolator *interpolator = animation->m_interpolators;
    for (i = 0; i < animation->m_numInterpolators; i++) {
        if (interpolator->m_frames != NULL) rwFree(interpolator->m_frames);
        interpolator++;
    }
    rwFree(animation);
    return 0;
}

/* The animation and its interpolators in one block, every interpolator empty. */
static inline R1DMorphAnimation *R1DMorphAnimationCreate(u32 numInterpolators) {
    R1DMorphAnimation *animation;
    u32 size = numInterpolators * sizeof(R1DMorphInterpolator) + sizeof(R1DMorphAnimation);
    animation = (R1DMorphAnimation *)rwAlloc(size, 0x3001E);
    if (animation == NULL) {
        R1Error error;
        error.pluginID = 0x122;
        error.errorCode = fn_8047DC28(0x80000013, size);
        fn_8047DB84(&error);
        return NULL;
    } else {
        u32 i;
        R1DMorphInterpolator *interpolator;
        animation->m_numInterpolators = numInterpolators;
        animation->m_interpolators = (R1DMorphInterpolator *)(animation + 1);
        interpolator = animation->m_interpolators;
        for (i = 0; i < numInterpolators; i++) {
            interpolator->m_numFrames = 0;
            interpolator->m_frames = NULL;
            interpolator++;
        }
    }
    return animation;
}

/* An interpolator's frames, cleared, none linked yet. */
static inline R1DMorphAnimation *R1DMorphAnimationCreateFrames(R1DMorphAnimation *animation,
                                                               u32 index, u32 numFrames) {
    s32 size;
    R1DMorphInterpolator *interpolator;
    u32 i;
    size = numFrames;
    size *= sizeof(R1DMorphFrame);
    interpolator = &animation->m_interpolators[index];
    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, 0x30122);
    if (interpolator->m_frames == NULL) {
        R1Error error;
        error.pluginID = 0x122;
        error.errorCode = fn_8047DC28(0x80000013, size);
        fn_8047DB84(&error);
        return NULL;
    }
    memset(interpolator->m_frames, 0, size);
    for (i = 0; i < numFrames; i++) {
        interpolator->m_frames[i].m_nextFrame = (u32)-1;
    }
    interpolator->m_numFrames = numFrames;
    return animation;
}

/* Stream read of an animation: four words (the version, at most 0x100, and the interpolator
 * count third), then per interpolator its frame count and its frames. */
R1DMorphAnimation *fn_80442C24(void *stream) {
    u32 length;
    u32 chunkVersion;
    u32 version;
    u32 field1;
    u32 numInterpolators;
    u32 field3;
    R1DMorphAnimation *animation;
    u32 i;
    if (fn_8047CF50(stream, 1, &length, &chunkVersion) == 0) return NULL;
    if (fn_8047D868(stream, &version, 4) == 0 || fn_8047D868(stream, &field1, 4) == 0 ||
        fn_8047D868(stream, &numInterpolators, 4) == 0 || fn_8047D868(stream, &field3, 4) == 0) {
        return NULL;
    }
    if (version > 0x100) {
        R1Error error;
        error.pluginID = 0x122;
        error.errorCode = fn_8047DC28(0x80000004);
        fn_8047DB84(&error);
        return NULL;
    }
    animation = R1DMorphAnimationCreate(numInterpolators);
    if (animation == NULL) return NULL;
    for (i = 0; i < numInterpolators; i++) {
        u32 numFrames;
        if (fn_8047D868(stream, &numFrames, 4) == 0) return NULL;
        if (numFrames != 0) {
            R1DMorphFrame *frame;
            u32 j;
            if (R1DMorphAnimationCreateFrames(animation, i, numFrames) == NULL) return NULL;
            frame = animation->m_interpolators[i].m_frames;
            for (j = 0; j < numFrames; j++) {
                if (fn_8047D784(stream, frame, 0x10) == 0 ||
                    fn_8047D868(stream, &frame->m_nextFrame, 4) == 0) {
                    return NULL;
                }
                frame++;
            }
        }
    }
    return animation;
}

/* The plugin's geometry constructor, destructor and copy (a no-op). */
void fn_80443044(void *geometry) {
    R1DMorphGetData(geometry) = NULL;
}

void *fn_80443054(void *geometry) {
    R1DMorphGeometryData *data = R1DMorphGetData(geometry);
    if (data != NULL && data->m_numTargets != 0) {
        fn_80443908(geometry);
    }
    R1DMorphGetData(geometry) = NULL;
    return geometry;
}

void fn_804430AC(void) {}

/* The size of a target's delta arrays per point. */
#define R1DMorphStride(flags)                                                                   \
    (((flags) & 2 ? sizeof(R1V3d) : 0) + ((flags) & 0x10 ? sizeof(R1V3d) : 0) +               \
     ((flags) & 8 ? sizeof(u32) : 0) + ((flags) & 4 ? 2 * sizeof(float) : 0))

/* Plugin 0x122's geometry stream read callback: the target count, then per target its name,
 * header, runs, delta arrays and bounding sphere. */
void *fn_804430B0(void *stream, s32 length, void *object, s32 offset, s32 size) {
    u32 numTargets;
    R1DMorphGeometryData *data;
    R1Geometry *geometry = (R1Geometry *)object;
    u32 i;
    if (fn_8047D868(stream, &numTargets, 4) == 0) return NULL;
    fn_8044382C(geometry, numTargets);
    data = R1DMorphGetData(geometry);
    for (i = 0; i < data->m_numTargets; i++) {
        R1DMorphTarget *target = &data->m_targets[i];
        u32 nameLength;
        u32 header[4];
        u32 bytes;
        if (fn_8047D868(stream, &nameLength, 4) == 0) return NULL;
        if (nameLength != 0) {
            target->m_name = (char *)rwAlloc(nameLength, 0x30122);
            if (target->m_name == NULL) {
                R1Error error;
                error.pluginID = 0x122;
                error.errorCode = fn_8047DC28(0x80000013, nameLength);
                fn_8047DB84(&error);
                return NULL;
            }
            if (fn_80480D4C(stream, target->m_name, nameLength) == 0) return NULL;
        } else {
            target->m_name = NULL;
        }
        if (fn_8047D868(stream, header, 0x10) == 0) return NULL;
        target->m_flags = header[0];
        target->m_lockFlags = header[1];
        target->m_runsSize = header[2];
        target->m_numPoints = header[3];
        bytes = target->m_runsSize;
        target->m_runs = (u8 *)rwAlloc(bytes, 0x30122);
        if (target->m_runs == NULL) {
            R1Error error;
            error.pluginID = 0x122;
            error.errorCode = fn_8047DC28(0x80000013, bytes);
            fn_8047DB84(&error);
            return NULL;
        }
        if (fn_80480D4C(stream, target->m_runs, bytes) == 0) return NULL;
        if (target->m_numPoints == 0) {
            target->m_deltas = NULL;
        } else {
            u8 *next;
            bytes = R1DMorphStride(target->m_flags);
            bytes *= target->m_numPoints;
            target->m_deltas = rwAlloc(bytes, 0x30122);
            if (target->m_deltas == NULL) {
                R1Error error;
                error.pluginID = 0x122;
                error.errorCode = fn_8047DC28(0x80000013, bytes);
                fn_8047DB84(&error);
                return NULL;
            }
            next = (u8 *)target->m_deltas;
            if (target->m_flags & 2) {
                bytes = target->m_numPoints * sizeof(R1V3d);
                if (fn_8047D784(stream, next, bytes) == 0) return NULL;
                target->m_vertices = (R1V3d *)next;
                next += bytes;
            }
            if (target->m_flags & 0x10) {
                bytes = target->m_numPoints * sizeof(R1V3d);
                if (fn_8047D784(stream, next, bytes) == 0) return NULL;
                target->m_normals = (R1V3d *)next;
                next += bytes;
            }
            if (target->m_flags & 8) {
                bytes = target->m_numPoints * sizeof(u32);
                if (fn_80480D4C(stream, next, bytes) == 0) return NULL;
                target->m_preLitLum = (u32 *)next;
                next += bytes;
            }
            if (target->m_flags & 4) {
                if (fn_8047D784(stream, next, target->m_numPoints * 2 * sizeof(float)) == 0) return NULL;
                target->m_texCoords = (float *)next;
            }
        }
        if (fn_8047D784(stream, &target->m_boundingSphere, 0x10) == 0) return NULL;
        target->m_geometry = geometry;
    }
    return stream;
}

/* Plugin 0x122's geometry stream write callback: every target's name, header, runs, delta arrays
 * and bounding sphere. */
void *fn_80443474(void *stream, s32 length, const void *geometry, s32 offset, s32 size) {
    u32 header[4];
    u32 nameLength;
    R1DMorphGeometryData *data = R1DMorphGetData(geometry);
    u32 i;
    if (fn_8047D458(stream, data, 4) == 0) {
        return NULL;
    }
    for (i = 0; i < data->m_numTargets; i++) {
        R1DMorphTarget *target = &data->m_targets[i];
        nameLength = target->m_name != NULL
                         ? ((u32 (*)(const char *))*(u32 *)(lbl_805F15B4 + 0xF4))(target->m_name) + 1
                         : 0;
        if (fn_8047D458(stream, &nameLength, 4) == 0) {
            return NULL;
        }
        if (target->m_name != NULL && fn_80480ED0(stream, target->m_name, nameLength) == 0) {
            return NULL;
        }
        header[0] = target->m_flags;
        header[1] = target->m_lockFlags;
        header[2] = target->m_runsSize;
        header[3] = target->m_numPoints;
        if (fn_8047D458(stream, header, 0x10) == 0) {
            return NULL;
        }
        if (fn_80480ED0(stream, target->m_runs, target->m_runsSize) == 0) {
            return NULL;
        }
        if (target->m_numPoints != 0) {
            if ((target->m_flags & 2) != 0 &&
                fn_8047D350(stream, target->m_vertices, target->m_numPoints * sizeof(R1V3d)) == 0) {
                return NULL;
            }
            if ((target->m_flags & 0x10) != 0 &&
                fn_8047D350(stream, target->m_normals, target->m_numPoints * sizeof(R1V3d)) == 0) {
                return NULL;
            }
            if ((target->m_flags & 8) != 0 &&
                fn_80480ED0(stream, target->m_preLitLum, target->m_numPoints * sizeof(u32)) == 0) {
                return NULL;
            }
            if ((target->m_flags & 4) != 0 &&
                fn_8047D350(stream, target->m_texCoords, target->m_numPoints * 2 * sizeof(float)) == 0) {
                return NULL;
            }
        }
        if (fn_8047D350(stream, &target->m_boundingSphere, 0x10) == 0) {
            return NULL;
        }
    }
    return stream;
}

/* Plugin 0x122's geometry stream size callback. */
u32 fn_804436B0(const void *geometry) {
    R1DMorphGeometryData *data;
    u32 size;
    u32 i;
    R1DMorphTarget *target;
    u32 flags;
    size = 0;
    data = R1DMorphGetData(geometry);
    if (data != NULL) {
        size += 4;
        for (i = 0; i < data->m_numTargets; i++) {
            target = &data->m_targets[i];
            size += 4;
            flags = target->m_flags;
            if (target->m_name != NULL) {
                size += ((u32 (*)(const char *))*(u32 *)(lbl_805F15B4 + 0xF4))(target->m_name) + 1;
            }
            size += 0x10;
            size += target->m_runsSize;
            size += target->m_numPoints * R1DMorphStride(flags);
            size += 0x10;
        }
    }
    return size;
}

/* The geometry half of the plugin's attach. */
u32 fn_804437B0(void) {
    lbl_805F1428 = fn_8045994C(4, 0x122, fn_80443044, fn_80443054, fn_804430AC);
    if (lbl_805F1428 < 0) return 0;
    return ((u32)fn_8045998C(0x122, fn_804430B0, fn_80443474, fn_804436B0) >> 31) ^ 1;
}

/* Gives a geometry numTargets empty targets, with the current weights behind them. */
void *fn_8044382C(void *geometry, u32 numTargets) {
    s32 offset = lbl_805F1428;
    u32 bytes;
    R1DMorphGeometryData *data = *(R1DMorphGeometryData **)((u8 *)geometry + offset) =
        (R1DMorphGeometryData *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(
            sizeof(R1DMorphGeometryData), 0x30122);
    void *targets;
    if (data == NULL) return NULL;
    memset(data, 0, sizeof(R1DMorphGeometryData));
    data->m_numTargets = numTargets;
    bytes = numTargets * (sizeof(R1DMorphTarget) + sizeof(float));
    targets = rwAlloc(bytes, 0x30122);
    if (targets == NULL) {
        rwFree(data);
        return NULL;
    }
    memset(targets, 0, bytes);
    data->m_targets = (R1DMorphTarget *)targets;
    data->m_currentValues = (float *)((u8 *)targets + numTargets * sizeof(R1DMorphTarget));
    return geometry;
}

void *fn_80443908(void *geometry) {
    s32 offset = lbl_805F1428;
    R1DMorphGeometryData *data = *(R1DMorphGeometryData **)((u8 *)geometry + offset);
    u32 i;
    for (i = 0; i < data->m_numTargets; i++) {
        fn_804439A8(geometry, i);
    }
    rwFree(data->m_targets);
    rwFree(data);
    *(R1DMorphGeometryData **)((u8 *)geometry + offset) = NULL;
    return geometry;
}

void *fn_804439A8(void *geometry, u32 index) {
    R1DMorphTarget *target = &R1DMorphGetData(geometry)->m_targets[index];
    if (target->m_name != NULL) rwFree(target->m_name);
    if (target->m_runs != NULL) rwFree(target->m_runs);
    if (target->m_deltas != NULL) rwFree(target->m_deltas);
    memset(target, 0, sizeof(R1DMorphTarget));
    return geometry;
}

u32 fn_80443A54(const void *geometry) {
    R1DMorphGeometryData *data = R1DMorphGetData(geometry);
    return data != NULL ? data->m_numTargets : 0;
}
