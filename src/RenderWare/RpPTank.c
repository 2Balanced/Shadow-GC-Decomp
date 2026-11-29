/* RenderWare: RpPTank (plugin 0x12F, rwID_PTANKPLUGIN), 0x80447598..0x804485BC: the particle tank's
 * platform-independent part: the atomic extension's callbacks and the plugin's attach, laying out
 * the tank's particle arrays, creating a tank atomic, the render callback hook and the array
 * locks. The GameCube back end (pipeline, vertex writers) starts at 0x804485BC in its own file: its
 * .sbss starts at 0x805F1450 and its .sdata2 pool (0x805FB068) has 1.0f again. This file's data:
 * .rodata 0x8051BCA8..0x8051BCF0 (the array strides, and the UVs a new tank copies, padded to 8
 * bytes), .data 0x8056D6F8 (the default platform callbacks), .sbss 0x805F1448..0x805F1450,
 * .sdata2 0x805FB050..0x805FB068 and .sbss2 0x805FB550..0x805FB558 (the other defaults' initializers).
 * Built as C without lmw/stmw at -O4,p, inlining only what is declared inline, in definition order
 * (cflags_rw_c; cflags_rw_r3, _r5 and _r6 give the same code here). Names are inferred from
 * behavior. Wave 42: the two layout functions test each array's flag as an int set from
 * `(flags & bit) != 0` (retail's extrwi and compare with 1); the interleaved one asks for its block
 * with hint 0x30000 and does not clear the lock flags; the create function builds the defaults
 * from initialized locals (the pivot, size, colour and UVs initializers are its .sbss2, .sdata2
 * and .rodata objects), declared pivot first and stored size first. */
#include <dolphin/types.h>
#include "Game/rw/r1.h"

extern u8 *lbl_805F15B4;

/* C lays out tentative definitions in reverse order. */
s32 lbl_805F144C; /* the engine plugin offset */
s32 lbl_805F1448; /* the atomic extension offset */

typedef void (*R1Callback)(void);

void fn_804485BC(void);
void fn_80448610(void);
void fn_80448850(void);
void fn_80448A1C(void);
void fn_80448A24(void);
void fn_8045B270(void *material, void *texture);
s32 fn_80458B6C(u32, u32, R1Callback, R1Callback, void *);
s32 fn_80485D78(u32, u32, R1Callback, R1Callback);
void *fn_80456DD8(void);
void fn_80456FD8(R1Atomic *atomic);
void fn_80455EB4(void);

typedef struct R1V2d {
    float x;
    float y;
} R1V2d;

typedef struct R1RGBA {
    u8 red;
    u8 green;
    u8 blue;
    u8 alpha;
} R1RGBA;

typedef struct R1Matrix {
    R1V3d right;
    u32 flags;
    R1V3d up;
    u32 pad1;
    R1V3d at;
    u32 pad2;
    R1V3d pos;
    u32 pad3;
} R1Matrix;

/* A particle array: the first particle's data and the step to the next. */
typedef struct R1PTankArray {
    u8 *m_data;
    u32 m_stride;
} R1PTankArray;

/* The tank (0x138 bytes; the atomic extension points at it). */
typedef struct R1PTank {
    /* 0x000 */ u32 m_maxParticles;
    /* 0x004 */ s32 m_numParticles;
    /* 0x008 */ u32 field_0x8;
    /* 0x00C */ void *m_rawData;
    /* 0x010 */ R1AtomicCallBackRender m_renderCallBack;
    /* 0x014 */ void *m_callBacks[4]; /* allocate, create, instance, lock (the platform's) */
    /* 0x024 */ u8 field_0x24[0x18];
    /* 0x03C */ u32 m_lockFlags;
    /* 0x040 */ u32 m_instanceFlags;
    /* 0x044 */ u32 m_platFlags;
    /* 0x048 */ u32 field_0x48;
    /* 0x04C */ R1PTankArray m_arrays[9];
    /* 0x094 */ u32 field_0x94;
    /* 0x098 */ u32 m_numArrays;
    /* 0x09C */ u32 m_stride; /* of the interleaved layout, 0 otherwise */
    /* 0x0A0 */ u32 m_dataFlags;
    /* 0x0A4 */ u32 m_srcBlend;
    /* 0x0A8 */ u32 m_dstBlend;
    /* 0x0AC */ u32 m_vertexAlphaBlend;
    /* 0x0B0 */ R1V2d m_constPivot;
    /* 0x0B8 */ R1V2d m_constSize;
    /* 0x0C0 */ float m_constRotate;
    /* 0x0C4 */ R1RGBA m_constColor;
    /* 0x0C8 */ R1RGBA m_constVtxColor[4];
    /* 0x0D8 */ R1V2d m_constUV[4];
    /* 0x0F8 */ R1Matrix m_constMatrix;
} R1PTank;

