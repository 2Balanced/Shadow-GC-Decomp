/* RenderWare: RpDMorph (plugin 0x122) on the GameCube, 0x804448B8..0x80445CF4: the delta morph
 * atomic pipeline: freeing and reserving an instance's resource block (waiting on its GX draw
 * token), the instance callback that blends the delta targets into the instanced vertex streams,
 * the render callback, the stream blend helpers, and creating, destroying and selecting the
 * pipeline. Its .sbss is the two pipelines (0x805F1438, 8 bytes) and its .sdata2 pool
 * 0x805FAFB0..0x805FAFE8 (the instance callback's format tables and constants).
 * The stream helpers fn_804459C0, fn_80445AE8 and fn_80445C00 were hand-written paired-single
 * assembly (no compiler prologue, psq_lux/psq_stux loops through GQR6) and are kept as asm
 * functions (wave 46), with the evidence; fn_80444E7C, the last, matches since wave 58 (see below).
 * Built as C without lmw/stmw at -O4,p, inlining only what is declared inline, in definition order
 * (cflags_rw_c; cflags_rw_r3, _r5 and _r6 give the same code; the render callback
 * fn_80445934 matches as C, where the old C++ unit under the game's flags did not). Names are
 * inferred from behavior.
 * Wave 43: fn_80444A2C matches, written the way RpSkinGameCube.c's fn_8044CF68 is (the same
 * resource entry use and reservation); each of its three passes over the streams starts the index
 * at 0 for the positions and counts it up (`index = 0; ... index++`): GC/2.7 does not substitute a
 * value made by an increment into the uses that follow, so the normals' index stays in a register
 * as in retail, where `index = 1` is folded into the addresses. fn_80444E7C, the instance
 * callback, is written (stream by stream as retail has it; the format tables in inline helpers,
 * which is what gives them retail's ascending stack order) and NonMatching: about 170 of 686 rows,
 * all register choices (retail keeps the atomic data's offset in r31 and the atomic in r30 ahead of
 * the geometry data, and numbers the loops' scratch registers differently; the code, stack frame
 * and constants are retail's). Writing the streams as inline functions of their own (GC/2.7 needs
 * #pragma inline_max_size to expand the colour one) is worse (773 rows).
 * Wave 47 (r2, alloctrace): one GQR variable at function scope for both quantised streams gives
 * retail's 686 instructions (as a second live range the normals' GQR value takes its lookup by
 * coalescing, `rlwimi r4,r4,16,0,15` in place); with the declarations shapesearch's climb put at the
 * top (scale and the lists' j included) 139 of 686 instructions differ. Left, read from the trace:
 * retail colours the atomic data offset (r31) before the atomic (r30), then the geometry data,
 * instance and vertex count (r29-r27) before the normals loop's strength-reduced pointers, and
 * starts each stream loop's two induction pointers as copies of the counter's zero
 * (li r20,0; mr r18,r20; mr r19,r20); 600 sampled orders of the top declarations do not move it
 * (probes/RenderWare_RpDMorphGameCube_W47r2*.py).
 * Wave 51 (R5): the quantised streams' target loops are inline functions (DMorphBlendPositions,
 * DMorphBlendNormals): GC/2.7 starts a loop's strength-reduced offsets as copies of the counter's
 * zero (li i,0; mr off,i; mr val,i, retail's shape) only for a loop expanded from an inline
 * function. That removes autowant's conflicts (one node holding two retail registers) and takes
 * the function from 97.8% to 98.7%; colsim then finds no single change (36 of 245 nodes), and the
 * inlines' parameter and local orders change nothing (probes/RenderWare_RpDMorphGameCube_W51r5.py).
 * Wave 53 (R1, probes/RenderWare_RpDMorphGameCube_W53R1*.py): 138 -> 123 rows (36 -> 27 wrong
 * nodes in colsim): the colour and texture-coordinate blocks' run counters are one function-scope
 * `run` (colsim wanted the texture block's counter numbered above the declared locals; as a later
 * web of a shared variable it is). Next colsim asks the same for v47 (a zero flag tested in the
 * colour/normal loops, 71.5+); a shared function-scope `first` and the blend inlines' local
 * orders do not move it.
 * Wave 56 (R1, colsim against autowant's whole want map, no source change): the 14 saved values
 * need retail's push order v48, v106, v107, v94-v96, v64, v49, v61, v62, v58, v59, v32, v119 at the
 * very end (the offset v119 r31, the parameter v32 r30); renumbered there in that order colsim
 * gives all 14. No single renumbering, extra neighbours (on one node, a pair, every long-lived
 * value, or shared), merging the atomic copy into the parameter, or any subset of up to five of
 * them renumbered gets there (greedy stops at 18 wrong after v47 -> 71.5 and v113 -> 63.5).
 * Wave 57 (R1, probes/RenderWare_RpDMorphGameCube_W57R1.py): 123 -> 56 rows, 18 wrong nodes.
 * - The plugin offset is a declared local read first (`s32 offset = lbl_805F1430`) and the atomic
 *   data is `atomic + offset` at each use: all 14 saved values then take retail's registers (the
 *   offset r31, the atomic r30, data r29, instance r28, vertex count r27, target flags r26).
 * - The two quantised streams' loops are back in the function (the function's `i` keeps the
 *   li i,0; mr; mr start as a later web) and their component size and scale come from inline
 *   format helpers that also handle the missing descriptor, so the size is an inline local,
 *   numbered above the loop values (colsim asked for exactly that); the GQR value is written
 *   through a pointer as in RpInterpolatorGameCube.c (value | value << 16 in the helper keeps
 *   rlwimi in place; `*gqr |= *gqr << 16` costs an instruction). Looking up the fraction bits
 *   before the type gives the normals' table addresses retail's volatile registers.
 * - One function-scope `first` for the positions, normals and colours (the colours' flag, v47 in
 *   wave 56, wanted a later-web number) and one `source` for the positions and normals.
 * Wave 58 (R1, probes/RenderWare_RpDMorphGameCube_W58R1.py): fn_80444E7C matches, and the unit's
 * .sdata2 numbers are retail's (@154 @155 @159 @160 @161 @394 @396; were @159 @160 @167 @168
 * @169 @413 @415), so the count of GC/2.7's numbered front-end labels up to them is retail's too.
 * What closed it (56 -> 0 rows; alloctrace and colsim for the registers, the @N count for the form):
 * - Every loop is `i = 0; while (i < n) { ...; i++; }`: a `for` costs one more front-end number.
 * - The format helpers take a descriptor that is not NULL and declare their tables first (an
 *   initialised array in an inline function is numbered when the definition is read); the caller
 *   handles the missing descriptor: the positions' size as a conditional expression around the
 *   helper call, which numbers the size above the loop's temporaries so it is pushed last (r17,
 *   what colsim asked for in wave 57; an if/else there is 21 rows), and the normals' size and
 *   scale in an if/else, the helper returning the scale and writing the size through a pointer
 *   (the other way round costs an mr).
 * - SetGQR6 is a macro (as an inline function it costs 3 numbers for its definition and 2 for each
 *   expansion).
 * - The function returns its object parameter: the parameter then lives through the target-flags
 *   loop and is the one more neighbour its counter needed (wave 57: the counter and its loop
 *   temporaries one register off; `return atomic;` at the end is 28 rows). The early exit returns
 *   it too (either is 0 rows there).
 * - `scale` is local to the normals' block (26 rows at function scope), `first` is declared before
 *   `source`, and the positions' block sets `first` before `source` (7 rows each the other way:
 *   the normals' source, counter and stream offset).
 * Measured on the way: a `desc` local for VERTEX_DESC(geometry) also matches the code but is 3
 * numbers short of retail's count (retail read the descriptor twice); a variable that the inline
 * asm reads is not split into webs (a call in place of the asm splits gqr: one more number).
 */
