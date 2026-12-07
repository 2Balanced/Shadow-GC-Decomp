/* RenderWare 3.7 world plugin: the mesh optimiser (triangle strips and lists), 0x8045CA38-0x8045F2A0
 * (wave 41 re-cut of the size-cut Game/RwCpp22 tail and Game/RwCpp23 head). The file owns the
 * strip method record (.data 0x8056D868: callback fn_8045EF3C and its data) and one integer
 * constant (.sdata2 0x805FB170). It reads the mesh module record of the mesh file in front of it
 * and calls that file's allocation helper, which the mesh reader expands. The world-sector file
 * behind it starts with its module open/close.
 *
 * Names are inferred from behaviour: fn_8045CA38 is the qsort comparator of the strip builder,
 * fn_8045CED8 builds the triangle graph (triangles, edges, neighbour counts), fn_8045D20C marks a
 * triangle used, fn_8045D3A8 walks a strip across free triangles, fn_8045D898 builds the strips of
 * one material (both ways from a start triangle, trying its three start edges when asked),
 * fn_8045E51C joins them into one, fn_8045E904 is the strip builder (sort by material, strip,
 * join, copy into a mesh header), fn_8045EF3C RpBuildMeshGenerateDefaultTriStrip, fn_8045EF64 the
 * triangle-list builder and fn_8045F1FC _rpMeshOptimise (strip callback or list builder, then the
 * build mesh is destroyed). The graph, edge and strip records are typed below (TriStripNode,
 * TriStripEdge, TriStripList); fn_8045CBD4..fn_8045D20C are older untyped drafts that match.
 * Built with cflags_rw_r3 (configure.py): C, functions in definition order (GC 1.3-2.7 give the
 * same code; 1.0-1.2.5n and 3.0 do not). The sort-key constant lbl_805FB170 is a one-element const
 * array: C puts a const scalar in .sdata, an aggregate in .sdata2, and the comparator loads it.
 *
 * Wave 47 (probes/RenderWare_RpTriStrip_W47*.py, tools/alloctrace.py): fn_8045E904 matches with
 * the mesh header declared ahead of `meshes` (a higher node index, so it is coloured before the
 * meshes array and opens r23) and the final block's mesh cursor declared at function scope after
 * numGroups (coloured before `next`, so it reuses r22 instead of opening r21). fn_8045D3A8: the
 * strip parameter (degree 119) drops to 27 by the second pass and is pushed first; retail needs it
 * two neighbours higher to be coloured first (r31). Getters fold away, helpers returning a local
 * do not add coalesced copies, and assigning `usable` from the open-edge helpers changes the code
 * (W47c-e). fn_8045CA38: the left terms' masked results are low-index nodes coloured last, retail
 * has the right terms' there; comparison directions, if/ternary forms, locals for the keys and
 * single-expression sums do not swap them (W47b).
 * Wave 49 (alloctrace + colsim): fn_8045D3A8 needs the strip (v32) renumbered above the hoisted
 * /3 constant or two more neighbours; a block-local `u16 last` for the strip's last index ahead
 * of TriStripNodeEdge gives one (pushed at 28 of 29); a second was not found among about 20 locals,
 * copies and helpers. fn_8045CA38: whichever ternary of a pair is written first gets the low
 * index (writing right before left reschedules the block, 23 to 48 rows).
 * Wave 50 (probes/RenderWare_RpTriStrip_W50*.py, colsim): fn_8045CA38 matches with the first
 * pair's right term through the inline TriStripKeyLess (its result is numbered after the left
 * term's). fn_8045D3A8 is down to the saved registers (79 rows): the vertex is chosen with an
 * if/else (the ternary's temporary was numbered above the locals: retail's r7 for the vertex);
 * what-if replays show that two more coalesced neighbours of the strip (on it alone, or on every
 * long-lived value) give every retail register. Not found: inline helpers with several
 * returns (they change the code), the free tests as inline functions, TriStripNodeEdge's
 * parameter types, getters, block copies of the edge, strip and previous edge (folded), the
 * walk as an inline function (not expanded); a `last` local gives one and changes r8/r10.
 * Wave 52 (R1, probes/RenderWare_RpTriStrip_W52R1*.py, colsim): every retail register follows from
 * the strip numbered anywhere after the hoisted /3 constant (v87, a temporary of the `% 3` in the
 * loop), i.e. as a back-end temporary rather than a parameter. Not found: append helpers taking
 * the strip, the parameter renamed and copied into `strip` (top, loop, propagation off), the walk
 * as an inline expanded under inline_max_size (the code changes, 312 instructions).
 * Wave 53 (R1, probes/RenderWare_RpTriStrip_W53R1*.py): opt_lifetimes off alone and paired, the
 * strip as an integer or byte-pointer parameter cast at each use, as a one-expression inline's
 * result (coalesced into the parameter), and the walk as an expanded inline with one exit (break
 * for the early return: 334 rows) leave 79 rows.
 * Wave 54 (R1, probes/RenderWare_RpTriStrip_W54R1.py): autowant/colsim again gives the strip at
 * v87.5..160.5 or two more neighbours; the edge index, the next edge and the far vertex through
 * inline helpers returning a local (coalesced results), alone, combined and with `last`: 79-143.
 * Wave 55 (R1, probes/RenderWare_RpTriStrip_W55R1*.py): the two neighbours found, not yet their
 * source: `if (edge == NULL) edge = NULL;` at the top of each edge test (W55R1b c_all) makes the
 * dead-end tests' parameters variables of their own, copied from the edge and coalesced back (v79
 * into v71, v81 into v73: never pushed, so they stay counted), and the trace then gives every
 * retail register (the strip r31, the /3 constant r30, count..edge r29..r23; 38 rows, all from
 * the 22 instructions the tests add). Code-free writes do not keep the copy: a self-assignment
 * with or without casts, `edge += 0`, a dead write before the return (also under
 * opt_dead_assignments off), the free count stored back into the parameter, cast or `*&`
 * arguments, const/void * parameter types, the inner results kept in locals (79-98); the strip
 * as a local struct's field is propagated back into the parameter (79).
 * Wave 56 (R1, probes/RenderWare_RpTriStrip_W56R1*.py, alloctrace): fn_8045D3A8 matches and the
 * file is Matching. The two neighbours came from the turn test: retail copies usable's zero into
 * the open flag and the first free flag (`li r9,0; mr r8,r9; mr r6,r9`), so usable is a local of
 * the open-edge helper too. Each helper keeps the result and the open flag as two locals (set FALSE
 * in that order) and the caller takes a ternary of the two helpers: the helpers' results and the
 * ternary's temporary coalesce into one node (two never-pushed copies, v74/v76 into v72), the strip
 * reaches degree 121 and is coloured first (r31). Nested helpers (W56R1b t3/t4) give the same
 * saved registers but swap r8/r9 (the inner helper's local is numbered below the outer one, as the
 * dead-end test's full flag below dead); a helper assigned in if/else adds two copies (318).
 * The zero word after the sort key (.sdata2 0x805FB174) is the linker's padding before the next
 * file's 8-byte-aligned .sdata2, as in RpWorld.
 * Wave 46: fn_8045EF64 matches with the loop's counter and cursor set before the first mesh's
 * index pointer is stored (a climb over that block's statement order, build/t/climb.py-style; the
 * constant 1 of the mesh count then takes r3 as in retail, W43/W43b/W46 tried the header stores).
 * Wave 43 (probes/RenderWare_RpTriStrip_W43*.py): fn_8045D898 and fn_8045E51C match. What they
 * needed: every local of fn_8045D898 at the top in retail's register order (GC/2.7 gives the
 * locals saved registers in declaration order, after the hoisted temporaries and before the
 * parameters), the trial loop as for(;;) with continue/break (retail tests the trial count
 * after each emission instead of at the loop end), `numUsed = saved; numUsed++;` and the node
 * free loop over a pointer; in fn_8045E51C the strips left counted by the size loop and a block
 * counter for the last copy. Left as near misses, all register assignment:
 *   fn_8045D3A8 (the walk; matched in wave 56): retail gives the strip parameter r31, above the
 *     hoisted /3 constant and the locals, GC/2.7 gave it the lowest register (some 40 shapes:
 *     local copies, K&R, void * parameter, register, the walk's helpers and every optimizer
 *     pragma, W43f-W43i, W43q, W43r). Its dead-end and turn tests are inline helpers: the
 *     dead-end test is two nested helpers, the turn test one helper with two flags per trial
 *     kind, which is what gives retail's `mr` copies of the constants.
 *   fn_8045E904 (matched in wave 47; 6 rows in wave 46, from 13): the final mesh header (retail r23, ours r21);
 *     the locals are at the top in retail's order, the final block's three in a block of their
 *     own, the group loop counted by i (W43d, W43e). Wave 46 (statement and declaration climbs):
 *     the serial number read before the index pointer is formed, the mesh stepped before its
 *     source is freed and the header declared after `next`; the header declared in the final
 *     block at each place does not move it (W46b).
 *   fn_8045CA38 (matched in wave 50). */