/* 0x8051BCA8: the stride of each of the nine particle arrays. */
static const u32 s_strides[9] = {0xC, 0x40, 0xC, 8, 4, 0x10, 4, 0x10, 0x20};

/* 0x8056D6F8: the platform's callbacks a tank is created with. */
static u32 s_defaultCallbacks[4] = {0, (u32)fn_80448850, (u32)fn_80448A1C, (u32)fn_80448A24};

void fn_80447598(u8 *base) {
    *(u32 *)(base + lbl_805F1448) = 0;
}

/* Plugin 0x12F's destructor: frees the object's plugin data. */
void *fn_804475A8(void *object, s32 offset, s32 size) {
    if (*(u32 **)((u8 *)object + lbl_805F1448) != NULL) {
        fn_8045B270((void *)**(u32 **)(*(u8 **)((u8 *)object + 0x18) + 0x20), NULL);
        if ((*(u32 **)((u8 *)object + lbl_805F1448))[3] != 0) {
            ((void (*)(void *))*(u32 *)(lbl_805F15B4 + 0x10C))(
                (void *)(*(u32 **)((u8 *)object + lbl_805F1448))[3]);
        }
        ((void (*)(void *))*(u32 *)(lbl_805F15B4 + 0x10C))(*(u32 **)((u8 *)object + lbl_805F1448));
        *(u32 **)((u8 *)object + lbl_805F1448) = NULL;
    }
    return object;
}

u32 fn_80447640(void) {
    s32 result = fn_80485D78(4, 0x12F, (R1Callback)fn_804485BC, (R1Callback)fn_80448610);
    lbl_805F144C = result;
    if (result >= 0) {
        lbl_805F1448 = fn_80458B6C(4, 0x12F, (R1Callback)fn_80447598, (R1Callback)fn_804475A8, NULL);
        return ((u32)lbl_805F1448 >> 31) ^ 1;
    }
    return 0;
}