#include <dolphin/types.h>
#include "Game/rw/r1.h"

extern u8 *lbl_805F15B4;
extern s32 lbl_805F1428;
extern u32 lbl_805F1578;
extern volatile u16 lbl_805EDF40;

/* The plugin's pipelines; [1] is the one fn_80445C38 creates. */
u32 lbl_805F1438[2];

typedef void (*R1Callback)(void);

void fn_8048071C(void *);
void fn_8039561C(u32);
s32 fn_8049A78C(u32);
void *fn_80480878(void *, void *, u32, void *);
s32 fn_80462C28(void);
void fn_80462C20(u32);
void fn_804639AC(u32 *, u32);
/* Hand-written paired-single assembly in the original (no compiler prologue, psq_lux/psq_stux
 * loops on GQR6): asm functions after the render callback. */
void fn_804459C0(void *, void *, float *, float *, u32 *, u32, u32);
void fn_80445AE8(void *, void *, float *, float *, u32 *, u32, u32);
void fn_80445C00(void *, void *, u32, u32, u32);
void *fn_8046335C(u32, void *, R1Callback, R1Callback, R1Callback, R1Callback);
void fn_80463428(void);
void fn_80462914(void);
void fn_8049B800(void *);

void fn_804448B8(u32 *object) {
    u32 *owner;
    u32 *tree;
    if (object[9] != 0) {
        fn_8048071C(*(void **)(object[9] - 4));
    } else {
        if (*(u16 *)((u8 *)object + 0x18) == lbl_805EDF40) {
            s32 next;
            fn_8039561C(lbl_805EDF40);
            next = (s32)lbl_805EDF40 + 1;
            lbl_805EDF40 = (u16)(next % 0xE000);
        }
        while (fn_8049A78C(*(u16 *)((u8 *)object + 0x18)) == 0) {
        }
    }

    owner = (u32 *)object[3];
    if (*(u8 *)owner == 1) {
        owner = *(u32 **)((u8 *)owner + 0x18);
        tree = *(u32 **)((u8 *)owner + lbl_805F1428);
    } else {
        tree = *(u32 **)((u8 *)owner + lbl_805F1428);
    }
    object[9] = tree[3];
    if ((owner[2] & 0x10) != 0) {
        object[0xB] = tree[4];
    }
    tree[3] = 0;
}