#include <dolphin/types.h>
#include "Game/rw/r3.h"

/* The untyped drafts below still index the engine block by offset. */
#define RWENGINEBYTES ((u8 *)lbl_805F15B4)

extern RwModuleInfo lbl_805F14F0; /* mesh module record (mesh file) */

void *memcpy(void *destination, const void *source, u32 size);
u32 *fn_8045BF30(u32 size);
u32 fn_8045C26C(u32 *object);
u32 *fn_8045C4E4(u32 *object, u32 (*callback)(u8 *, u32 *, u32), u32 argument);
void fn_803AB44C(void *base, u32 count, u32 size, s32 (*compare)(const void *, const void *)); /* qsort */
RwFreeList *fn_8047FBD8(u32 size, u32 count, u32 alignment, u32 tag); /* RwFreeListCreate */
s32 fn_8047FCDC(RwFreeList *list); /* RwFreeListDestroy */
void fn_8045EF3C(u32 first);
u32 *fn_8045EF64(u32 *object, u32 value);

/* The empty mesh header returned for a build mesh without triangles, then the strip method:
 * its callback and data. */
static u32 lbl_8056D868[6] = { 0, 0, 0, 0, (u32)fn_8045EF3C, 0 };

/* The sort key bit of a triangle whose material is see-through (a texture raster with alpha, or
 * a colour alpha below 255). An aggregate, so C puts it in .sdata2 and the comparator loads it. */
static const u32 lbl_805FB170[1] = { 0x10 };

typedef struct TriStripNode TriStripNode;
typedef struct TriStripEdge TriStripEdge;
typedef struct TriStripList TriStripList;

/* An edge of the strip builder's triangle graph (16 bytes, from a free list of its own): its two
 * vertices, the triangle that made it and the neighbour that shares it, and the next edge. */
struct TriStripEdge {
    u16 vertIndex[2];      /* 0x00 */
    TriStripNode *node[2]; /* 0x04 */
    TriStripEdge *next;    /* 0x0C */
};

/* A triangle of the graph (36 bytes), kept in a bucket list by its number of neighbours. */
struct TriStripNode {
    u32 index;              /* 0x00: the build mesh triangle */
    TriStripEdge *edges[3]; /* 0x04: (v0, v1), (v1, v2), (v2, v0) */
    TriStripNode *next;     /* 0x10 */
    TriStripNode *prev;     /* 0x14 */
    s32 used;               /* 0x18: in a strip */
    s32 testUsed;           /* 0x1C: in the strip being tried */
    u8 numNeighbours;       /* 0x20 */
};

/* A strip of vertex indices (16 bytes, from the mesh module's strip free list). */
struct TriStripList {
    u16 *indices;       /* 0x00 */
    u32 numIndices;     /* 0x04 */
    u32 size;           /* 0x08 */
    TriStripList *next; /* 0x0C */
};

/* The triangles of one material (12 bytes). */
typedef struct TriStripGroup {
    u32 unused;         /* 0x00 */
    u32 numTriangles;   /* 0x04: the first triangle until the next group starts */
    RpMaterial *material; /* 0x08 */
} TriStripGroup;

/* The mesh module's globals as this file sees them: the strip free list follows the serial number. */
typedef struct TriStripMeshGlobals {
    s16 nextSerialNum;         /* 0x00 */
    u8 pad2[2];
    RwFreeList *stripFreeList; /* 0x04 */
} TriStripMeshGlobals;

#define TRISTRIPFREELIST (RWPLUGINGLOBAL(TriStripMeshGlobals, lbl_805F14F0).stripFreeList)

