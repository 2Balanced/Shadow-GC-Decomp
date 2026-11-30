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
 * and .rodata objects), declared pivot first and stored size first. Wave 43: the tank is
 * Game/rw/ptank.h's PTank, the one description the GameCube files use too. */
#include <dolphin/types.h>
#include "Game/rw/r1.h"
#include "Game/rw/ptank.h"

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
u32 fn_804476B8(PTank *tank, u32 dataFlags, u32 platFlags) {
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
    tank->dataFlags &= ~0x1FF;
    tank->numArrays = 0;
    tank->lockFlags = 0;
    result = 0;
    bytes = 0;
    if (position == 1) {
        tank->numArrays++;
        tank->dataFlags |= 0x1;
        bytes += s_strides[0] * tank->maxParticles;
    }
    if (matrix == 1) {
        tank->numArrays++;
        tank->dataFlags |= 0x8;
        bytes += s_strides[1] * tank->maxParticles;
    }
    if (normal == 1) {
        tank->numArrays++;
        tank->dataFlags |= 0x10;
        bytes += s_strides[2] * tank->maxParticles;
    }
    if (size == 1) {
        tank->numArrays++;
        tank->dataFlags |= 0x4;
        bytes += s_strides[3] * tank->maxParticles;
    }
    if (color == 1) {
        tank->numArrays++;
        tank->dataFlags |= 0x2;
        bytes += s_strides[4] * tank->maxParticles;
    }
    if (vtxColor == 1) {
        tank->numArrays++;
        tank->dataFlags |= 0x40;
        bytes += s_strides[5] * tank->maxParticles;
    }
    if (rotate == 1) {
        tank->numArrays++;
        tank->dataFlags |= 0x20;
        bytes += s_strides[6] * tank->maxParticles;
    }
    if (vtx2TexCoords == 1) {
        tank->numArrays++;
        tank->dataFlags |= 0x80;
        bytes += s_strides[7] * tank->maxParticles;
    }
    if (vtx4TexCoords == 1) {
        tank->numArrays++;
        tank->dataFlags |= 0x100;
        bytes += s_strides[8] * tank->maxParticles;
    }
    data = (u8 *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes + 0x10, 0x3012F);
    if (data != NULL) {
        u32 offset = 0;
        u8 *aligned = (u8 *)(((u32)data + 0xF) & ~0xF);
        if (position == 1) {
            tank->data.arrays[0].data = aligned + offset;
            tank->data.arrays[0].stride = 0xC;
            offset += s_strides[0] * tank->maxParticles;
        }
        if (matrix == 1) {
            tank->data.arrays[1].data = aligned + offset;
            tank->data.arrays[1].stride = 0x40;
            offset += s_strides[1] * tank->maxParticles;
        }
        if (normal == 1) {
            tank->data.arrays[2].data = aligned + offset;
            tank->data.arrays[2].stride = 0xC;
            offset += s_strides[2] * tank->maxParticles;
        }
        if (size == 1) {
            tank->data.arrays[3].data = aligned + offset;
            tank->data.arrays[3].stride = 8;
            offset += s_strides[3] * tank->maxParticles;
        }
        if (color == 1) {
            tank->data.arrays[4].data = aligned + offset;
            tank->data.arrays[4].stride = 4;
            offset += s_strides[4] * tank->maxParticles;
        }
        if (vtxColor == 1) {
            tank->data.arrays[5].data = aligned + offset;
            tank->data.arrays[5].stride = 0x10;
            offset += s_strides[5] * tank->maxParticles;
        }
        if (rotate == 1) {
            tank->data.arrays[6].data = aligned + offset;
            tank->data.arrays[6].stride = 4;
            offset += s_strides[6] * tank->maxParticles;
        }
        if (vtx2TexCoords == 1) {
            tank->data.arrays[7].data = aligned + offset;
            tank->data.arrays[7].stride = 0x10;
            offset += s_strides[7] * tank->maxParticles;
        }
        if (vtx4TexCoords == 1) {
            tank->data.arrays[8].data = aligned + offset;
            tank->data.arrays[8].stride = 0x20;
        }
        tank->stride = 0;
        result = 1;
        tank->rawData = data;
    }
    return result;
}

/* Lays the particle arrays out interleaved: one record per particle, the arrays' strides summed
 * (to a multiple of 4 when there is a matrix). */
