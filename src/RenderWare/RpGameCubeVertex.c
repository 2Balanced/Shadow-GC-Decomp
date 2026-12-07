/* RenderWare 3.7 world plugin, GameCube: vertex helpers of the instancing code,
 * 0x80465CDC-0x80466B58 (wave 41 re-cut of the size-cut Game/RwCpp27 tail and Game/RwCpp28): index
 * renumbering after a vertex weld, the vertex stream descriptors and format helpers that the
 * geometry and world-sector instancing code calls. The file owns the jump tables of its switches
 * (.data 0x8056D978-0x8056DAF8). The vertex-array converters behind it (old Game/RwCpp29, RwCpp30,
 * built with GC/1.3.2) may continue this file; they are left as they are.
 * Most functions are still untyped drafts. Wave 42: fn_80465CDC renumbers each list through an
 * inline helper (RenumberIndices), which gives most of retail's registers; left are the prologue's
 * copy of numIndices (retail makes it after the allocation's size) and the inner loop, where retail
 * keeps the remapped index in r12 apart from the loop bound (probes/RenderWare_RpGameCubeVertex.py).
 * fn_80465ED4 allocates through RwMalloc itself (through the inline rwAlloc the header size and
 * the result trade r30/r31); wave 44: its copy loop declares the source ahead of the destination
 * (retail's r21/r20); the element size and the weld-table offset still trade r27/r26 under every
 * declaration order, record types and an inline copy helper (_W44.py, _W44b.py, _W44c.py).
 * fn_80466194 (a draft) is left too.
 * Wave 49 (r2, colsim): in fn_80465ED4 the copy loop's element size (the inline switch's result,
 * v57) must be numbered below the weld map's strength-reduced offset (v50), or that offset above
 * it; a walking map pointer (declared first or last, indexed or incremented), an explicit offset
 * and the size assigned after source/dest are worse (probes/RenderWare_RpGameCubeVertex_W49r2.py).
 * Wave 52 (R5): fn_80465CDC matches. The remapped index is a 32-bit value narrowed at every use
 * (retail keeps the clrlslwi on the loaded index and subtracts from the unnarrowed value), held in
 * the caller's `offset` (dead by then) and reached through a pointer, so it is numbered as a second
 * web of a declared local, between the row counter and the size temporaries (autowant); the
 * indices are read and written by position (dst[j], src[j]); the remap row pointer is the
 * inline's third argument; `(numIndices & 0x7FFFFFFF) * sizeof(u16)` leaves a dead clrlwi that
 * makes the entry block be scheduled again after allocation, which puts the copy of numIndices
 * behind the allocation size as retail has it (probes/RenderWare_RpGameCubeVertex_W52R5*.py).
 * fn_80466194 rewritten from the draft: the index fill through (result + streams * 2)[i] with the
 * header size spelled `streams << 3` (retail recomputes streams * 8 in the remainder loop), the
 * header pointers as result + offset from offset = headerBytes, the stream loop written in place
 * (its map offset's zero copied, `li r5,0; mr r6,r5`, as retail) and the link check as an inline
 * (rwLinksEqual): 487 of retail's 490 instructions in retail's order. Left: retail keeps a per-vertex
 * copy of the descriptor (`mr r4,r7`, the data pointer and the link walk's start), makes the link
 * walk's copy after the first link size (`mr r24,r4`), copies each link size out of the switch
 * (`mr r27,r21`) and loads 1 for size 1 with li (ours reuses `equal`'s 1); then the registers.
 * A per-vertex inline needs `#pragma inline_max_size(4096)` to be expanded and changes nothing.
 * Wave 54 (R5): fn_80466194 has retail's 490 instructions in retail's order (see its comment);
 * its registers are left, 98% (473 -> 169 differing rows). The jump tables' @N names were paired
 * to ours (pair_symbols): .data 384/384, every section retail's size. The @N numbers are a budget
 * of compiler temporaries (research-notes, wave 51): retail's run 17 behind ours at fn_80465ED4's
 * tables, which is what RenumberIndices' definition costs (an unused copy of it adds 17; written in
 * place, fn_80465CDC lands 1 off retail but loses its match), and 9 behind between the two
 * functions' tables, exactly rwLinksEqual's definition: so retail had no such helpers. Every
 * static inline definition costs at least 3. fn_80465ED4 is still the v50/v57 swap: colsim
 * wants the map offset numbered after the size's inline result, or the size between loop 3's
 * outer and inner strength-reduced values; the inner loop as an inline with an explicit
 * offset (any parameter order) numbers it the same, and the size from a statement macro (a
 * named local) is worse (16 -> 47 rows) (probes/RenderWare_RpGameCubeVertex_W54R5*.py).
 * Wave 55 (R5): fn_80465ED4 matches. memcpy had no prototype in this unit; declared as the MSL one
 * (size_t = unsigned long) with the copy loop's size a signed local, the call converts it, and the
 * inner loop hoists that conversion as a temporary of its own (the wave 44 int/long lever), which
 * is the value retail colours r27 (probes/RenderWare_RpGameCubeVertex_W55R5.py: any size/parameter
 * type pair that differs in signedness or int/long gives 0 rows). fn_80466194: see its comment.
 * Wave 56 (R5): fn_80466194 matches and the unit links (Matching). The jump tables come out two
 * @N numbers above the names symbols.txt gives fn_80466194's (one above for fn_80465ED4's); the
 * names do not reach the DOL and were left as they are. */