#define TRISTRIPFREE(node, flag) ((node) != NULL && (node)->flag == 0)
#define TRISTRIPNUMFREE(edge, flag) (TRISTRIPFREE((edge)->node[0], flag) + TRISTRIPFREE((edge)->node[1], flag))

typedef struct TriStripEdgeRecord {
    u16 first;
    u16 second;
    u16 third;
    u16 padding;
    u32 value;
    u16 fourth;
    u16 fifth;
    u16 sixth;
    u16 seventh;
} TriStripEdgeRecord;

static inline u32 *TriStripLinkEdge(u32 **head, u32 **slot, u32 *allocator, u16 key_a, u16 key_b) {
    u32 *record = *head;
    while (record != NULL) {
        if (key_a == *(u16 *)((u8 *)record + 2) && key_b == *(u16 *)record && record[2] == 0) {
            ((u8 *)record[1])[32]++;
            ((u8 *)slot[0])[32]++;
            record[2] = (u32)slot[0];
            return record;
        }
        record = (u32 *)record[3];
    }
    record = ((u32 *(*)(u32 *, u32))*(u32 *)(RWENGINEBYTES + 0x118))(allocator, 0x00030502);
    *(u16 *)record = key_a;
    *(u16 *)((u8 *)record + 2) = key_b;
    record[1] = (u32)slot[0];
    record[2] = 0;
    record[3] = (u32)*head;
    *head = record;
    return record;
}

/* The key bit of the right triangle's first key (wave 50: the inline helper numbers its result
 * after the left term's, which gives retail's r12/r31 for the pair; the other terms are written
 * out). */
static inline s32 TriStripKeyLess(u32 a, u32 b, s32 bit) {
    return (a < b) ? bit : 0;
}

s32 fn_8045CA38(u32 **left_argument, u32 **right_argument) {
    s32 left_value = 0;
    s32 right_value = 0;
    u32 *left_child = (u32 *)(*left_argument)[2];
    u32 *right_child = (u32 *)(*right_argument)[2];
    if (left_child == right_child) {
        return 0;
    }
    if (left_child != NULL) {
        u32 *nested = (u32 *)left_child[0];
        if (nested != NULL) {
            s32 type = (*(u8 *)(*(u32 *)nested + 35) & 0xF) << 8;
            if (type == 0x100 || type == 0x300 || type == 0x500) {
                left_value = lbl_805FB170[0];
            }
        }
        if (((u8 *)left_child)[7] != 0xFF) {
            left_value |= lbl_805FB170[0];
        }
    }
    if (right_child != NULL) {
        u32 *nested = (u32 *)right_child[0];
        if (nested != NULL) {
            s32 type = (*(u8 *)(*(u32 *)nested + 35) & 0xF) << 8;
            if (type == 0x100 || type == 0x300 || type == 0x500) {
                right_value = lbl_805FB170[0];
            }
        }
        if (((u8 *)right_child)[7] != 0xFF) {
            right_value |= lbl_805FB170[0];
        }
    }
    left_value |= (*(u16 *)((u8 *)*left_argument + 16) > *(u16 *)((u8 *)*right_argument + 16)) ? 8 : 0;
    right_value |= TriStripKeyLess(*(u16 *)((u8 *)*left_argument + 16), *(u16 *)((u8 *)*right_argument + 16), 8);
    left_value |= (*(u16 *)((u8 *)*left_argument + 18) > *(u16 *)((u8 *)*right_argument + 18)) ? 4 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 18) < *(u16 *)((u8 *)*right_argument + 18)) ? 4 : 0;
    left_value |= (*(u16 *)((u8 *)*left_argument + 14) > *(u16 *)((u8 *)*right_argument + 14)) ? 2 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 14) < *(u16 *)((u8 *)*right_argument + 14)) ? 2 : 0;
    left_value |= (*(u16 *)((u8 *)*left_argument + 12) > *(u16 *)((u8 *)*right_argument + 12)) ? 1 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 12) < *(u16 *)((u8 *)*right_argument + 12)) ? 1 : 0;
    return left_value - right_value;
}

u32 *fn_8045CBD4(u32 *object) {
    u32 size;
    u32 *bitset;
    u32 groups;
    u16 *data;
    u32 count = object[1];
    data = (u16 *)object[0];
    groups = count / 3;
    {
    u32 bits = 0;
    u32 i = 0;
    while (i < count) {
        bits |= data[i];
        i++;
    }
    size = (bits + 31) >> 3;
    bitset = ((u32 *(*)(u32, u32))*(u32 *)(RWENGINEBYTES + 0x108))(size, 0x00010502);
    if (bitset != NULL) {
        u32 copy_size = object[1] * 2;
        u16 *copy = ((u16 *(*)(u32, u32))*(u32 *)(RWENGINEBYTES + 0x108))(copy_size, 0x00010502);
        if (copy != NULL) {
            memcpy(copy, data, copy_size);
            {
            u32 clear;
            u16 *source;
            u32 processed = 0;
            while (processed < groups) {
                clear = size;
                {
                u8 *clear_pointer = (u8 *)bitset;
                while (clear-- != 0) {
                    *clear_pointer++ = 0;
                }
                source = copy;
                { u32 j; for (j = 0; j < groups; j++) {
                    s32 first = source[0];
                    s32 second = source[1];
                    s32 third = source[2];
                    s32 mask;
                    if ((first & second & third) == 0xFFFF) {
                        goto next;
                    }
                    mask = 1 << (first & 31);
                    if (bitset[first >> 5] & mask) {
                        goto next;
                    }
                    if (bitset[second >> 5] & (1 << (second & 31))) {
                        goto next;
                    }
                    if (bitset[third >> 5] & (1 << (third & 31))) {
                        goto next;
                    }
                    bitset[first >> 5] |= mask;
                    bitset[source[1] >> 5] |= 1 << (source[1] & 31);
                    bitset[source[2] >> 5] |= 1 << (source[2] & 31);
                    processed++;
                    data[0] = source[0];
                    data[1] = source[1];
                    data[2] = source[2];
                    data += 3;
                    source[2] = 0xFFFF;
                    source[1] = 0xFFFF;
                    source[0] = 0xFFFF;
next:
                    source += 3;
                }}
            }}
            ((void (*)(u16 *))*(u32 *)(RWENGINEBYTES + 0x10C))(copy);
        }}
        ((void (*)(u32 *))*(u32 *)(RWENGINEBYTES + 0x10C))(bitset);
        return object;
    }
    return object;
}}