u32 fn_80447AF8(PTank *tank, u32 dataFlags, u32 platFlags) {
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
    tank->dataFlags &= ~0x1FF;
    tank->numArrays = 0;
    result = 0;
    stride = 0;
    if (position == 1) {
        tank->numArrays++;
        stride += s_strides[0];
        tank->dataFlags |= 0x1;
    }
    if (matrix == 1) {
        tank->numArrays++;
        stride += s_strides[1];
        tank->dataFlags |= 0x8;
    }
    if (normal == 1) {
        tank->numArrays++;
        stride += s_strides[2];
        tank->dataFlags |= 0x10;
    }
    if (size == 1) {
        tank->numArrays++;
        stride += s_strides[3];
        tank->dataFlags |= 0x4;
    }
    if (color == 1) {
        tank->numArrays++;
        stride += s_strides[4];
        tank->dataFlags |= 0x2;
    }
    if (vtxColor == 1) {
        tank->numArrays++;
        stride += s_strides[5];
        tank->dataFlags |= 0x40;
    }
    if (rotate == 1) {
        tank->numArrays++;
        stride += s_strides[6];
        tank->dataFlags |= 0x20;
    }
    if (vtx2TexCoords == 1) {
        tank->numArrays++;
        stride += s_strides[7];
        tank->dataFlags |= 0x80;
    }
    if (vtx4TexCoords == 1) {
        tank->numArrays++;
        stride += s_strides[8];
        tank->dataFlags |= 0x100;
    }
    if (matrix != 0) stride = (stride + 3) & ~3;
    tank->stride = stride;
    data = (u8 *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(stride * tank->maxParticles + 0x10, 0x30000);
    if (data != NULL) {
        u32 offset = 0;
        u8 *aligned = (u8 *)(((u32)data + 0xF) & ~0xF);
        if (position == 1) {
            tank->data.arrays[0].data = aligned + offset;
            tank->data.arrays[0].stride = tank->stride;
            offset += s_strides[0];
        }
        if (matrix == 1) {
            tank->data.arrays[1].data = aligned + offset;
            tank->data.arrays[1].stride = tank->stride;
            offset += s_strides[1];
        }
        if (normal == 1) {
            tank->data.arrays[2].data = aligned + offset;
            tank->data.arrays[2].stride = tank->stride;
            offset += s_strides[2];
        }
        if (size == 1) {
            tank->data.arrays[3].data = aligned + offset;
            tank->data.arrays[3].stride = tank->stride;
            offset += s_strides[3];
        }
        if (color == 1) {
            tank->data.arrays[4].data = aligned + offset;
            tank->data.arrays[4].stride = tank->stride;
            offset += s_strides[4];
        }
        if (vtxColor == 1) {
            tank->data.arrays[5].data = aligned + offset;
            tank->data.arrays[5].stride = tank->stride;
            offset += s_strides[5];
        }
        if (rotate == 1) {
            tank->data.arrays[6].data = aligned + offset;
            tank->data.arrays[6].stride = tank->stride;
            offset += s_strides[6];
        }
        if (vtx2TexCoords == 1) {
            tank->data.arrays[7].data = aligned + offset;
            tank->data.arrays[7].stride = tank->stride;
            offset += s_strides[7];
        }
        if (vtx4TexCoords == 1) {
            tank->data.arrays[8].data = aligned + offset;
            tank->data.arrays[8].stride = tank->stride;
        }
        tank->rawData = data;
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
    PTank *tank;
    atomic = (R1Atomic *)fn_80456DD8();
    if (atomic == NULL) goto fail;
    tank = (PTank *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(sizeof(PTank), 0x3012F);
    if (tank == NULL) goto fail;
    tank->renderCallBack = (void *(*)(void *))atomic->m_renderCallBack;
    atomic->m_renderCallBack = (R1AtomicCallBackRender)fn_80447FC0;
    if (atomic->m_renderCallBack == NULL) atomic->m_renderCallBack = (R1AtomicCallBackRender)fn_80455EB4;
    tank->maxParticles = maxParticles;
    tank->numParticles = 0;
    tank->dataFlags = dataFlags;
    tank->platFlags = platFlags;
    tank->instanceFlags = (u32)-1;
    tank->lockFlags = 0;
    tank->rawData = NULL;
    *(PTank **)((u8 *)atomic + lbl_805F1448) = tank;
    memcpy(tank->callBacks, callBacks, sizeof(tank->callBacks));
    if (tank->callBacks[0] != NULL) {
        tank->rawData = ((void *(*)(void *, u32, u32, u32))tank->callBacks[0])(
            &tank->data, tank->maxParticles, dataFlags, platFlags);
    } else if ((dataFlags & 0x20000000) == 0x20000000) {
        result = fn_80447AF8(tank, dataFlags, platFlags);
    } else {
        result = fn_804476B8(tank, dataFlags, platFlags);
    }
    if (result != 1 && tank->rawData == NULL) goto fail;
    if (((s32 (*)(R1Atomic *, void *, u32, u32, u32))tank->callBacks[1])(
            atomic, &tank->data, tank->maxParticles, dataFlags, platFlags) != 1) {
        goto fail;
    }
    {
        PTankV2d pivot = {0.0f, 0.0f};
        PTankV2d size = {1.0f, 1.0f};
        PTankRGBA colour = {0, 0, 0, 255};
        PTankV2d uvs[4] = {{0.0f, 0.0f}, {0.0f, 1.0f}, {1.0f, 1.0f}, {1.0f, 0.0f}};
        fn_8045B270(*atomic->m_geometry->m_materials, NULL);
        tank->constSize = size;
        tank->constRotate = 0.0f;
        tank->constPivot = pivot;
        tank->constMatrix.right.x = tank->constMatrix.up.y = tank->constMatrix.at.z = 1.0f;
        tank->constMatrix.pos.x = tank->constMatrix.pos.y = tank->constMatrix.pos.z =
            tank->constMatrix.up.z = tank->constMatrix.at.x = tank->constMatrix.at.y =
                tank->constMatrix.right.y = tank->constMatrix.right.z = tank->constMatrix.up.x = 0.0f;
        tank->constMatrix.flags |= 0x20003;
        tank->constColor = colour;
        tank->constVtxColor[0] = colour;
        tank->constVtxColor[1] = colour;
        tank->constVtxColor[2] = colour;
        tank->constVtxColor[3] = colour;
        tank->constUV[0] = uvs[0];
        tank->constUV[1] = uvs[1];
        tank->constUV[2] = uvs[2];
        tank->constUV[3] = uvs[3];
        ((void (*)(u32, void *))*(u32 *)(lbl_805F15B4 + 0x24))(0xA, &tank->srcBlend);
        ((void (*)(u32, void *))*(u32 *)(lbl_805F15B4 + 0x24))(0xB, &tank->dstBlend);
        ((void (*)(u32, void *))*(u32 *)(lbl_805F15B4 + 0x24))(0xC, &tank->vertexAlphaBlend);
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