#include <dolphin/types.h>
#include <dolphin/gx.h>
#include <dolphin/os.h>
#include "Game/rw/r3.h"

extern s32 lbl_805F1690;            /* offset of the world plugin's globals in the engine block */

/* The world plugin keeps its default pipelines in its engine globals (an array of pointers). */
#define RPWORLDGLOBALPIPE(offset) \
    (((void **)((u8 *)lbl_805F15B4 + lbl_805F1690))[(offset) / sizeof(void *)])

s32 fn_80485D78(s32, u32, void *, void *);                 /* RwEngineRegisterPlugin */
s32 fn_8045994C(s32, u32, void *, void *, void *);         /* RpGeometryRegisterPlugin */
s32 fn_80460790(s32, u32, void *, void *, void *);         /* RpWorldSectorRegisterPlugin */
s32 fn_804647C8(void);
void fn_804626F8(void *pipeline);
void fn_80462734(void *pipeline);
void fn_8049B800(void *pipeline);                          /* RxPipelineDestroy */

void *fn_80462914(void *object, RxGCInstanceData *data);
void *fn_80463428(void *object, RxGCInstanceData *data);
void *fn_80463840(void *object, RxGCInstanceData *data);
void *fn_804639AC(void *object, RxGCInstanceData *data);
void *fn_80463DF4(void *object, RxGCInstanceData *data);
void *fn_80463F10(void *object, RxGCInstanceData *data);
RxPipeline *fn_8046335C(u32, u32, RxGCNodeCallBack, RxGCNodeCallBack, RxGCNodeCallBack,
                        RxGCNodeCallBack);
RxPipeline *fn_80463D28(u32, u32, RxGCNodeCallBack, RxGCNodeCallBack, RxGCNodeCallBack,
                        RxGCNodeCallBack);
RxPipeline *fn_8049B76C(void);                                            /* RxPipelineCreate */
RxPipeline *fn_8049CCB8(RxPipeline *pipeline);                            /* RxPipelineLock */
RxPipeline *fn_8049D0D0(RxPipeline *pipeline, u32 *firstIndex, RxNodeDefinition *nodeDef, ...);
RxPipeline *fn_8049C1E0(RxPipeline *pipeline);                            /* RxLockedPipeUnlock */
RxPipelineNode *fn_8049CFCC(RxPipeline *pipeline, const char *name, RxPipelineNode *start,
                            s32 *nodeIndex);                              /* RxPipelineFindNodeByName */
RxNodeDefinition *fn_80463D1C(void);
RxNodeDefinition *fn_804641C0(void);
void fn_80462BF0(RxPipelineNode *node, RxGCNodeCallBack callback);
void fn_80462BFC(RxPipelineNode *node, RxGCNodeCallBack callback);
void fn_80462C08(RxPipelineNode *node, RxGCNodeCallBack callback);
void fn_80462C14(RxPipelineNode *node, RxGCNodeCallBack callback);

void fn_80462FAC(RxGCVertexDesc *desc);
void fn_804630C0(RxGCVertexDesc *desc);