u32 *fn_8045CED8(u32 count, u32 *output, u32 **head, u8 *input) {
    u32 *slots = ((u32 *(*)(u32, u32))*(u32 *)(RWENGINEBYTES + 0x108))(count * 4, 0x00030502);
    output[0] = (u32)fn_8047FBD8(36, count, 4, 0x00030502);
    output[1] = (u32)fn_8047FBD8(16, count / 2 + 1, 4, 0x00030502);
    {
    u32 *slot = slots;
    u8 *current = input;
    u32 index = 0;
    while (index < count) {
        slot[0] = (u32)((u32 *(*)(u32 *, u32))*(u32 *)(RWENGINEBYTES + 0x118))(
            (u32 *)output[0], 0x00030502);
        ((u8 *)slot[0])[32] = 0;
        ((u32 *)slot[0])[0] = index;
        ((u32 *)slot[0])[5] = 0;
        ((u32 *)slot[0])[4] = 0;
        ((u32 *)slot[0])[6] = 0;
        ((u32 *)slot[0])[1] = (u32)TriStripLinkEdge(head, (u32 **)slot, (u32 *)output[1],
                                                        *(u16 *)current, *(u16 *)(current + 2));
        ((u32 *)slot[0])[2] = (u32)TriStripLinkEdge(head, (u32 **)slot, (u32 *)output[1],
                                                        *(u16 *)(current + 2), *(u16 *)(current + 4));
        ((u32 *)slot[0])[3] = (u32)TriStripLinkEdge(head, (u32 **)slot, (u32 *)output[1],
                                                        *(u16 *)(current + 4), *(u16 *)current);
        slot++;
        current += 20;
        index++;
    }
    return slots;
}}

void fn_8045D20C(u32 *object, u32 **array, s32 index) {
    if (index < 4) {
        object[7] = 1;
        return;
    }
    object[6] = 1;
    {
    u32 *head = array[((u8 *)object)[32]];
    if (head == object) {
        array[((u8 *)object)[32]] = (u32 *)head[4];
        if (array[((u8 *)object)[32]] != NULL) {
            array[((u8 *)object)[32]][5] = 0;
        }
    } else {
        if (object[4] != 0) {
            ((u32 *)object[4])[5] = object[5];
        }
        if (object[5] != 0) {
            ((u32 *)object[5])[4] = object[4];
        }
    }
    { u8 i; for (i = 0; i < 3; i++) {
        u32 *child;
        u32 *candidate = NULL;
        u32 *container = (u32 *)object[i + 1];
        child = (u32 *)container[1];
        if (child != NULL && child != object && (s32)child[6] == 0) {
            candidate = child;
        } else {
            child = (u32 *)container[2];
            if (child != NULL && (s32)child[6] == 0) {
                candidate = child;
            }
        }
        if (candidate != NULL) {
            head = array[((u8 *)candidate)[32]];
            if (head == candidate) {
                array[((u8 *)candidate)[32]] = (u32 *)head[4];
                if (array[((u8 *)candidate)[32]] != NULL) {
                    array[((u8 *)candidate)[32]][5] = 0;
                }
            } else {
                if (candidate[4] != 0) {
                    ((u32 *)candidate[4])[5] = candidate[5];
                }
                if (candidate[5] != 0) {
                    ((u32 *)candidate[5])[4] = candidate[4];
                }
            }
            ((u8 *)candidate)[32]--;
            candidate[4] = (u32)array[((u8 *)candidate)[32]];
            if (candidate[4] != 0) {
                ((u32 *)candidate[4])[5] = (u32)candidate;
            }
            array[((u8 *)candidate)[32]] = candidate;
            candidate[5] = 0;
        }
    }}
}}


/* The edge of a triangle that joins two vertices, either way round, or NULL. */
static inline TriStripEdge *TriStripNodeEdge(TriStripNode *node, u16 first, u16 second) {
    if ((node->edges[0]->vertIndex[0] == first && node->edges[0]->vertIndex[1] == second) ||
        (node->edges[0]->vertIndex[0] == second && node->edges[0]->vertIndex[1] == first)) {
        return node->edges[0];
    }
    if ((node->edges[1]->vertIndex[0] == first && node->edges[1]->vertIndex[1] == second) ||
        (node->edges[1]->vertIndex[0] == second && node->edges[1]->vertIndex[1] == first)) {
        return node->edges[1];
    }
    if ((node->edges[2]->vertIndex[0] == first && node->edges[2]->vertIndex[1] == second) ||
        (node->edges[2]->vertIndex[0] == second && node->edges[2]->vertIndex[1] == first)) {
        return node->edges[2];
    }
    return NULL;
}

/* Whether no triangle across an edge is free, in the strip being tried (Test) or for good. */
static inline s32 TriStripEdgeFullTest(TriStripEdge *edge) {
    s32 full = TRUE;
    if (edge != NULL && TRISTRIPNUMFREE(edge, testUsed) != 0) {
        full = FALSE;
    }
    return full;
}

static inline s32 TriStripEdgeFull(TriStripEdge *edge) {
    s32 full = TRUE;
    if (edge != NULL && TRISTRIPNUMFREE(edge, used) != 0) {
        full = FALSE;
    }
    return full;
}

/* Whether a triangle across an edge is free, so the walk can turn onto it. The result and the
 * open flag are two locals (retail copies the result's zero into the flag, see wave 56). */
static inline s32 TriStripEdgeOpenTest(TriStripEdge *edge) {
    s32 usable = FALSE;
    s32 open = FALSE;
    if (edge != NULL && TRISTRIPNUMFREE(edge, testUsed) != 0) {
        open = TRUE;
    }
    if (open) {
        usable = TRUE;
    }
    return usable;
}

static inline s32 TriStripEdgeOpen(TriStripEdge *edge) {
    s32 usable = FALSE;
    s32 open = FALSE;
    if (edge != NULL && TRISTRIPNUMFREE(edge, used) != 0) {
        open = TRUE;
    }
    if (open) {
        usable = TRUE;
    }
    return usable;
}