u32 fn_804449A4(u8 *object) {
    s32 result;
    if (*(u16 *)(object + 0x18) == lbl_805EDF40) {
        s32 next;
        fn_8039561C(lbl_805EDF40);
        next = (s32)lbl_805EDF40 + 1;
        lbl_805EDF40 = (u16)(next % 0xE000);
    }
    do {
        result = fn_8049A78C(*(u16 *)(object + 0x18));
    } while (result == 0);
    return result;
}

/* A link of RenderWare's doubly linked lists. */
typedef struct R1LLLink {
    struct R1LLLink *next;
    struct R1LLLink *prev;
} R1LLLink;

/* A resource arena entry; its data follows it. */
typedef struct R1ResEntry {
    /* 0x00 */ R1LLLink link;
    /* 0x08 */ s32 size;
    /* 0x0C */ void *owner;
    /* 0x10 */ struct R1ResEntry **ownerRef;
    /* 0x14 */ void (*destroyNotify)(struct R1ResEntry *entry);
} R1ResEntry;

/* The resources module's block in the engine globals (at lbl_805F1578). */
typedef struct R1ResGlobals {
    u8 field_0x0[0x24];
    /* 0x24 */ R1LLLink *usedEntries;
} R1ResGlobals;

/* One instanced vertex stream: its data and the bytes per vertex. */
typedef struct R1GxStream {
    void *data;
    u8 field_0x4;
    u8 stride;
    u8 field_0x6[2];
} R1GxStream;

/* The GameCube instance data behind a resource entry: the draw-sync token of the last frame that
 * used it, then the streams (positions, normals if any, colours if any, texture coordinates). */
typedef struct R1GxInstance {
    /* 0x00 */ u16 token;
    /* 0x02 */ u16 field_0x2;
    /* 0x04 */ u32 flags;
    /* 0x08 */ u32 numStreams;
    /* 0x0C */ R1GxStream streams[4];
} R1GxInstance;

typedef struct R1GxResEntry {
    R1ResEntry entry;
    R1GxInstance instance;
} R1GxResEntry;

/* The GameCube vertex descriptor (lbl_805F1520 in RpGeometry): per attribute the GX component type
 * ([0] positions, [1] normals) and the fraction bits. */
typedef struct R1VertexDesc {
    u8 type[0xC];
    u8 frac[0xA];
    u16 refCount;
} R1VertexDesc;

typedef struct R1TexCoords {
    float u;
    float v;
} R1TexCoords;

typedef struct R1RGBA {
    u8 red;
    u8 green;
    u8 blue;
    u8 alpha;
} R1RGBA;

extern s32 lbl_805F1430;
extern s32 lbl_805F1520;

void DCStoreRange(void *start, u32 size);
void fn_80394F2C(void);

#define LL_REMOVE(link) \
    ((link)->prev->next = (link)->next, (link)->next->prev = (link)->prev)
#define LL_ADD_FRONT(list, link) \
    ((link)->next = (list)->next, (link)->prev = (list), (list)->next->prev = (link), \
     (list)->next = (link))
#define RES_USED (((R1ResGlobals *)(lbl_805F15B4 + lbl_805F1578))->usedEntries)
#define RES_OF(data) (((R1GxResEntry **)(data))[-1])
#define DMORPH_OF(geometry) (*(R1DMorphGeometryData **)((u8 *)(geometry) + lbl_805F1428))
#define DMORPH_ATOMIC(atomic) ((R1DMorphAtomicData *)((u8 *)(atomic) + lbl_805F1430))
#define VERTEX_DESC(geometry) (*(R1VertexDesc **)((u8 *)(geometry) + lbl_805F1520))

/* Keeps the instance's resource entry in use and makes sure the streams the targets write exist:
 * the first time, the instanced streams become the sources the deltas are added to, and the
 * positions (and each stream a target changes) get a block of their own, whose address is kept
 * in the word in front of the positions. */