void fn_804641CC(u8 lightFlags, RxGCInstanceData *data);
void fn_804643E8(RpLight *light, RxGCInstanceData *data);
RwMatrix *RwFrameGetLTM(RwFrame *frame);
RwSphere *fn_804566D0(RpAtomic *atomic); /* RpAtomicGetWorldBoundingSphere */
extern s32 lbl_805F1658; /* offset of the GameCube raster extension in a raster */
void fn_80462C30(RxGCVertexDesc *desc, RxGCInstanceData *data);
void fn_804950AC(RwMatrix *matrix, s32 normals); /* load the object's matrix */
void fn_80499C38(RwTexture *texture, s32 stage); /* set a texture on GX */
void fn_80497778(s32 enable);
double fmod(double x, double y);

/* Sets a material's colour registers: the ambient colour, the material colour and the material's
 * ambient coefficient (the colour setters of RenderWare/RpMaterialGameCube.c). */
typedef void (*RpGCColourCallBack)(RwRGBAReal *ambient, RwRGBA *color, f32 scale);
RpGCColourCallBack fn_804655D4(u32 flags, u32 lightMask, s32 ambientSet, u32 alpha);
extern RwMatrix lbl_805E31CC;      /* the camera's view matrix */
s32 fn_8045AAA0(s32 size, u32 pluginID, void *constructCB, void *destructCB, void *copyCB);
RpWorld *fn_8045FEA0(const RpWorldSector *sector); /* RpWorldSectorGetWorld */
void fn_8046288C(RwResEntry *repEntry);           /* instance data destroy notify */
s32 fn_8047CF50(RwStream *stream, u32 type, u32 *lengthOut, u32 *versionOut); /* RwStreamFindChunk */
RwStream *fn_8047CEF0(RwStream *stream, u32 type, u32 size, u32 version, u32 buildNum);
RwStream *fn_8047D458(RwStream *stream, const void *ints, u32 numBytes); /* RwStreamWriteInt32 */
RwStream *fn_8047D868(RwStream *stream, void *ints, u32 numBytes);       /* RwStreamReadInt32 */
u32 fn_80480D4C(RwStream *stream, void *buffer, u32 length);             /* RwStreamRead */
RwStream *fn_80480ED0(RwStream *stream, const void *buffer, u32 length); /* RwStreamWrite */
RwV3d *fn_80482458(RwV3d *pointOut, const RwV3d *pointIn, const RwMatrix *matrix);  /* RwV3dTransformPoint */
RwV3d *fn_80482504(RwV3d *vectorOut, const RwV3d *vectorIn, const RwMatrix *matrix); /* RwV3dTransformVector */
f32 fn_8045A818(RpLight *light); /* RpLightGetConeAngle */
/* Loads a light into the next free GX light (up to eight) in view space. */

/* For each of count index lists, a copy of its indices renumbered after a vertex weld: an index
 * whose remap entry is set is redirected there, then lowered by the number of welded (remapped)
 * vertices below it. One allocation holds the row pointers and the rows. */
typedef struct RpGCIndexRemap {
    s32 *remap;
    u32 unk4;
} RpGCIndexRemap;

void *memset(void *dst, int value, u32 size);

void *memset(void *, int, u32);

/* size_t is unsigned long: the copy loop's signed element size is converted at the call, and the
 * loop hoists that conversion (fn_80465ED4's size then takes retail's register). */
void *memcpy(void *dst, const void *src, unsigned long size);

static inline u32 rwElementSize(u32 type) {
    switch (type) {
    case 1: return 1;
    case 2: return 2;
    case 3: return 3;
    case 4: return 4;
    case 6: return 4;
    case 7: return 8;
    case 8: return 12;
    case 9: return 16;
    case 10: return 4;
    default: return 0;
    }
}

/* Renumbers one index list after a weld. */
/* `index` is the caller's (dead) row offset: retail numbers the remapped index as a later web of
 * a declared local, and narrows it at every use. */
static inline void RenumberIndices(u16 *dst, const u16 *src, const s32 *remap, u32 numIndices,
                                   u32 *index) {
    u32 j;
    for (j = 0; j < numIndices; j++) {
        u32 below = 0;
        u16 k;
        *index = src[j];
        if (remap[(u16)*index] != -1) {
            *index = (u16)remap[(u16)*index];
        }
        for (k = 0; k < (u16)*index; k++) {
            if (remap[k] != -1) {
                below++;
            }
        }
        dst[j] = *index - below;
    }
}