/* Whether the walk ends at an edge: nothing free across it. */
static inline s32 TriStripDeadEndTest(TriStripEdge *edge) {
    s32 dead = TRUE;
    if (!TriStripEdgeFullTest(edge)) {
        dead = FALSE;
    }
    return dead;
}

static inline s32 TriStripDeadEnd(TriStripEdge *edge) {
    s32 dead = TRUE;
    if (!TriStripEdgeFull(edge)) {
        dead = FALSE;
    }
    return dead;
}

/* Walks from an edge across free triangles, adding one vertex per triangle to the strip, and
 * returns the number of triangles taken. A trial (below 4) marks them in testUsed only. When the
 * walk would end, it turns onto the triangle's third edge if that leads on (adding a swap vertex
 * when the strip's parity needs one). */
u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
    u32 count = 0;
    TriStripEdge *alternate = NULL;
    while (edge != NULL) {
        TriStripNode *node = NULL;
        s32 index = -1;
        TriStripEdge *previous;
        TriStripEdge *nextEdge;
        u16 vertex;
        s32 dead;
        s32 usable;
        if (trial < 4) {
            if (TRISTRIPFREE(edge->node[0], testUsed)) {
                node = edge->node[0];
            } else if (TRISTRIPFREE(edge->node[1], testUsed)) {
                node = edge->node[1];
            }
        } else {
            if (TRISTRIPFREE(edge->node[0], used)) {
                node = edge->node[0];
            } else if (TRISTRIPFREE(edge->node[1], used)) {
                node = edge->node[1];
            }
        }
        if (node == NULL) {
            return count;
        }
        count++;
        fn_8045D20C((u32 *)node, (u32 **)buckets, trial);
        if (edge == node->edges[0]) {
            index = 0;
        } else if (edge == node->edges[1]) {
            index = 1;
        } else if (edge == node->edges[2]) {
            index = 2;
        }
        nextEdge = node->edges[(index + 1) % 3];
        if (nextEdge->node[0] == node) {
            vertex = nextEdge->vertIndex[1];
        } else {
            vertex = nextEdge->vertIndex[0];
        }
        previous = edge;
        edge = TriStripNodeEdge(node, strip->indices[strip->numIndices - 1], vertex);
        if (trial < 4) {
            dead = TriStripDeadEndTest(edge);
        } else {
            dead = TriStripDeadEnd(edge);
        }
        if (dead) {
            if (node->edges[0] != previous && node->edges[0] != edge) {
                alternate = node->edges[0];
            } else if (node->edges[1] != previous && node->edges[1] != edge) {
                alternate = node->edges[1];
            } else if (node->edges[2] != previous && node->edges[2] != edge) {
                alternate = node->edges[2];
            }
            usable = trial < 4 ? TriStripEdgeOpenTest(alternate) : TriStripEdgeOpen(alternate);
            if (usable) {
                if (strip->numIndices & 1) {
                    strip->indices[strip->numIndices] = vertex;
                    edge = NULL;
                    strip->numIndices++;
                } else {
                    strip->indices[strip->numIndices] = strip->indices[strip->numIndices - 2];
                    edge = alternate;
                    strip->numIndices++;
                    strip->indices[strip->numIndices] = vertex;
                    strip->numIndices++;
                }
            } else {
                strip->indices[strip->numIndices] = vertex;
                edge = NULL;
                strip->numIndices++;
            }
        } else {
            strip->indices[strip->numIndices] = vertex;
            strip->numIndices++;
        }
    }
    return count;
}

/* Builds the strips of one material's triangles into *strips: each round takes a triangle with
 * no neighbours as a strip of its own, or starts from one with the fewest neighbours and grows
 * the strip both ways; mode tries the three start edges first and keeps the longest. */