s32 fn_80444A2C(R1Atomic *atomic, R1GxInstance *instance, R1ResEntry **repEntry, void **sources,
                u32 geometryFlags, u32 targetFlags) {
    s32 numVertices;
    R1Geometry *geometry = atomic->m_geometry;

    numVertices = geometry->m_numVertices;

    if ((*repEntry)->link.next != NULL) {
        LL_REMOVE(&(*repEntry)->link);
        LL_ADD_FRONT(RES_USED, &(*repEntry)->link);
    }
    (*repEntry)->destroyNotify = (void (*)(R1ResEntry *))fn_804448B8;

    if (sources[0] == NULL) {
        u32 index;
        index = 0;
        sources[index] = instance->streams[index].data;
        instance->streams[index].data = NULL;
        index++;
        if (geometryFlags & 0x10) {
            if (targetFlags & 0x10) {
                sources[index] = instance->streams[index].data;
            }
            index++;
        }
        if (geometryFlags & 0x8) {
            if (targetFlags & 0x8) {
                sources[index] = instance->streams[index].data;
            }
            index++;
        }
        if ((geometryFlags & 0x84) && (targetFlags & 0x84)) {
            sources[index] = instance->streams[index].data;
        }
    }

    if (instance->streams[0].data != NULL) {
        if (!fn_8049A78C(RES_OF(instance->streams[0].data)->instance.token)) {
            RES_OF(instance->streams[0].data)->entry.ownerRef = NULL;
            instance->streams[0].data = NULL;
        }
    }

    if (instance->streams[0].data == NULL) {
        u32 sizes[4];
        u32 total;
        u32 index;
        R1ResEntry *entry;
        void *source;

        index = 0;
        sizes[index] = (instance->streams[index].stride * numVertices + 31) & ~31;
        total = sizes[index] + 6;
        index++;
        if (geometryFlags & 0x10) {
            if (targetFlags & 0x10) {
                sizes[index] = (instance->streams[index].stride * numVertices + 31) & ~31;
                total += sizes[index];
            }
            index++;
        }
        if (geometryFlags & 0x8) {
            if (targetFlags & 0x8) {
                sizes[index] = (instance->streams[index].stride * numVertices + 31) & ~31;
                total += sizes[index];
            }
            index++;
        }
        if ((geometryFlags & 0x84) && (targetFlags & 0x84)) {
            sizes[index] = (instance->streams[index].stride * numVertices + 31) & ~31;
            total += sizes[index];
        }

        entry = fn_80480878(atomic, &instance->streams[0].data, total, fn_804449A4);
        if (geometry->m_numMorphTargets == 1) {
            source = geometry->m_repEntry;
        } else {
            source = atomic->m_repEntry;
        }
        if (entry == NULL || source == NULL) {
            if (entry != NULL) {
                fn_8048071C(entry);
            }
            return 0;
        }
        index = 0;
        instance->streams[index].data = (void *)(((u32)instance->streams[index].data + 0x3D) & ~0x1F);
        index++;
        if (geometryFlags & 0x10) {
            if (targetFlags & 0x10) {
                instance->streams[index].data =
                    (u8 *)instance->streams[index - 1].data + sizes[index - 1];
            }
            index++;
        }
        if (geometryFlags & 0x8) {
            if (targetFlags & 0x8) {
                instance->streams[index].data =
                    (u8 *)instance->streams[index - 1].data + sizes[index - 1];
            }
            index++;
        }
        if ((geometryFlags & 0x84) && (targetFlags & 0x84)) {
            instance->streams[index].data =
                (u8 *)instance->streams[index - 1].data + sizes[index - 1];
        }
        RES_OF(instance->streams[0].data) = (R1GxResEntry *)entry;
    } else {
        if (RES_OF(instance->streams[0].data)->entry.link.next != NULL) {
            LL_REMOVE(&RES_OF(instance->streams[0].data)->entry.link);
            LL_ADD_FRONT(RES_USED, &RES_OF(instance->streams[0].data)->entry.link);
        }
    }
    RES_OF(instance->streams[0].data)->instance.token = lbl_805EDF40;
    return 1;
}

/* GQR6 is a special register C cannot reach: set it with a short asm statement, as
 * RpInterpolatorGameCube.c's SetGQR6 does. Here it is a macro: as an inline function its
 * definition and expansions would use up front-end numbers that retail's count does not have. */
#define SetGQR6(v) { register u32 gq_ = (v); asm { mtspr GQR6, gq_ } }

/* A quantised stream's format from the vertex descriptor (lbl_805F1520 in RpGeometry): the GQR
 * value (the GX type and fraction bits for both the load and the store half) through gqr, and
 * the bytes per component as the result. The tables are the helpers' local arrays, declared first
 * (retail's .sdata2 numbers and ascending stack order); the caller handles a geometry without a
 * descriptor (floats, 4 bytes per component). */