/* Lays the particle arrays out one after the other, each maxParticles long. */
u32 fn_804476B8(R1PTank *tank, u32 dataFlags, u32 platFlags) {
    int position = (dataFlags & 0x1) != 0;
    u32 result;
    int color = (dataFlags & 0x2) != 0;
    int size = (dataFlags & 0x4) != 0;
    int matrix = (dataFlags & 0x8) != 0;
    int normal = (dataFlags & 0x10) != 0;
    int rotate = (dataFlags & 0x20) != 0;
    int vtxColor = (dataFlags & 0x40) != 0;
    int vtx2TexCoords = (dataFlags & 0x80) != 0;
    int vtx4TexCoords = (dataFlags & 0x100) != 0;
    u32 bytes;
    u8 *data;
    tank->m_dataFlags &= ~0x1FF;
    tank->m_numArrays = 0;
    tank->m_lockFlags = 0;
    result = 0;
    bytes = 0;
    if (position == 1) {
        tank->m_numArrays++;
        tank->m_dataFlags |= 0x1;
        bytes += s_strides[0] * tank->m_maxParticles;
    }
    if (matrix == 1) {
        tank->m_numArrays++;
        tank->m_dataFlags |= 0x8;
        bytes += s_strides[1] * tank->m_maxParticles;
    }
    if (normal == 1) {
        tank->m_numArrays++;
        tank->m_dataFlags |= 0x10;
        bytes += s_strides[2] * tank->m_maxParticles;
    }
    if (size == 1) {
        tank->m_numArrays++;
        tank->m_dataFlags |= 0x4;
        bytes += s_strides[3] * tank->m_maxParticles;
    }
    if (color == 1) {
        tank->m_numArrays++;
        tank->m_dataFlags |= 0x2;
        bytes += s_strides[4] * tank->m_maxParticles;
    }
    if (vtxColor == 1) {
        tank->m_numArrays++;
        tank->m_dataFlags |= 0x40;
        bytes += s_strides[5] * tank->m_maxParticles;
    }
    if (rotate == 1) {
        tank->m_numArrays++;
        tank->m_dataFlags |= 0x20;
        bytes += s_strides[6] * tank->m_maxParticles;
    }
    if (vtx2TexCoords == 1) {
        tank->m_numArrays++;
        tank->m_dataFlags |= 0x80;
        bytes += s_strides[7] * tank->m_maxParticles;
    }
    if (vtx4TexCoords == 1) {
        tank->m_numArrays++;
        tank->m_dataFlags |= 0x100;
        bytes += s_strides[8] * tank->m_maxParticles;
    }
    data = (u8 *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes + 0x10, 0x3012F);
    if (data != NULL) {
        u32 offset = 0;
        u8 *aligned = (u8 *)(((u32)data + 0xF) & ~0xF);
        if (position == 1) {
            tank->m_arrays[0].m_data = aligned + offset;
            tank->m_arrays[0].m_stride = 0xC;
            offset += s_strides[0] * tank->m_maxParticles;
        }
        if (matrix == 1) {
            tank->m_arrays[1].m_data = aligned + offset;
            tank->m_arrays[1].m_stride = 0x40;
            offset += s_strides[1] * tank->m_maxParticles;
        }
        if (normal == 1) {
            tank->m_arrays[2].m_data = aligned + offset;
            tank->m_arrays[2].m_stride = 0xC;
            offset += s_strides[2] * tank->m_maxParticles;
        }
        if (size == 1) {
            tank->m_arrays[3].m_data = aligned + offset;
            tank->m_arrays[3].m_stride = 8;
            offset += s_strides[3] * tank->m_maxParticles;
        }
        if (color == 1) {
            tank->m_arrays[4].m_data = aligned + offset;
            tank->m_arrays[4].m_stride = 4;
            offset += s_strides[4] * tank->m_maxParticles;
        }
        if (vtxColor == 1) {
            tank->m_arrays[5].m_data = aligned + offset;
            tank->m_arrays[5].m_stride = 0x10;
            offset += s_strides[5] * tank->m_maxParticles;
        }
        if (rotate == 1) {
            tank->m_arrays[6].m_data = aligned + offset;
            tank->m_arrays[6].m_stride = 4;
            offset += s_strides[6] * tank->m_maxParticles;
        }
        if (vtx2TexCoords == 1) {
            tank->m_arrays[7].m_data = aligned + offset;
            tank->m_arrays[7].m_stride = 0x10;
            offset += s_strides[7] * tank->m_maxParticles;
        }
        if (vtx4TexCoords == 1) {
            tank->m_arrays[8].m_data = aligned + offset;
            tank->m_arrays[8].m_stride = 0x20;
        }
        tank->m_stride = 0;
        result = 1;
        tank->m_rawData = data;
    }
    return result;
}

/* Lays the particle arrays out interleaved: one record per particle, the arrays' strides summed
 * (to a multiple of 4 when there is a matrix). */