u32 fn_8045D898(RpBuildMeshTriangle *triangles, u32 numTriangles, TriStripList **strips, s32 mode) {
    u32 s;
    TriStripList *forward;
    TriStripList *backward;
    u32 numUsed = 0;
    u32 saved;
    TriStripNode **nodes;
    TriStripEdge *forwardEdge = NULL;
    TriStripEdge *backwardEdge = NULL;
    u32 best;
    s32 trial;
    u32 bestCount;
    TriStripNode *buckets[4];
    RwFreeList *freeLists[2];
    TriStripEdge *edgeHead;
    u32 i;
    u32 k;
    u32 start;
    RpBuildMeshTriangle *triangle;
    s32 more;
    edgeHead = NULL;
    buckets[0] = NULL;
    buckets[1] = NULL;
    buckets[2] = NULL;
    buckets[3] = NULL;
    freeLists[0] = NULL;
    freeLists[1] = NULL;
    nodes = (TriStripNode **)fn_8045CED8(numTriangles, (u32 *)freeLists, (u32 **)&edgeHead, (u8 *)triangles);
    for (i = 0; i < numTriangles; i++) {
        nodes[i]->next = buckets[nodes[i]->numNeighbours];
        if (nodes[i]->next != NULL) {
            nodes[i]->next->prev = nodes[i];
        }
        buckets[nodes[i]->numNeighbours] = nodes[i];
        nodes[i]->prev = NULL;
    }
    forward = RwFreeListAlloc(TRISTRIPFREELIST, 0x00010502);
    forward->size = numTriangles * 2 + 2;
    forward->numIndices = 0;
    forward->indices = RwMalloc(forward->size * sizeof(u32), 0x00010502);
    backward = RwFreeListAlloc(TRISTRIPFREELIST, 0x00010502);
    backward->size = numTriangles * 2 + 2;
    backward->numIndices = 0;
    backward->indices = RwMalloc(backward->size * sizeof(u32), 0x00010502);
    while (numUsed < numTriangles) {
        bestCount = 0;
        trial = mode ? 0 : 3;
        if (buckets[0] != NULL) {
            u32 index = buckets[0]->index;
            TriStripList *mesh = RwFreeListAlloc(TRISTRIPFREELIST, 0x00030502);
            mesh->next = *strips;
            *strips = mesh;
            mesh->size = 3;
            mesh->numIndices = 3;
            mesh->indices = RwMalloc(3 * sizeof(u32), 0x00030502);
            mesh->indices[0] = triangles[index].vertIndex[0];
            mesh->indices[1] = triangles[index].vertIndex[1];
            mesh->indices[2] = triangles[index].vertIndex[2];
            buckets[0]->used = TRUE;
            buckets[0]->testUsed = TRUE;
            buckets[0] = buckets[0]->next;
            if (buckets[0] != NULL) {
                buckets[0]->prev = NULL;
            }
            numUsed++;
        } else {
            for (k = 1; buckets[k] == NULL; k++) {
            }
            if (TRISTRIPNUMFREE(buckets[k]->edges[2], used) >= 2 &&
                TRISTRIPNUMFREE(buckets[k]->edges[1], used) >= 2) {
                start = 1;
            } else if (TRISTRIPNUMFREE(buckets[k]->edges[0], used) >= 2 &&
                       TRISTRIPNUMFREE(buckets[k]->edges[2], used) >= 2) {
                start = 2;
            } else if (TRISTRIPNUMFREE(buckets[k]->edges[1], used) >= 2 &&
                       TRISTRIPNUMFREE(buckets[k]->edges[0], used) >= 2) {
                start = 0;
            } else if (TRISTRIPNUMFREE(buckets[k]->edges[0], used) >
                       TRISTRIPNUMFREE(buckets[k]->edges[1], used)) {
                if (TRISTRIPNUMFREE(buckets[k]->edges[0], used) >
                    TRISTRIPNUMFREE(buckets[k]->edges[2], used)) {
                    start = 2;
                } else {
                    start = 1;
                }
            } else {
                if (TRISTRIPNUMFREE(buckets[k]->edges[1], used) >
                    TRISTRIPNUMFREE(buckets[k]->edges[2], used)) {
                    start = 0;
                } else {
                    start = 1;
                }
            }
            saved = numUsed;
            best = start;
            for (;;) {
                for (i = 0; i < numTriangles; i++) {
                    nodes[i]->testUsed = nodes[i]->used;
                }
                switch (trial++) {
                case 0:
                    s = start % 3;
                    break;
                case 1:
                    s = (start + 1) % 3;
                    break;
                case 2:
                    s = (start + 2) % 3;
                    break;
                default:
                    s = best;
                    break;
                }
                switch (s) {
                case 0:
                    forwardEdge = buckets[k]->edges[1];
                    backwardEdge = buckets[k]->edges[0];
                    break;
                case 1:
                    forwardEdge = buckets[k]->edges[2];
                    backwardEdge = buckets[k]->edges[1];
                    break;
                case 2:
                    forwardEdge = buckets[k]->edges[0];
                    backwardEdge = buckets[k]->edges[2];
                    break;
                }
                triangle = &triangles[buckets[k]->index];
                forward->indices[0] = triangle->vertIndex[s % 3];
                forward->indices[1] = triangle->vertIndex[(s + 1) % 3];
                forward->indices[2] = triangle->vertIndex[(s + 2) % 3];
                forward->numIndices = 3;
                fn_8045D20C((u32 *)buckets[k], (u32 **)buckets, trial);
                numUsed = saved;
                numUsed++;
                numUsed += fn_8045D3A8(forward, forwardEdge, buckets, triangles, trial);
                if (trial < 4) {
                    more = TRISTRIPNUMFREE(backwardEdge, testUsed) > 0;
                } else {
                    more = TRISTRIPNUMFREE(backwardEdge, used) > 0;
                }
                if (more) {
                    backward->indices[0] = forward->indices[1];
                    backward->indices[1] = forward->indices[0];
                    backward->numIndices = 2;
                    numUsed += fn_8045D3A8(backward, backwardEdge, buckets, triangles, trial);
                    if (backward->numIndices & 1) {
                        backward->indices[backward->numIndices] = backward->indices[backward->numIndices - 2];
                        backward->numIndices++;
                    }
                    if (numUsed > bestCount) {
                        bestCount = numUsed;
                        best = s;
                    }
                    if (trial < 4) {
                        continue;
                    }
                    {
                        TriStripList *mesh = RwFreeListAlloc(TRISTRIPFREELIST, 0x00030502);
                        mesh->next = *strips;
                        *strips = mesh;
                        mesh->size = forward->numIndices + backward->numIndices - 2;
                        mesh->numIndices = 0;
                        mesh->indices = RwMalloc(mesh->size * sizeof(u32), 0x00030502);
                        while (backward->numIndices > 2) {
                            mesh->indices[mesh->numIndices] = backward->indices[backward->numIndices - 1];
                            mesh->numIndices++;
                            backward->numIndices--;
                        }
                        memcpy(&mesh->indices[mesh->numIndices], forward->indices,
                               forward->numIndices * sizeof(u32));
                        mesh->numIndices = mesh->size;
                    }
                    break;
                } else {
                    if (numUsed > bestCount) {
                        bestCount = numUsed;
                        best = s;
                    }
                    if (trial < 4) {
                        continue;
                    }
                    {
                        TriStripList *mesh = RwFreeListAlloc(TRISTRIPFREELIST, 0x00030502);
                        mesh->next = *strips;
                        *strips = mesh;
                        mesh->size = forward->numIndices;
                        mesh->numIndices = forward->numIndices;
                        mesh->indices = RwMalloc(forward->numIndices * sizeof(u32), 0x00030502);
                        memcpy(mesh->indices, forward->indices, forward->numIndices * sizeof(u32));
                    }
                    break;
                }
            }
        }
    }
    RwFree(backward->indices);
    backward->indices = NULL;
    RwFreeListFree(TRISTRIPFREELIST, backward);
    RwFree(forward->indices);
    forward->indices = NULL;
    RwFreeListFree(TRISTRIPFREELIST, forward);
    {
        TriStripEdge *edge = edgeHead;
        while (edge != NULL) {
            TriStripEdge *next = edge->next;
            RwFreeListFree(freeLists[1], edge);
            edge = next;
        }
    }
    fn_8047FCDC(freeLists[1]);
    freeLists[1] = NULL;
    {
        TriStripNode **node = nodes;
        for (i = 0; i < numTriangles; i++) {
            RwFreeListFree(freeLists[0], *node);
            *node++ = NULL;
        }
    }
    fn_8047FCDC(freeLists[0]);
    freeLists[0] = NULL;
    RwFree(nodes);
    return TRUE;
}

/* Joins the strips into one, repeating vertices between them (and keeping the winding when
 * asked): a strip that starts with the last vertex first, then one that starts with the one
 * before it, else the first one left. */