static inline u32 DMorphPositionsFormat(const R1VertexDesc *desc, u32 *gqr) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u32 value = (desc->frac[0] << 8) | types[desc->type[0]];

    *gqr = value | (value << 16);
    return sizes[desc->type[0]];
}

/* The normals' format: the GQR value through gqr, the bytes per component through size, and as
 * the result the helpers' scale: six times the component size when the normals are fixed point
 * (the descriptor's fraction bits), else 0. The GQR value's fraction bits are looked up before its
 * type: that order gives the table addresses retail's volatile registers. */
static inline u32 DMorphNormalsFormat(const R1VertexDesc *desc, u32 *gqr, u32 *size) {
    u8 types[5] = {4, 6, 5, 7, 0};
    u8 sizes[5] = {1, 1, 2, 2, 4};
    u8 fracs[5] = {0, 6, 0, 14, 0};
    u32 value = (fracs[desc->type[1]] << 8) | types[desc->type[1]];

    *gqr = value | (value << 16);
    *size = sizes[desc->type[1]];
    return desc->frac[1] != 0 ? *size * 6 : 0;
}

/* The pipeline's instance callback: reserves the streams (fn_80444A2C), then writes each stream a
 * target changes as its source plus every target's deltas scaled by the target's weight (a
 * target's runs byte: bit 7 set, the next count points carry deltas; clear, skip count points).
 * The positions and normals go through the paired-single helpers, which read and write them in
 * the vertex format's quantization (GQR6, a special register C cannot reach, is set with a short
 * asm statement); the colours and texture coordinates are blended here.
 * The atomic's plugin offset is read once into a local (retail keeps it in r31 for the whole
 * function and adds it to the atomic at each use). The positions, normals and colours share the
 * function's `source` and `first` (the texture coordinates' block declares its own `first`):
 * as later live ranges of one variable they are numbered among GC/2.7's later webs, which gives
 * retail's registers for the normals' and colours' flags (see the file comment, wave 57).
 * The loops are while loops, the positions' component size is a conditional expression, and the
 * function returns its object parameter on both exits (see the file comment, wave 58). */