u32 fn_80447AF8(R1PTank *tank, u32 dataFlags, u32 platFlags) {
    int position = (dataFlags & 0x1) != 0;
    u32 result;
    int color = (dataFlags & 0x2) != 0;
    int size = (dataFlags & 0x4) != 0;
    int matrix = (dataFlags & 0x8) != 0;
    int normal = (dataFlags & 0x10) != 0;
    int rotate = (dataFlags & 0x20) != 0;
    int vtxColor = (dataFlags & 0x40) != 0;
    int vtx2TexCoords = (dataFlags & 0x80) != 0;
    int vtx4TexCoords = (dataFlags & 0x100) != 0;
    u32 stride;
    u8 *data;
    tank->m_dataFlags &= ~0x1FF;
    tank->m_numArrays = 0;
    result = 0;
    stride = 0;
    if (position == 1) {
        tank->m_numArrays++;
        stride += s_strides[0];
        tank->m_dataFlags |= 0x1;
    }
    if (matrix == 1) {
        tank->m_numArrays++;
        stride += s_strides[1];
        tank->m_dataFlags |= 0x8;
    }
    if (normal == 1) {
        tank->m_numArrays++;
        stride += s_strides[2];
        tank->m_dataFlags |= 0x10;
    }
    if (size == 1) {
        tank->m_numArrays++;
        stride += s_strides[3];
        tank->m_dataFlags |= 0x4;
    }
    if (color == 1) {
        tank->m_numArrays++;
        stride += s_strides[4];
        tank->m_dataFlags |= 0x2;
    }
    if (vtxColor == 1) {
        tank->m_numArrays++;
        stride += s_strides[5];
        tank->m_dataFlags |= 0x40;
    }
    if (rotate == 1) {
        tank->m_numArrays++;
        stride += s_strides[6];
        tank->m_dataFlags |= 0x20;
    }
    if (vtx2TexCoords == 1) {
        tank->m_numArrays++;
        stride += s_strides[7];
        tank->m_dataFlags |= 0x80;
    }
    if (vtx4TexCoords == 1) {
        tank->m_numArrays++;
        stride += s_strides[8];
        tank->m_dataFlags |= 0x100;
    }
    if (matrix != 0) stride = (stride + 3) & ~3;
    tank->m_stride = stride;
    data = (u8 *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(stride * tank->m_maxParticles + 0x10, 0x30000);
    if (data != NULL) {
        u32 offset = 0;
        u8 *aligned = (u8 *)(((u32)data + 0xF) & ~0xF);
        if (position == 1) {
            tank->m_arrays[0].m_data = aligned + offset;
            tank->m_arrays[0].m_stride = tank->m_stride;
            offset += s_strides[0];
        }
        if (matrix == 1) {
            tank->m_arrays[1].m_data = aligned + offset;
            tank->m_arrays[1].m_stride = tank->m_stride;
            offset += s_strides[1];
        }
        if (normal == 1) {
            tank->m_arrays[2].m_data = aligned + offset;
            tank->m_arrays[2].m_stride = tank->m_stride;
            offset += s_strides[2];
        }
        if (size == 1) {
            tank->m_arrays[3].m_data = aligned + offset;
            tank->m_arrays[3].m_stride = tank->m_stride;
            offset += s_strides[3];
        }
        if (color == 1) {
            tank->m_arrays[4].m_data = aligned + offset;
            tank->m_arrays[4].m_stride = tank->m_stride;
            offset += s_strides[4];
        }
        if (vtxColor == 1) {
            tank->m_arrays[5].m_data = aligned + offset;
            tank->m_arrays[5].m_stride = tank->m_stride;
            offset += s_strides[5];
        }
        if (rotate == 1) {
            tank->m_arrays[6].m_data = aligned + offset;
            tank->m_arrays[6].m_stride = tank->m_stride;
            offset += s_strides[6];
        }
        if (vtx2TexCoords == 1) {
            tank->m_arrays[7].m_data = aligned + offset;
            tank->m_arrays[7].m_stride = tank->m_stride;
            offset += s_strides[7];
        }
        if (vtx4TexCoords == 1) {
            tank->m_arrays[8].m_data = aligned + offset;
            tank->m_arrays[8].m_stride = tank->m_stride;
        }
        tank->m_rawData = data;
        result = 1;
    }
    return result;
}

u32 fn_80447EB4(u32 flags) {
    int bit0 = flags & 1;
    int bit2 = (flags >> 2) & 1;
    int bit3 = (flags >> 3) & 1;
    int bit5 = (flags >> 5) & 1;
    int bit6 = (flags >> 6) & 1;
    int bit7 = (flags >> 7) & 1;
    int bit8 = (flags >> 8) & 1;
    int bit15 = (flags >> 15) & 1;
    int bit17 = (flags >> 17) & 1;
    int bit18 = (flags >> 18) & 1;
    int bit19 = (flags >> 19) & 1;
    int bit20 = (flags >> 20) & 1;

    if (bit3 == 1 && bit15 == 1) {
        flags &= 0x8000;
    }
    if (bit5 == 1 && bit17 == 1) {
        flags &= 0x20000;
    }
    if (bit6 == 1 && bit18 == 1) {
        flags &= 0x40000;
    }
    if (bit7 == 1 && bit19 == 1) {
        flags &= 0x80000;
    }
    if (bit8 == 1 && bit20 == 1) {
        flags &= 0x100000;
    }
    if (bit3 == 1 && bit0 == 1) {
        flags &= ~1;
    }
    if (bit3 == 1 && bit2 == 1) {
        flags &= ~4;
    }
    if (bit3 == 1 && bit5 == 1) {
        flags &= ~0x20;
    }
    if (bit3 == 0 && bit0 == 0) {
        flags |= 1;
    }
    if ((flags & 0x30000000) == 0) {
        flags |= 0x20000000;
    }
    return flags;
}

/* Runs plugin 0x12F's callbacks for the object: the first (then clears its argument), the
 * second, and the third when the second returned 1 (or there is no second). */
void *fn_80447FC0(void *object) {
    int result = 1;
    u32 *data = *(u32 **)((u8 *)object + lbl_805F1448);
    if ((s32)data[1] > 0) {
        if (data[7] != 0) {
            ((void (*)(void *, void *, u32, u32))data[7])(object, data + 0x12, data[1], data[0x10]);
            data[0x10] = 0;
        }
        if (data[8] != 0) {
            result = ((int (*)(void *, void *, u32))data[8])(object, data + 0x12, data[1]);
        }
        if (result == 1) {
            ((void (*)(void *))data[4])(object);
        }
    }
    return object;
}

R1Atomic *fn_804480C8(u32 maxParticles, u32 dataFlags, u32 platFlags, void **callBacks);

R1Atomic *fn_80448074(u32 maxParticles, u32 dataFlags, u32 platFlags) {
    return fn_804480C8(maxParticles, fn_80447EB4(dataFlags), platFlags, (void **)s_defaultCallbacks);
}

/* Creates a tank atomic: the tank's arrays (laid out by the platform's allocate callback, else
 * interleaved or one after the other), the platform's create callback, then the constant
 * defaults (no texture, opaque black, unit size, the four corners' UVs, the identity matrix and
 * the current blend states). */
R1Atomic *fn_804480C8(u32 maxParticles, u32 dataFlags, u32 platFlags, void **callBacks) {
    s32 result = 0;
    R1Atomic *atomic;
    R1PTank *tank;
    atomic = (R1Atomic *)fn_80456DD8();
    if (atomic == NULL) goto fail;
    tank = (R1PTank *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(sizeof(R1PTank), 0x3012F);
    if (tank == NULL) goto fail;
    tank->m_renderCallBack = atomic->m_renderCallBack;
    atomic->m_renderCallBack = (R1AtomicCallBackRender)fn_80447FC0;
    if (atomic->m_renderCallBack == NULL) atomic->m_renderCallBack = (R1AtomicCallBackRender)fn_80455EB4;
    tank->m_maxParticles = maxParticles;
    tank->m_numParticles = 0;
    tank->m_dataFlags = dataFlags;
    tank->m_platFlags = platFlags;
    tank->m_instanceFlags = (u32)-1;
    tank->m_lockFlags = 0;
    tank->m_rawData = NULL;
    *(R1PTank **)((u8 *)atomic + lbl_805F1448) = tank;
    memcpy(tank->m_callBacks, callBacks, sizeof(tank->m_callBacks));
    if (tank->m_callBacks[0] != NULL) {
        tank->m_rawData = ((void *(*)(void *, u32, u32, u32))tank->m_callBacks[0])(
            &tank->field_0x48, tank->m_maxParticles, dataFlags, platFlags);
    } else if ((dataFlags & 0x20000000) == 0x20000000) {
        result = fn_80447AF8(tank, dataFlags, platFlags);
    } else {
        result = fn_804476B8(tank, dataFlags, platFlags);
    }
    if (result != 1 && tank->m_rawData == NULL) goto fail;
    if (((s32 (*)(R1Atomic *, void *, u32, u32, u32))tank->m_callBacks[1])(
            atomic, &tank->field_0x48, tank->m_maxParticles, dataFlags, platFlags) != 1) {
        goto fail;
    }
    {
        R1V2d pivot = {0.0f, 0.0f};
        R1V2d size = {1.0f, 1.0f};
        R1RGBA colour = {0, 0, 0, 255};
        R1V2d uvs[4] = {{0.0f, 0.0f}, {0.0f, 1.0f}, {1.0f, 1.0f}, {1.0f, 0.0f}};
        fn_8045B270(*atomic->m_geometry->m_materials, NULL);
        tank->m_constSize = size;
        tank->m_constRotate = 0.0f;
        tank->m_constPivot = pivot;
        tank->m_constMatrix.right.x = tank->m_constMatrix.up.y = tank->m_constMatrix.at.z = 1.0f;
        tank->m_constMatrix.pos.x = tank->m_constMatrix.pos.y = tank->m_constMatrix.pos.z =
            tank->m_constMatrix.up.z = tank->m_constMatrix.at.x = tank->m_constMatrix.at.y =
                tank->m_constMatrix.right.y = tank->m_constMatrix.right.z = tank->m_constMatrix.up.x = 0.0f;
        tank->m_constMatrix.flags |= 0x20003;
        tank->m_constColor = colour;
        tank->m_constVtxColor[0] = colour;
        tank->m_constVtxColor[1] = colour;
        tank->m_constVtxColor[2] = colour;
        tank->m_constVtxColor[3] = colour;
        tank->m_constUV[0] = uvs[0];
        tank->m_constUV[1] = uvs[1];
        tank->m_constUV[2] = uvs[2];
        tank->m_constUV[3] = uvs[3];
        ((void (*)(u32, void *))*(u32 *)(lbl_805F15B4 + 0x24))(0xA, &tank->m_srcBlend);
        ((void (*)(u32, void *))*(u32 *)(lbl_805F15B4 + 0x24))(0xB, &tank->m_dstBlend);
        ((void (*)(u32, void *))*(u32 *)(lbl_805F15B4 + 0x24))(0xC, &tank->m_vertexAlphaBlend);
    }
    return atomic;
fail:
    fn_80456FD8(atomic);
    return NULL;
}

/* Destroys a tank atomic. */
void fn_804483E8(R1Atomic *atomic) {
    fn_80456FD8(atomic);
}

/* A lock of one of the object's arrays: data and stride. */
typedef struct R1Pair {
    u32 m_first;
    u32 m_second;
} R1Pair;

/* Copies the object's (plugin 0x12F) pair for `type` (one bit) to `out`; with bit 30 of `flags`
 * set, a present pair also marks the type in the object's flags. 0 when the type is not set. */
int fn_80448408(void *object, R1Pair *out, u32 type, u32 flags) {
    u32 *data = *(u32 **)((u8 *)object + lbl_805F1448);
    if ((data[0x28] & type) == 0) {
        out->m_first = 0;
        out->m_second = 0;
        return 0;
    }
    switch (type) {
    case 1:
        *out = *(R1Pair *)(data + 0x13);
        break;
    case 2:
        *out = *(R1Pair *)(data + 0x1B);
        break;
    case 4:
        *out = *(R1Pair *)(data + 0x19);
        break;
    case 8:
        *out = *(R1Pair *)(data + 0x15);
        break;
    case 0x10:
        *out = *(R1Pair *)(data + 0x17);
        break;
    case 0x20:
        *out = *(R1Pair *)(data + 0x1F);
        break;
    case 0x40:
        *out = *(R1Pair *)(data + 0x1D);
        break;
    case 0x80:
        *out = *(R1Pair *)(data + 0x21);
        break;
    case 0x100:
        *out = *(R1Pair *)(data + 0x23);
        break;
    }
    if ((s32)data[0x27] != 0) {
        out->m_second = data[0x27];
    }
    if (out->m_first != 0 && (flags & 0x40000000) == 0x40000000) {
        (*(u32 **)((u8 *)object + lbl_805F1448))[0xF] |= flags | type;
    }
    return 1;
}

void *fn_80448598(void *object) {
    u32 *data = *(u32 **)((u8 *)object + lbl_805F1448);
    data[0x10] |= data[0x0F];
    data[0x0F] = 0;
    return object;
}