u32 fn_8045E51C(TriStripList **strips, s32 keepWinding) {
    TriStripList *joined;
    TriStripList *strip;
    TriStripList *rest;
    u32 i;
    if (*strips == NULL) {
        return FALSE;
    }
    joined = RwFreeListAlloc(TRISTRIPFREELIST, 0x00030502);
    joined->numIndices = 0;
    joined->size = 0;
    for (rest = *strips; rest != NULL; rest = rest->next) {
        joined->size += rest->numIndices + 6;
    }
    joined->indices = RwMalloc(joined->size * sizeof(u32), 0x00030502);
    strip = *strips;
    for (i = 0; i < strip->numIndices; i++) {
        joined->indices[joined->numIndices] = strip->indices[i];
        joined->numIndices++;
    }
    RwFree(strip->indices);
    strip->indices = NULL;
    {
        TriStripList *next = strip->next;
        RwFreeListFree(TRISTRIPFREELIST, strip);
        rest = next;
    }
    while (rest != NULL) {
        for (strip = rest; strip != NULL; strip = strip->next) {
            if (strip->indices[0] == joined->indices[joined->numIndices - 1]) {
                if ((joined->numIndices & 1) && keepWinding) {
                    joined->indices[joined->numIndices] = strip->indices[0];
                    joined->numIndices++;
                }
                break;
            }
        }
        if (strip == NULL) {
            for (strip = rest; strip != NULL; strip = strip->next) {
                if (strip->indices[0] == joined->indices[joined->numIndices - 2]) {
                    if (!(joined->numIndices & 1) && keepWinding) {
                        joined->indices[joined->numIndices] = strip->indices[0];
                        joined->indices[joined->numIndices + 1] = strip->indices[0];
                        joined->numIndices += 2;
                    } else {
                        joined->indices[joined->numIndices] = strip->indices[0];
                        joined->numIndices++;
                    }
                    break;
                }
            }
        }
        if (strip == NULL) {
            strip = rest;
            if (!(joined->numIndices & 1) || !keepWinding) {
                joined->indices[joined->numIndices] = joined->indices[joined->numIndices - 1];
                joined->indices[joined->numIndices + 1] = rest->indices[0];
                joined->numIndices += 2;
            } else {
                joined->indices[joined->numIndices] = joined->indices[joined->numIndices - 1];
                joined->indices[joined->numIndices + 1] = rest->indices[0];
                joined->indices[joined->numIndices + 2] = rest->indices[0];
                joined->numIndices += 3;
            }
        }
        {
            u32 j;
            for (j = 0; j < strip->numIndices; j++) {
                joined->indices[joined->numIndices] = strip->indices[j];
                joined->numIndices++;
            }
        }
        RwFree(strip->indices);
        strip->indices = NULL;
        if (rest == strip) {
            rest = rest->next;
            RwFreeListFree(TRISTRIPFREELIST, strip);
        } else {
            TriStripList *before = rest;
            while (before->next != strip) {
                before = before->next;
            }
            before->next = strip->next;
            RwFreeListFree(TRISTRIPFREELIST, strip);
        }
    }
    *strips = joined;
    joined->next = NULL;
    return TRUE;
}

/* The strip builder: sorts the triangles by material, strips each material's triangles, joins
 * them and copies the strips into a new mesh header, one mesh per strip. */
RpMeshHeader *fn_8045E904(RpBuildMesh *buildMesh, s32 mode, s32 keepWinding) {
    RpBuildMeshTriangle **sorted;
    u16 numMeshes = 0;
    RpMeshHeader *header;
    RpMesh **meshes;
    TriStripGroup *groups;
    u32 i;
    u32 numGroups;
    RpMesh *mesh;
    RpBuildMeshTriangle **next;
    RpBuildMeshTriangle *copy;
    u32 numMaterials;
    TriStripList *stripHead;
    TriStripList *strip;
    u32 j;
    RpMaterial *material;
    sorted = RwMalloc(buildMesh->numTriangles * sizeof(RpBuildMeshTriangle *), 0x00010502);
    if (sorted == NULL) {
        return NULL;
    }
    for (i = 0; i < buildMesh->numTriangles; i++) {
        sorted[i] = &buildMesh->meshTriangles[i];
    }
    fn_803AB44C(sorted, buildMesh->numTriangles, sizeof(RpBuildMeshTriangle *),
                (s32 (*)(const void *, const void *))fn_8045CA38);
    numMaterials = 1;
    if (buildMesh->numTriangles >= 2) {
        material = sorted[0]->material;
        for (i = 1; i < buildMesh->numTriangles; i++) {
            if (sorted[i]->material != material) {
                material = sorted[i]->material;
                numMaterials++;
            }
        }
    }
    meshes = RwMalloc(numMaterials * sizeof(RpMesh *), 0x01010502);
    groups = RwMalloc(numMaterials * sizeof(TriStripGroup), 0x00010502);
    groups[0].material = sorted[0]->material;
    groups[0].numTriangles = 0;
    groups[0].unused = 0;
    numGroups = 1;
    if (buildMesh->numTriangles >= 2) {
        for (i = 0; i < buildMesh->numTriangles - 1; i++) {
            if (sorted[i]->material != sorted[i + 1]->material) {
                groups[numGroups].material = sorted[i + 1]->material;
                groups[numGroups].numTriangles = i + 1;
                groups[numGroups].unused = 0;
                groups[numGroups - 1].numTriangles = i + 1 - groups[numGroups - 1].numTriangles;
                numGroups++;
            }
        }
    }
    groups[numGroups - 1].numTriangles = buildMesh->numTriangles - groups[numGroups - 1].numTriangles;
    TRISTRIPFREELIST = fn_8047FBD8(sizeof(TriStripList), buildMesh->numTriangles / 10 + 5, 4, 0x00010502);
    next = sorted;
    stripHead = NULL;
    for (i = 0; i < numGroups; i++) {
        copy = RwMalloc(groups[i].numTriangles * sizeof(RpBuildMeshTriangle), 0x00010502);
        for (j = 0; j < groups[i].numTriangles; j++) {
            copy[j] = **next;
            next++;
        }
        fn_8045D898(copy, groups[i].numTriangles, &stripHead, mode);
        fn_8045E51C(&stripHead, keepWinding);
        for (strip = stripHead; strip != NULL; strip = strip->next) {
            RpMesh *mesh = RwMalloc(strip->numIndices * sizeof(u16) + sizeof(RpMesh), 0x00010502);
            mesh->material = groups[i].material;
            mesh->numIndices = strip->numIndices;
            mesh->indices = (u16 *)(mesh + 1);
            for (j = 0; j < mesh->numIndices; j++) {
                mesh->indices[j] = strip->indices[j];
            }
            meshes[numMeshes++] = mesh;
        }
        while (stripHead != NULL) {
            strip = stripHead;
            stripHead = strip->next;
            RwFree(strip->indices);
            strip->indices = NULL;
            RwFreeListFree(TRISTRIPFREELIST, strip);
        }
        RwFree(copy);
    }
    fn_8047FCDC(TRISTRIPFREELIST);
    TRISTRIPFREELIST = NULL;
    {
        u16 *indices;
        u32 totalIndices;
        u32 size;
        size = sizeof(RpMeshHeader);
        totalIndices = 0;
    for (i = 0; i < numMeshes; i++) {
        size += meshes[i]->numIndices * sizeof(u16) + sizeof(RpMesh);
        totalIndices += meshes[i]->numIndices;
    }
    header = (RpMeshHeader *)fn_8045BF30(size);
    header->flags = 1;
    header->numMeshes = numMeshes;
    mesh = (RpMesh *)(header + 1);
    header->serialNum = RWPLUGINGLOBAL(rpMeshGlobals, lbl_805F14F0).nextSerialNum;
    indices = (u16 *)(mesh + numMeshes);
    header->firstMeshOffset = 0;
    header->totalIndicesInMesh = totalIndices;
    RWPLUGINGLOBAL(rpMeshGlobals, lbl_805F14F0).nextSerialNum++;
    for (i = 0; i < numMeshes; i++) {
        mesh->indices = indices;
        mesh->numIndices = meshes[i]->numIndices;
        mesh->material = meshes[i]->material;
        memcpy(indices, meshes[i]->indices, meshes[i]->numIndices * sizeof(u16));
        indices += mesh->numIndices;
        mesh++;
        RwFree(meshes[i]);
        meshes[i] = NULL;
    }
    RwFree(sorted);
    RwFree(meshes);
    RwFree(groups);
    return header;
    }
}