R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {
    s32 offset = lbl_805F1430;
    R1Atomic *atomic = object;
    R1DMorphGeometryData *data;
    R1GxInstance *instance;
    u32 numVertices;
    u32 geometryFlags;
    u32 gqr;
    float weight;
    u32 index;
    u32 i;
    u32 run;
    s32 first;
    u8 *source;
    R1Geometry *geometry;
    u32 targetFlags;

    geometry = atomic->m_geometry;
    data = DMORPH_OF(geometry);
    if (data == NULL) {
        return object;
    }
    targetFlags = 2;
    instance = &((R1GxResEntry *)*repEntry)->instance;
    geometryFlags = geometry->m_flags;
    i = 0;
    while (i < data->m_numTargets) {
        targetFlags |= data->m_targets[i].m_flags;
        i++;
    }
    if (!fn_80444A2C(atomic, instance, repEntry, data->m_sources, geometryFlags, targetFlags)) {
        return NULL;
    }
    numVertices = geometry->m_numVertices;

    index = 0;
    if (targetFlags & 2) {
        u32 componentSize;

        gqr = 0;
        componentSize = VERTEX_DESC(geometry) != NULL ? DMorphPositionsFormat(VERTEX_DESC(geometry), &gqr) : 4;
        SetGQR6(gqr);
        first = 1;
        source = data->m_sources[index];
        i = 0;
        while (i < data->m_numTargets) {
            R1DMorphTarget *target = &data->m_targets[i];
            if ((target->m_flags & 2) && ((R1DMorphAtomicData *)((u8 *)atomic + offset))->m_values[i] != 0.0f) {
                u32 *runs;
                float *deltas;
                void *dst;

                weight = ((R1DMorphAtomicData *)((u8 *)atomic + offset))->m_values[i];
                runs = (u32 *)&target->m_runs;
                deltas = (float *)target->m_vertices;
                dst = instance->streams[index].data;
                if (first) {
                    fn_804459C0(dst, source, deltas, &weight, runs, componentSize, 0);
                    first = 0;
                } else {
                    fn_80445AE8(dst, dst, deltas, &weight, runs, componentSize, 0);
                }
            }
            i++;
        }
        if (first) {
            fn_80445C00(instance->streams[index].data, source, componentSize, 0, numVertices);
        }
    }
    index++;

    if (targetFlags & 0x10) {
        u32 componentSize;
        u32 scale;

        gqr = 0;
        if (VERTEX_DESC(geometry) != NULL) {
            scale = DMorphNormalsFormat(VERTEX_DESC(geometry), &gqr, &componentSize);
        } else {
            componentSize = 4;
            scale = 0;
        }
        SetGQR6(gqr);
        source = data->m_sources[index];
        first = 1;
        i = 0;
        while (i < data->m_numTargets) {
            R1DMorphTarget *target = &data->m_targets[i];
            if ((target->m_flags & 0x10) && ((R1DMorphAtomicData *)((u8 *)atomic + offset))->m_values[i] != 0.0f) {
                u32 *runs;
                float *deltas;
                void *dst;

                weight = ((R1DMorphAtomicData *)((u8 *)atomic + offset))->m_values[i];
                runs = (u32 *)&target->m_runs;
                deltas = (float *)target->m_normals;
                dst = instance->streams[index].data;
                if (first) {
                    fn_804459C0(dst, source, deltas, &weight, runs, componentSize, scale);
                    first = 0;
                } else {
                    fn_80445AE8(dst, dst, deltas, &weight, runs, componentSize, scale);
                }
            }
            i++;
        }
        if (first) {
            fn_80445C00(instance->streams[index].data, source, componentSize, scale, numVertices);
        }
    }
    if (geometryFlags & 0x10) {
        index++;
    }

    if (targetFlags & 0x8) {
        R1RGBA *source = data->m_sources[index];

        first = 1;
        i = 0;
        while (i < data->m_numTargets) {
            R1DMorphTarget *target = &data->m_targets[i];
            if ((target->m_flags & 0x8) && ((R1DMorphAtomicData *)((u8 *)atomic + offset))->m_values[i] != 0.0f) {
                R1RGBA *delta;
                R1RGBA *dst;
                u32 j;

                weight = ((R1DMorphAtomicData *)((u8 *)atomic + offset))->m_values[i];
                delta = (R1RGBA *)target->m_preLitLum;
                dst = instance->streams[index].data;
                if (first) {
                    run = 0;
                    while (run < target->m_runsSize) {
                        if (target->m_runs[run] & 0x80) {
                            j = 0;
                            while (j < (target->m_runs[run] & 0x7F)) {
                                dst->red = source->red + (s32)(weight * delta->red);
                                dst->green = source->green + (s32)(weight * delta->green);
                                dst->blue = source->blue + (s32)(weight * delta->blue);
                                dst->alpha = source->alpha + (s32)(weight * delta->alpha);
                                delta++;
                                source++;
                                dst++;
                                j++;
                            }
                        } else {
                            j = 0;
                            while (j < (target->m_runs[run] & 0x7F)) {
                                dst->red = source->red;
                                dst->green = source->green;
                                dst->blue = source->blue;
                                dst->alpha = source->alpha;
                                source++;
                                dst++;
                                j++;
                            }
                        }
                        run++;
                    }
                    first = 0;
                } else {
                    run = 0;
                    while (run < target->m_runsSize) {
                        u8 code = target->m_runs[run];
                        if (code & 0x80) {
                            j = 0;
                            while (j < (target->m_runs[run] & 0x7F)) {
                                dst->red = dst->red + (s32)(weight * delta->red);
                                dst->green = dst->green + (s32)(weight * delta->green);
                                dst->blue = dst->blue + (s32)(weight * delta->blue);
                                dst->alpha = dst->alpha + (s32)(weight * delta->alpha);
                                delta++;
                                dst++;
                                j++;
                            }
                        } else {
                            dst += code & 0x7F;
                        }
                        run++;
                    }
                }
            }
            i++;
        }
        if (first) {
            R1RGBA *dst = instance->streams[index].data;
            i = 0;
            while (i < numVertices) {
                *dst++ = *source++;
                i++;
            }
        }
    }
    if (geometryFlags & 0x8) {
        index++;
    }

    if (targetFlags & 0x4) {
        /* A flag of its own: as one more live range of the function's `first` it moves most of
         * the function's loop registers (wave 57: 146 rows differ instead of 56). */
        s32 first = 1;
        R1TexCoords *source = data->m_sources[index];

        i = 0;
        while (i < data->m_numTargets) {
            R1DMorphTarget *target = &data->m_targets[i];
            if ((target->m_flags & 0x4) && ((R1DMorphAtomicData *)((u8 *)atomic + offset))->m_values[i] != 0.0f) {
                R1TexCoords *delta;
                u32 j;
                R1TexCoords *dst;

                weight = ((R1DMorphAtomicData *)((u8 *)atomic + offset))->m_values[i];
                delta = (R1TexCoords *)target->m_texCoords;
                dst = instance->streams[index].data;
                if (first) {
                    run = 0;
                    while (run < target->m_runsSize) {
                        if (target->m_runs[run] & 0x80) {
                            j = 0;
                            while (j < (target->m_runs[run] & 0x7F)) {
                                dst->u = weight * delta->u + source->u;
                                dst->v = weight * delta->v + source->v;
                                delta++;
                                source++;
                                dst++;
                                j++;
                            }
                        } else {
                            j = 0;
                            while (j < (target->m_runs[run] & 0x7F)) {
                                dst->u = source->u;
                                dst->v = source->v;
                                source++;
                                dst++;
                                j++;
                            }
                        }
                        run++;
                    }
                    first = 0;
                } else {
                    run = 0;
                    while (run < target->m_runsSize) {
                        u8 code = target->m_runs[run];
                        if (code & 0x80) {
                            j = 0;
                            while (j < (target->m_runs[run] & 0x7F)) {
                                dst->u = weight * delta->u + dst->u;
                                dst->v = weight * delta->v + dst->v;
                                delta++;
                                dst++;
                                j++;
                            }
                        } else {
                            dst += code & 0x7F;
                        }
                        run++;
                    }
                }
            }
            i++;
        }
        if (first) {
            R1TexCoords *dst = instance->streams[index].data;
            i = 0;
            while (i < numVertices) {
                *dst++ = *source++;
                i++;
            }
        }
    }

    DCStoreRange(&RES_OF(instance->streams[0].data)->instance,
                 RES_OF(instance->streams[0].data)->entry.size - 6);
    fn_80394F2C();
    return object;
}