u16 **fn_80465CDC(RpGCIndexRemap *remaps, u16 **indexLists, u32 count, u32 numIndices) {
    u32 rowSize;
    u16 **rows;
    u32 offset;
    u32 i;

    rowSize = (numIndices & 0x7FFFFFFF) * sizeof(u16);
    rows = (u16 **)RwMalloc(count * sizeof(u16 *) + count * rowSize, 0x3050D);
    if (rows == NULL) {
        return NULL;
    }
    memset(rows, 0, count * sizeof(u16 *));
    offset = count * sizeof(u16 *);
    for (i = 0; i < count; i++) {
        rows[i] = (u16 *)((u8 *)rows + offset);
        offset += rowSize;
    }
    for (i = 0; i < count; i++) {
        RenumberIndices(rows[i], indexLists[i], remaps[i].remap, numIndices, &offset);
    }
    return rows;
}

u32 *fn_80465ED4(u32 *descriptors, u8 *inputs, u32 streams, u32 vertices) {
    u32 headerBytes = (streams & 0x1FFFFFFF) * 8;
    u32 *result;
    u32 bytes = headerBytes;
    { u32 i; for (i = 0; i < streams; i++) {
        bytes += descriptors[i * 2 + 1] * rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
    }}
    result = (u32 *)RwMalloc(bytes, 0x3050D);
    if (result == NULL) return NULL;
    memset(result, 0, headerBytes);
    { u32 i, offset; for (i = 0, offset = headerBytes; i < streams; i++) {
        result[i * 2] = (u32)result + offset;
        offset += descriptors[i * 2 + 1] * rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
    }}
    { u32 i; for (i = 0; i < streams; i++) {
        u32 j;
        s32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
        { for (j = 0; j < vertices; j++) {
            if (((s32 *)descriptors[i * 2])[j] == -1) {
                memcpy(dest, source, size);
                dest += size;
            }
            source += size;
        }}
        result[i * 2 + 1] = descriptors[i * 2 + 1];
    }}
    return result;
}


/* The element size and the element compare written in place, as statements that assign a named
 * local (fn_80466194; fn_80465ED4 and the link walk keep the inline rwElementSize): retail colours
 * these values after the loop's strength-reduced pointers, as named locals, where an inline's
 * result would be coloured ahead of them. The multi-word compares set 0 and then 1, as retail
 * loads them. */
#define RW_ELEMENT_SIZE(out, type)                                                              \
    switch (type) {                                                                             \
    case 1: out = 1; break;                                                                     \
    case 2: out = 2; break;                                                                     \
    case 3: out = 3; break;                                                                     \
    case 4: out = 4; break;                                                                     \
    case 6: out = 4; break;                                                                     \
    case 7: out = 8; break;                                                                     \
    case 8: out = 12; break;                                                                    \
    case 9: out = 16; break;                                                                    \
    case 10: out = 4; break;                                                                    \
    default: out = 0; break;                                                                    \
    }

#define RW_ELEMENT_EQUAL(out, type, a, b)                                                       \
    switch (type) {                                                                             \
    case 1: out = *(a) == *(b); break;                                                          \
    case 2: out = *(const u16 *)(a) == *(const u16 *)(b); break;                                \
    case 3:                                                                                     \
        out = 0;                                                                                \
        if ((a)[0] == (b)[0] && (a)[1] == (b)[1] && (a)[2] == (b)[2]) out = 1;                  \
        break;                                                                                  \
    case 4: out = *(const u32 *)(a) == *(const u32 *)(b); break;                                \
    case 6: out = *(const u32 *)(a) == *(const u32 *)(b); break;                                \
    case 7:                                                                                     \
        out = 0;                                                                                \
        if (*(const u32 *)(a) == *(const u32 *)(b) &&                                           \
            *(const u32 *)((a) + 4) == *(const u32 *)((b) + 4)) out = 1;                        \
        break;                                                                                  \
    case 8:                                                                                     \
        out = 0;                                                                                \
        if (*(const u32 *)(a) == *(const u32 *)(b) &&                                           \
            *(const u32 *)((a) + 4) == *(const u32 *)((b) + 4) &&                               \
            *(const u32 *)((a) + 8) == *(const u32 *)((b) + 8)) out = 1;                        \
        break;                                                                                  \
    case 9:                                                                                     \
        out = 0;                                                                                \
        if (*(const u32 *)(a) == *(const u32 *)(b) &&                                           \
            *(const u32 *)((a) + 4) == *(const u32 *)((b) + 4) &&                               \
            *(const u32 *)((a) + 8) == *(const u32 *)((b) + 8) &&                               \
            *(const u32 *)((a) + 12) == *(const u32 *)((b) + 12)) out = 1;                      \
        break;                                                                                  \
    case 10: out = *(const u32 *)(a) == *(const u32 *)(b); break;                               \
    default: out = 0; break;                                                                    \
    }