void fn_8045EF3C(u32 first) {
    fn_8045E904((RpBuildMesh *)first, 0, 1);
}

/* RpBuildMeshGenerateTriList: one mesh per material, three indices per triangle. */
u32 *fn_8045EF64(u32 *object, u32 data) {
    RpBuildMesh *buildMesh = (RpBuildMesh *)object;
    RpBuildMeshTriangle **sorted;
    RpBuildMeshTriangle **triangle;
    u32 i;
    sorted = RwMalloc(buildMesh->numTriangles * sizeof(RpBuildMeshTriangle *), 0x00010502);
    if (sorted != NULL) {
        s32 numMeshes;
        u32 size;
        RpMeshHeader *header;
        triangle = sorted;
        for (i = 0; i < buildMesh->numTriangles; i++) {
            *triangle++ = &buildMesh->meshTriangles[i];
        }
        fn_803AB44C(sorted, buildMesh->numTriangles, sizeof(RpBuildMeshTriangle *),
                    (s32 (*)(const void *, const void *))fn_8045CA38);
        numMeshes = 1;
        if (buildMesh->numTriangles >= 2) {
            RpMaterial *material = sorted[0]->material;
            for (i = 1; i < buildMesh->numTriangles; i++) {
                if (sorted[i]->material != material) {
                    material = sorted[i]->material;
                    numMeshes++;
                }
            }
        }
        size = sizeof(RpMeshHeader) + numMeshes * sizeof(RpMesh) + buildMesh->numTriangles * 3 * sizeof(u16);
        header = (RpMeshHeader *)fn_8045BF30(size);
        if (header == NULL) {
            RwFree(sorted);
            RWERROR((E_RW_NOMEM, size));
            return NULL;
        }
        {
            RpMesh *mesh;
            u16 *indices;
            header->flags = 0;
            header->numMeshes = 1;
            mesh = (RpMesh *)(header + 1);
            indices = (u16 *)(mesh + numMeshes);
            header->serialNum = RWPLUGINGLOBAL(rpMeshGlobals, lbl_805F14F0).nextSerialNum;
            header->firstMeshOffset = 0;
            header->totalIndicesInMesh = buildMesh->numTriangles * 3;
            RWPLUGINGLOBAL(rpMeshGlobals, lbl_805F14F0).nextSerialNum++;
            mesh->numIndices = 0;
            mesh->material = sorted[0]->material;
            i = 0;
            triangle = sorted;
            mesh->indices = indices;
            do {
                if ((*triangle)->material != mesh->material) {
                    mesh[1].numIndices = 0;
                    mesh[1].material = (*triangle)->material;
                    (++mesh)->indices = indices;
                    header->numMeshes++;
                }
                indices[0] = (*triangle)->vertIndex[0];
                indices[1] = (*triangle)->vertIndex[1];
                indices[2] = (*triangle)->vertIndex[2];
                triangle++;
                indices += 3;
                mesh->numIndices += 3;
            } while (++i < buildMesh->numTriangles);
        }
        fn_8045C4E4((u32 *)header, (u32 (*)(u8 *, u32 *, u32))fn_8045CBD4, 0);
        RwFree(sorted);
        return (u32 *)header;
    }
    RWERROR((E_RW_NOMEM, buildMesh->numTriangles * sizeof(RpBuildMeshTriangle *)));
    return NULL;
}

u32 fn_8045F2C8(u32 argument);
u32 fn_804566D0(u32 *node);
s32 fn_804856C8(u32, u32);

u32 *fn_8045F1FC(u32 *object, u32 mode) {
    if (object != NULL) {
        u32 *result;
        u32 *(*callback)(u32 *, u32);
        {
        u32 argument;
        if (object[1] == 0) {
            fn_8045C26C(object);
            return (u32 *)lbl_8056D868;
        }
        if ((mode & 1) != 0) {
            callback = (u32 *(*)(u32 *, u32))lbl_8056D868[4];
            argument = lbl_8056D868[5];
        } else {
            callback = fn_8045EF64;
            argument = 0;
        }
        result = callback(object, argument);
        if (result != NULL) {
            fn_8045C26C(object);
            return result;
        }
    }}
    return NULL;
}