/* The pipeline's render callback. */
void *fn_80445934(u32 *object, u32 argument) {
    u32 *owner = (u32 *)object[6];
    if ((owner[2] & 0x02000000) != 0) {
        s32 mode = fn_80462C28();
        if (mode == 1) fn_80462C20(0);
        fn_804639AC(object, argument);
        if (mode == 1) fn_80462C20(1);
    } else {
        fn_804639AC(object, argument);
    }
    return object;
}

/* The delta blend helpers, hand-written paired-single assembly in the original: none has a compiler
 * prologue or frame, all three program nothing but read and write the instanced streams through
 * GQR6 (psq_lux/psq_stux with the component size as the update stride), walk the run-length
 * table with lbzu and compare in cr2, and count with bdnz encoded with a condition field (bc 16,1)
 * that no compiler emits.
 * fn_804459C0: dst = source + delta * *weight over the runs, the first target. */
asm void fn_804459C0(void *dst, void *source, float *deltas, float *weight, u32 *runs,
                     u32 componentSize, u32 scale) {
    nofralloc
    lwz r10, 4(r7)
    cmpwi r10, 0
    blelr+
    lwz r11, 0(r7)
    subi r11, r11, 1
    lfs f0, 0(r6)
    rotlwi r12, r8, 1
    subf r3, r8, r3
    subf r4, r8, r4
L_804459E4:
    lbzu r0, 1(r11)
    cmpwi cr2, r0, 128
    andi. r0, r0, 127
    blt cr2, L_80445AB4
    bgt+ L_80445A08
    subi r10, r10, 1
    cmpwi r10, 0
    bgt- L_804459E4
    blr
L_80445A08:
    andi. r6, r0, 1
    srawi r0, r0, 1
    beq L_80445A48
    psq_l f1, 0(r5), 0, 0
    psq_l f2, 8(r5), 1, 0
    addi r5, r5, 12
    psq_lux f3, r4, r8, 0, 6
    psq_lux f4, r4, r12, 1, 6
    add r4, r4, r9
    ps_madd f5, f1, f0, f3
    ps_madd f6, f2, f0, f4
    psq_stux f5, r3, r8, 0, 6
    psq_stux f6, r3, r12, 1, 6
    add r3, r3, r9
    cmpwi r0, 0
    ble L_80445AD8
L_80445A48:
    mtctr r0
L_80445A4C:
    psq_l f1, 0(r5), 0, 0
    psq_l f2, 8(r5), 1, 0
    psq_lux f3, r4, r8, 0, 6
    psq_lux f4, r4, r12, 1, 6
    add r4, r4, r9
    psq_l f5, 12(r5), 0, 0
    psq_l f6, 20(r5), 1, 0
    psq_lux f7, r4, r8, 0, 6
    psq_lux f8, r4, r12, 1, 6
    add r4, r4, r9
    addi r5, r5, 24
    ps_madd f9, f1, f0, f3
    ps_madd f10, f2, f0, f4
    ps_madd f11, f5, f0, f7
    ps_madd f12, f6, f0, f8
    psq_stux f9, r3, r8, 0, 6
    psq_stux f10, r3, r12, 1, 6
    add r3, r3, r9
    psq_stux f11, r3, r8, 0, 6
    psq_stux f12, r3, r12, 1, 6
    add r3, r3, r9
    bc 17, 1, L_80445A4C
    subi r10, r10, 1
    cmpwi r10, 0
    bgt- L_804459E4
    blr
L_80445AB4:
    ble- L_804459E4
    mtctr r0
L_80445ABC:
    psq_lux f3, r4, r8, 0, 6
    psq_lux f4, r4, r12, 1, 6
    add r4, r4, r9
    psq_stux f3, r3, r8, 0, 6
    psq_stux f4, r3, r12, 1, 6
    add r3, r3, r9
    bc 17, 1, L_80445ABC
L_80445AD8:
    subi r10, r10, 1
    cmpwi r10, 0
    bgt- L_804459E4
    blr
}