/* descriptors is an array of 0x18-byte stream descriptors: +0x0 element data
 * pointer, +0x4 element type, +0x8 onward signed stream indices whose elements
 * must match as well, terminated by the first negative index.  The returned
 * block is streams {pointer, count} pairs followed by streams * vertices
 * index words; every vertex starts unassigned (0xFFFFFFFF) and a vertex that
 * duplicates an earlier one stores that earlier vertex index and drops the
 * stream count.
 * Wave 54 (R5): retail's instructions in retail's order (registers left). The stream is reached
 * by index (descriptors + i * 0x18: strength reduction makes it one pointer, r7) and `d` is a
 * named copy of it per vertex (retail's `mr r4,r7`, kept because strength reduction runs after
 * copy propagation): the data pointer and the link walk go through `d`, the type and the first
 * link through the indexed form. The link walk is written in place (no helper: ours spent nine
 * more @N temporaries than retail between the two functions' jump tables, exactly the helper's
 * definition), with `walk` assigned after the first link size and the compared addresses named
 * ahead of the compare; `#pragma opt_dead_assignments off` keeps the copies of each link size
 * (retail's `mr r27,r21`). The allocation is RwMalloc itself (the result is then coloured r31).
 * The candidate vertex is a later web of the dead `offset` (colsim: numbered after the
 * strength-reduced values). Left (colsim greedy, 16 nodes after five steps): the result and
 * the total want numbers below every block local, the link walk's addresses and its compare's
 * temporaries other colours (probes/RenderWare_RpGameCubeVertex_W54R5L..U.py).
 * Wave 55 (R5): every local declared at the top (RenderWare's own style), the declaration order
 * chosen by colsim: the result below the loop values (retail's r31, the parameters r28-r30), the
 * total among the link walk's locals (r24), the candidate vertex its own local `j` declared after
 * `v` (not a later web of offset), and no named per-vertex copy of the stream: retail's `mr r4,r7`
 * is the back end's own copy (colsim: numbered above every strength-reduced value). The link byte
 * is read through an s8 pointer, so the kept register takes the lbz and each use sign-extends
 * (retail's lbz r25 / extsb); the link walk forms b2 first, as linkSize * j (retail's mullw order).
 * 169 -> 76 differing rows, all registers: the first compare's result
 * and the link walk's `equal`, its data/a2 pair and its stream address (a CSE temporary in ours,
 * coloured as a back-end one in retail) are left (probes/RenderWare_RpGameCubeVertex_W55R5*.py).
 * Wave 56 (R5): matches. A random search over the whole flat declaration order in colsim's model
 * (every declared local renumbered at once, not one or two at a time) found orders that give
 * every named local retail's register; the compiler agreed (76 -> 9 rows). The last rows were the
 * link walk's stream address, type load and two products: colsim wanted the type load numbered
 * below the j product (or the address above the type load), which a named `type` local gives
 * wherever it is declared (probes/RenderWare_RpGameCubeVertex_W56R5*.py). The order is colsim's,
 * not a readable one: the obvious orders give 167-321 rows. */
