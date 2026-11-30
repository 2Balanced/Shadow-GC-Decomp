#ifndef GAME_RW_PTANK_H
#define GAME_RW_PTANK_H

/* RpPTank (particle tank, plugin 0x12F): the tank an atomic's plugin extension points at
 * (lbl_805F1448 in RpAtomic), shared by the platform-neutral part (RenderWare/RpPTank.c) and the
 * GameCube back end (RenderWare/RpPTankGameCube.c and RpPTankGameCubeRender.c). It replaces the
 * two descriptions of the same object those files had (R1PTank and R2PTank). Written in C and
 * self-contained: the files that use it take their other types from different private headers
 * (Game/rw/r1.h, Game/rw/r2.h), so the tank brings the few basic types it needs. Names are
 * inferred from behavior; offsets are from the retail code. */

#include <dolphin/types.h>
#include "size_assert.h"

typedef struct PTankV2d {
    f32 x;
    f32 y;
} PTankV2d;

typedef struct PTankV3d {
    f32 x;
    f32 y;
    f32 z;
} PTankV3d;

typedef struct PTankRGBA {
    u8 red;
    u8 green;
    u8 blue;
    u8 alpha;
} PTankRGBA;

/* An RwMatrix: four rows of three floats, each followed by a word (flags after the first). */
typedef struct PTankMatrix {
    PTankV3d right;
    u32 flags;
    PTankV3d up;
    u32 pad1;
    PTankV3d at;
    u32 pad2;
    PTankV3d pos;
    u32 pad3;
} PTankMatrix;

/* A particle array: the first particle's data and the step to the next. */
typedef struct PTankArray {
    u8 *data;
    u32 stride;
} PTankArray;

/* The part of the tank the platform's allocate and create callbacks and the GameCube vertex
 * writers are handed: the nine particle arrays (positions, matrices, normals, sizes, colours,
 * vertex colours, rotations, two and four texture coordinate sets). */
typedef struct PTankArrays {
    /* 0x00 */ u32 field_0x0;
    /* 0x04 */ PTankArray arrays[9];
} PTankArrays;

/* The tank (0x138 bytes). */
typedef struct PTank {
    /* 0x000 */ u32 maxParticles;
    /* 0x004 */ s32 numParticles;
    /* 0x008 */ u32 field_0x8;
    /* 0x00C */ void *rawData; /* the arrays' block */
    /* 0x010 */ void *(*renderCallBack)(void *atomic); /* the atomic's own render callback */
    /* 0x014 */ void *callBacks[4]; /* allocate, create, instance, lock (the platform's) */
    /* 0x024 */ void *field_0x24; /* 0x24..0x3C: GameCube, cleared when the writer is picked */
    /* 0x028 */ void *writer; /* GameCube: the vertex writer for the data flags */
    /* 0x02C */ void *field_0x2C;
    /* 0x030 */ void *field_0x30;
    /* 0x034 */ void *field_0x34;
    /* 0x038 */ void *field_0x38;
    /* 0x03C */ u32 lockFlags;
    /* 0x040 */ u32 instanceFlags;
    /* 0x044 */ u32 platFlags; /* GameCube: the flags the vertex writer tests */
    /* 0x048 */ PTankArrays data;
    /* 0x094 */ PTankV3d *axes; /* GameCube: the camera's right and up axes the quads are built on */
    /* 0x098 */ u32 numArrays;
    /* 0x09C */ u32 stride; /* of the interleaved layout, 0 otherwise */
    /* 0x0A0 */ u32 dataFlags;
    /* 0x0A4 */ u32 srcBlend;
    /* 0x0A8 */ u32 dstBlend;
    /* 0x0AC */ s32 vertexAlphaBlend;
    /* 0x0B0 */ PTankV2d constPivot;
    /* 0x0B8 */ PTankV2d constSize;
    /* 0x0C0 */ f32 constRotate;
    /* 0x0C4 */ PTankRGBA constColor;
    /* 0x0C8 */ PTankRGBA constVtxColor[4];
    /* 0x0D8 */ PTankV2d constUV[4];
    /* 0x0F8 */ PTankMatrix constMatrix;
} PTank;

SIZE_ASSERT(PTankArrays, 0x4C);
SIZE_ASSERT(PTank, 0x138);

#endif