/* fn_80445AE8: dst += delta * *weight over the runs, every later target. */
asm void fn_80445AE8(void *dst, void *source, float *deltas, float *weight, u32 *runs,
                     u32 componentSize, u32 scale) {
    nofralloc
    lwz r10, 4(r7)
    cmpwi r10, 0
    blelr
    lwz r11, 0(r7)
    subi r11, r11, 1
    lfs f0, 0(r6)
    rotlwi r12, r8, 1
    subf r3, r8, r3
    subf r4, r8, r4
L_80445B0C:
    lbzu r0, 1(r11)
    cmpwi cr2, r0, 128
    andi. r0, r0, 127
    blt cr2, L_80445BDC
    bgt+ L_80445B30
    subi r10, r10, 1
    cmpwi r10, 0
    bgt L_80445B0C
    blr
L_80445B30:
    andi. r6, r0, 1
    srawi r0, r0, 1
    beq L_80445B70
    psq_l f1, 0(r5), 0, 0
    psq_l f2, 8(r5), 1, 0
    addi r5, r5, 12
    psq_lux f3, r4, r8, 0, 6
    psq_lux f4, r4, r12, 1, 6
    add r4, r4, r9
    ps_madd f5, f1, f0, f3
    ps_madd f6, f2, f0, f4
    psq_stux f5, r3, r8, 0, 6
    psq_stux f6, r3, r12, 1, 6
    add r3, r3, r9
    cmpwi r0, 0
    ble L_80445BF0
L_80445B70:
    mtctr r0
L_80445B74:
    psq_l f1, 0(r5), 0, 0
    psq_l f2, 8(r5), 1, 0
    psq_lux f3, r4, r8, 0, 6
    psq_lux f4, r4, r12, 1, 6
    add r4, r4, r9
    psq_l f5, 12(r5), 0, 0
    psq_l f6, 20(r5), 1, 0
    psq_lux f7, r4, r8, 0, 6
    psq_lux f8, r4, r12, 1, 6
    add r4, r4, r9
    ps_madd f9, f1, f0, f3
    ps_madd f10, f2, f0, f4
    ps_madd f11, f5, f0, f7
    ps_madd f12, f6, f0, f8
    psq_stux f9, r3, r8, 0, 6
    psq_stux f10, r3, r12, 1, 6
    add r3, r3, r9
    psq_stux f11, r3, r8, 0, 6
    psq_stux f12, r3, r12, 1, 6
    add r3, r3, r9
    addi r5, r5, 24
    bc 16, 1, L_80445B74
    subi r10, r10, 1
    cmpwi r10, 0
    bgt L_80445B0C
    blr
L_80445BDC:
    add r6, r8, r12
    add r6, r6, r9
    mullw r6, r0, r6
    add r4, r4, r6
    add r3, r3, r6
L_80445BF0:
    subi r10, r10, 1
    cmpwi r10, 0
    bgt L_80445B0C
    blr
}

/* fn_80445C00: copies count source vertices into the stream unchanged (no target applies). */
asm void fn_80445C00(void *dst, void *source, u32 componentSize, u32 scale, u32 count) {
    nofralloc
    cmpwi r7, 0
    blelr+
    mtctr r7
    rotlwi r8, r5, 1
    subf r3, r5, r3
    subf r4, r5, r4
L_80445C18:
    psq_lux f0, r4, r5, 0, 6
    psq_lux f1, r4, r8, 1, 6
    add r4, r4, r6
    psq_stux f0, r3, r5, 0, 6
    psq_stux f1, r3, r8, 1, 6
    add r3, r3, r6
    bc 16, 1, L_80445C18
    blr
}

u32 fn_80445C38(void *object) {
    void *result = fn_8046335C(0x122, object, (R1Callback)fn_80445934,
                               (R1Callback)fn_80444E7C, (R1Callback)fn_80463428,
                               (R1Callback)fn_80462914);
    if (result == NULL) return 0;
    lbl_805F1438[1] = (u32)result;
    return 1;
}

u32 fn_80445C9C(void) {
    if (lbl_805F1438[1] != 0) {
        fn_8049B800((void *)lbl_805F1438[1]);
        lbl_805F1438[1] = 0;
    }
    return 1;
}

void fn_80445CE0(u32 *object, u32 index) {
    object[0x1B] = lbl_805F1438[index];
}