#pragma opt_dead_assignments off
u32 *fn_80466194(u32 *descriptors, u32 streams, u32 vertices) {
    u32 v;
    u32 j;
    u32 size;
    u32 i;
    u8 *b2;
    s32 same;
    u8 *a2;
    u32 headerBytes;
    u32 linkSize;
    s32 same2;
    s8 link;
    u32 type;
    u8 *b;
    u8 *a;
    u8 *data;
    u8 *walk;
    u32 total;
    u32 offset;
    u32 *result;
    s32 equal;
    total = streams * vertices;
    headerBytes = streams << 3;
    result = (u32 *)RwMalloc(headerBytes + total * 4, 0x3050D);
    if (result == NULL) return NULL;
    memset(result, 0, headerBytes);
    offset = headerBytes;
    for (i = 0; i < total; i++) {
        (result + streams * 2)[i] = 0xFFFFFFFF;
    }
    for (i = 0; i < streams; i++) {
        result[i * 2] = (u32)result + offset;
        result[i * 2 + 1] = vertices;
        offset += vertices * 4;
    }
    for (i = 0; i < streams; i++) {
        RW_ELEMENT_SIZE(size, *(u32 *)(((u8 *)descriptors + i * 0x18) + 4))
        for (v = 0; v < vertices; v++) {
            if (((s32 *)result[i * 2])[v] != -1) continue;
            for (j = v; j < vertices; j++) {
                if (v == j) continue;
                b = *(u8 **)((u8 *)descriptors + i * 0x18) + j * size;
                a = *(u8 **)((u8 *)descriptors + i * 0x18) + v * size;
                RW_ELEMENT_EQUAL(same, *(u32 *)(((u8 *)descriptors + i * 0x18) + 4), a, b)
                if (!same) continue;
                equal = 1;
                link = ((s8 *)descriptors + i * 0x18)[8];
                linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                walk = ((u8 *)descriptors + i * 0x18);
                while (link >= 0) {
                    data = *(u8 **)((u8 *)descriptors + link * 0x18);
                    type = *(u32 *)((u8 *)descriptors + link * 0x18 + 4);
                    b2 = data + linkSize * j;
                    a2 = data + linkSize * v;
                    RW_ELEMENT_EQUAL(same2, type, a2, b2)
                    if (!same2) {
                        equal = 0;
                        break;
                    }
                    link = ((s8 *)walk)[9];
                    walk++;
                    linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                }
                if (equal) {
                    ((u32 *)result[i * 2])[j] = v;
                    result[i * 2 + 1]--;
                }
            }
        }
    }
    return result;
}
#pragma opt_dead_assignments reset

u32 fn_8046693C(u32 *format) {
    u32 base = format[1] & 1;
    if (base == 1) {
        base = 3;
    } else if (base == 0) {
        base = 2;
    }
    {
    int kind = (format[1] >> 1) & 7;
    switch (kind) {
    case 0:
    case 1: return base;
    case 2:
    case 3: return base << 1;
    case 4: return base << 2;
    default: return 0;
    }
}}

u32 fn_804669A0(u32 *format) {
    int kind = (format[1] >> 10) & 7;
    switch (kind) {
    case 1: return 3;
    case 3: return 6;
    case 4: return 12;
    default: return 0;
    }
}

u32 fn_804669EC(u32 *format, u8 channel) {
    int kind = (format[1] >> (channel * 4 + 0xE)) & 7;
    switch (kind) {
    case 0:
    case 3: return 2;
    case 1:
    case 4: return 3;
    case 2:
    case 5: return 4;
    default: return 0;
    }
}

u32 fn_80466A54(u32 *format, u8 channel) {
    u32 present;
    u32 kind;
    switch (channel) {
    case 0:
        present = (format[1] >> 0x15) & 1;
        kind = (format[1] >> 0x16) & 7;
        break;
    case 1:
        present = format[2] & 1;
        kind = (format[2] >> 1) & 7;
        break;
    case 2:
        present = (format[2] >> 9) & 1;
        kind = (format[2] >> 10) & 7;
        break;
    case 3:
        present = (format[2] >> 0x12) & 1;
        kind = (format[2] >> 0x13) & 7;
        break;
    case 4:
        present = (format[2] >> 0x1B) & 1;
        kind = (format[2] >> 0x1C) & 7;
        break;
    case 5:
        present = (format[3] >> 5) & 1;
        kind = (format[3] >> 6) & 7;
        break;
    case 6:
        present = (format[3] >> 0xE) & 1;
        kind = (format[3] >> 0xF) & 7;
        break;
    case 7:
        present = (format[3] >> 0x17) & 1;
        kind = (format[3] >> 0x18) & 7;
        break;
    default:
        return 0;
    }
    {
    u32 base = present;
    if (base == 1) {
        base = 2;
    } else if (base == 0) {
        base = 1;
    }
    {
    int signedKind = kind;
    switch (signedKind) {
    case 0:
    case 1: return base;
    case 2:
    case 3: return base << 1;
    case 4: return base << 2;
    default: return 0;
    }
}}}
