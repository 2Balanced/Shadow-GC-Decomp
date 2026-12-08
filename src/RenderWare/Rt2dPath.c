/* RenderWare 2D toolkit (rt2d): paths (Rt2dPath*), 0x80474BEC..0x80476ABC: building sub-paths
 * (moveto, lineto, curveto, close), flattening curves into lines, destroy, empty, create, lock
 * and unlock, and the module's close and open.
 *
 * One source file: its constants are one .sdata2 pool (0.0f, 1.0f, 0.5f, 0x805FB268..0x805FB278;
 * the next file repeats 1.0f), the module open uses its own .sdata (the free list's block size
 * and preallocation, 0x805EDE50..0x805EDE58) and .bss (the free list itself, 0x805E26A8, padded to
 * 0x805E26D0), and retail inlines the sub-path free (fn_80474BEC) into the destroy function and
 * a line (a private copy of the lineto fn_80474EA0, see CloseLineto) into the close function.
 * The stream reader and the stroke renderer that follow at 0x80476ABC belong to the next file
 * (Rt2dStroke.c): the stroke's constant starts a new pool, and the path's free list is followed
 * by the link's padding before the brush's.
 *
 * Written from the retail code; the fn_ symbols are kept because game code calls them by address.
 * C, built with cflags_rw_r5 (-O4,p, no stmw/lmw, automatic inlining in definition order); the
 * recursion depths retail inlines are set per function with #pragma inline_depth.
 * Wave 43: scoped optimizer pragmas (probes/RenderWare_W43_pragmas.py, not kept): fn_80475260
 * goes from 22 to 16 rows with opt_dead_assignments or opt_propagation off (its float
 * registers then differ only by declaration-independent swaps, _W43.py), fn_804754F4 from 60
 * to 55 with opt_common_subs off; fn_80476510 does not change.
 * Matching since wave 59: fn_804754F4, the last function left (fn_80476510 matched in wave 57:
 * its count is a later web), with opt_dead_assignments off for that function alone.
 */
#include "Game/rw/r5.h"

void *memcpy(void *dst, const void *src, u32 n);
f32 fn_80482340(f32 x); /* square root */
f32 fn_80482394(f32 x); /* inverse square root */
void *fn_8047FC04(s32 entrySize, s32 entriesPerBlock, s32 alignment, s32 preallocBlocks, void *inPlace,
                  u32 hint);         /* RwFreeListCreateAndPreallocateSpace */
RwBool fn_8047FCDC(void *freeList);  /* RwFreeListDestroy */
f32 fn_80474168(void); /* the squared flatness tolerance in the current coordinate system */

Rt2dPath *fn_80476490(void);           /* Rt2dPathCreate */
Rt2dPath *fn_80476510(Rt2dPath *path); /* Rt2dPathLock */

/* The path free list: paths per block, blocks to preallocate, and the list itself. */
s32 lbl_805EDE50 = 32;
s32 lbl_805EDE54 = 1;
R5FreeList lbl_805E26A8;

/* Frees one sub-path and returns the one after it. */
Rt2dPath *fn_80474BEC(Rt2dPath *path) {
    Rt2dPath *next = path->next;

    if (path->segments != 0) {
        if (path->numSegment == -1) {
            fn_8047DFC8(path->segments);
        } else {
            RWSRCGLOBAL(rwfree)(path->segments);
        }
    }
    path->segments = 0;
    RWSRCGLOBAL(memoryFree)(lbl_805E1950.pathFreeList, path);
    return next;
}

/* Starts a sub-path at (x, y): in the current sub-path if it is empty, else in a new one.
 * Retail inlines the recursion three times; GC/2.7 does that at depth 3, and one level more at
 * its default depth for this (probably shorter) source. */
#pragma inline_depth(3)
Rt2dPath *fn_80474C7C(Rt2dPath *path, f32 x, f32 y) {
    if (fn_8047E03C(path->curr->segments) == 0) {
        Rt2dPathNode *node = (Rt2dPathNode *)fn_8047DDBC(path->curr->segments, 0x30190);

        node->type = 0;
        node->pos.x = x;
        node->pos.y = y;
        node->normal.x = 0.0f;
        node->normal.y = 0.0f;
        node->dist = 0.0f;
    } else {
        path->curr->next = fn_80476490();
        fn_80476510(path->curr->next);
        path->curr = path->curr->next;
        fn_80474C7C(path, x, y);
    }
    return path;
}

#pragma inline_depth(8)

/* Adds a line to (x, y) and gives the corner before it the bisecting normal. */
Rt2dPath *fn_80474EA0(Rt2dPath *path, f32 x, f32 y) {
    s32 count = fn_8047E03C(path->curr->segments);
    Rt2dPathNode *node = (Rt2dPathNode *)fn_8047DDBC(path->curr->segments, 0x30190);
    f32 length;
    f32 dy;
    f32 dx;
    f32 squared;
    f32 inverse;

    node->type = 1;
    node->pos.x = x;
    node->pos.y = y;
    dy = y - node[-1].pos.y;
    dx = node[-1].pos.x - x;
    squared = dy * dy + dx * dx;
    length = fn_80482340(squared);
    inverse = fn_80482394(squared);
    node->normal.x = dy * inverse;
    node->normal.y = dx * inverse;
    node->dist = node[-1].dist + length;
    if (count > 1) {
        f32 sumX;
        f32 sumY;
        f32 scale;

        sumY = node[-1].normal.y + node->normal.y;
        sumX = node[-1].normal.x + node->normal.x;
        scale = 1.0f / (node[-1].normal.x * sumX + node[-1].normal.y * sumY);
        node[-1].normal.x = sumX * scale;
        node[-1].normal.y = sumY * scale;
    } else {
        node[-1].normal = node->normal;
    }
    return path;
}

/* Adds a line to `pos` to a sub-path and gives the corner before it the bisecting normal. */
static inline void SubPathLineto(Rt2dPath *sub, const RwV2d *pos) {
    s32 count = fn_8047E03C(sub->segments);
    Rt2dPathNode *node = (Rt2dPathNode *)fn_8047DDBC(sub->segments, 0x30190);
    f32 length;
    f32 squared;
    f32 dx;
    f32 dy;
    f32 inverse;

    node->type = 1;
    node->pos.x = pos->x;
    node->pos.y = pos->y;
    dy = pos->y - node[-1].pos.y;
    dx = node[-1].pos.x - pos->x;
    squared = dy * dy + dx * dx;
    length = fn_80482340(squared);
    inverse = fn_80482394(squared);
    node->normal.x = dy * inverse;
    node->normal.y = dx * inverse;
    node->dist = node[-1].dist + length;
    if (count > 1) {
        f32 scale;
        f32 sumY;
        f32 sumX;
        f32 px = node[-1].normal.x;
        f32 py = node[-1].normal.y;

        sumY = py + node->normal.y;
        sumX = px + node->normal.x;
        scale = 1.0f / (px * sumX + py * sumY);
        node[-1].normal.x = sumX * scale;
        node[-1].normal.y = sumY * scale;
    } else {
        node[-1].normal = node->normal;
    }
}

/* Adds a cubic curve through (x1, y1) and (x2, y2) to (x3, y3): three curve nodes (the second
 * and third with locals of their own, declared in reverse order of use, which gives retail's
 * f24..f26). */
Rt2dPath *fn_80474FF8(Rt2dPath *path, f32 x1, f32 y1, f32 x2, f32 y2, f32 x3, f32 y3) {
    s32 count = fn_8047E03C(path->curr->segments);
    Rt2dPathNode *node = (Rt2dPathNode *)fn_8047DEA0(path->curr->segments, 3, 0x30190);
    f32 length;
    f32 dy;
    f32 dx;
    f32 squared;
    f32 inverse;

    node[0].type = 2;
    node[0].pos.x = x1;
    node[0].pos.y = y1;
    dy = y1 - node[-1].pos.y;
    dx = node[-1].pos.x - x1;
    squared = dy * dy + dx * dx;
    length = fn_80482340(squared);
    inverse = fn_80482394(squared);
    node[0].normal.x = dy * inverse;
    node[0].normal.y = dx * inverse;
    node[0].dist = node[-1].dist + length;
    if (count > 1) {
        f32 sumX;
        f32 sumY;
        f32 scale;

        sumY = node[-1].normal.y + node[0].normal.y;
        sumX = node[-1].normal.x + node[0].normal.x;
        scale = 1.0f / (node[-1].normal.x * sumX + node[-1].normal.y * sumY);
        node[-1].normal.x = sumX * scale;
        node[-1].normal.y = sumY * scale;
    } else {
        node[-1].normal = node[0].normal;
    }

    {
        f32 inverse;
        f32 squared;
        f32 dy;
        f32 dx;
        f32 length;

        node[1].type = 2;
        node[1].pos.x = x2;
        node[1].pos.y = y2;
        dy = y2 - node[0].pos.y;
        dx = node[0].pos.x - x2;
        squared = dy * dy + dx * dx;
        length = fn_80482340(squared);
        inverse = fn_80482394(squared);
        node[1].normal.x = dy * inverse;
        node[1].normal.y = dx * inverse;
        node[1].dist = node[0].dist + length;
    }
    {
        f32 inverse;
        f32 squared;
        f32 dy;
        f32 dx;
        f32 length;

        node[2].type = 2;
        node[2].pos.x = x3;
        node[2].pos.y = y3;
        dy = y3 - node[1].pos.y;
        dx = node[1].pos.x - x3;
        squared = dy * dy + dx * dx;
        length = fn_80482340(squared);
        inverse = fn_80482394(squared);
        node[2].normal.x = dy * inverse;
        node[2].normal.y = dx * inverse;
        node[2].dist = node[1].dist + length;
    }

    path->curr->flat = 0;
    return path;
}

/* The line the close function adds back to the start: the lineto above as a private inline copy
 * that reads the point through a pointer, keeps no squared-length local and declares dx and dy
 * first. Inlining fn_80474EA0 itself numbers its locals so that the start's y and the squared
 * length trade f30 and f28 (wave 51, alloctrace + colsim: the y needed an index between the
 * squared length and dx, or the squared length one below the start's y). */
static inline Rt2dPath *CloseLineto(Rt2dPath *path, const RwV2d *pos) {
    s32 count = fn_8047E03C(path->curr->segments);
    Rt2dPathNode *node = (Rt2dPathNode *)fn_8047DDBC(path->curr->segments, 0x30190);
    f32 dx;
    f32 dy;
    f32 inverse;
    f32 length;

    node->type = 1;
    node->pos.x = pos->x;
    node->pos.y = pos->y;
    dy = pos->y - node[-1].pos.y;
    dx = node[-1].pos.x - pos->x;
    length = fn_80482340(dy * dy + dx * dx);
    inverse = fn_80482394(dy * dy + dx * dx);
    node->normal.x = dy * inverse;
    node->normal.y = dx * inverse;
    node->dist = node[-1].dist + length;
    if (count > 1) {
        f32 scale;
        f32 sumY;
        f32 sumX;
        f32 px = node[-1].normal.x;
        f32 py = node[-1].normal.y;

        sumY = py + node->normal.y;
        sumX = px + node->normal.x;
        scale = 1.0f / (px * sumX + py * sumY);
        node[-1].normal.x = sumX * scale;
        node[-1].normal.y = sumY * scale;
    } else {
        node[-1].normal = node->normal;
    }
    return path;
}

/* A difference as an inline function's result: it keeps the close test's first difference a value
 * of its own (retail f3) instead of a back-end temporary (wave 51). */
static inline f32 Diff(f32 a, f32 b) {
    return a - b;
}

/* Closes the current sub-path: a line back to its start if it does not end there, and one normal
 * for the shared corner. Matches since wave 51 (CloseLineto and Diff above). */
#pragma auto_inline off
Rt2dPath *fn_80475260(Rt2dPath *path) {
    Rt2dPath *sub = path->curr;
    s32 count = fn_8047E03C(sub->segments);
    Rt2dPathNode *first = (Rt2dPathNode *)fn_8047DFAC(sub->segments);
    Rt2dPathNode *last = (Rt2dPathNode *)fn_8047E0CC(sub->segments, count - 1);
    RwV2d start;
    f32 dx;
    f32 dy;

    start = first->pos;
    dy = Diff(start.y, last->pos.y);
    dx = last->pos.x - start.x;
    if (0.0f != dy || 0.0f != dx) {
        CloseLineto(path, &start);
        first = (Rt2dPathNode *)fn_8047DFAC(sub->segments);
        last = (Rt2dPathNode *)fn_8047E0CC(sub->segments, count);
    }
    {
        f32 sumX;
        f32 sumY;
        f32 scale;

        sumY = first->normal.y + last->normal.y;
        sumX = first->normal.x + last->normal.x;
        scale = 1.0f / (first->normal.x * sumX + first->normal.y * sumY);
        last->normal.x = sumX * scale;
        last->normal.y = sumY * scale;
    }
    first->normal = last->normal;
    sub->closed = 1;
    return path;
}
#pragma auto_inline reset

/* Empties the toolkit's scratch path. */
Rt2dPath *fn_8047548C(void) {
    Rt2dPath *path = lbl_805E1950.scratchPath;

    fn_80475E2C(path->next);
    path->next = 0;
    fn_8047DDB0(path->segments);
    path->closed = 0;
    path->flat = 1;
    path->curr = path;
    return lbl_805E1950.scratchPath;
}

/* Flattens the cubic curve p[0..3] into lines in `sub`: halves it until it lies within the
 * flatness tolerance of its chord, or `depth` halvings have been made.
 * Matches since wave 59 (R3, probes/RenderWare_Rt2dPath_W59R3*.py; waves 51-58 in W51q..W58R3*):
 * - The two lines (depth limit, flat curve) are written out here rather than expanded from an
 *   inline helper, each with its own declaration order (W59R3g..i: 20 of the 120 orders of the
 *   five locals give each line its registers, the flat line's length, dx, dy and squared length
 *   in f31..f28, and the corner block needs py and px declared before the sums).
 * - The chord test's locals in this declaration order give retail's x0 f8, y0 f9, x1 f11, y1 f0
 *   (W59R3d); they are assigned in retail's load order.
 * - The halving sums go through ax and ay again, one variable web per definition, which numbers
 *   them where retail's registers need them (W59R3e). The r1y sum is taken before the r1x
 *   statement: retail's order of the r1 sums and products is the scheduler's first pass on that
 *   source order (W59R3f), not a second pass as wave 57 read it.
 * - opt_dead_assignments off keeps the last sum of ax and of ay (left[2].x's and left[3].y's) a
 *   variable instead of a back-end temporary; without it 10 halving registers differ (23 rows).
 *   opt_propagation off does the same (W59R3j). Not known to be retail's setting: it is kept
 *   because it gives retail's allocation.
 * The 0.5f label is @141 here, @159 before wave 59 and @144 in retail. Measured costs: an inline
 * expansion of the line takes 15 numbers and the line written out 3, an unused inline definition
 * 3 (the line helper 6), this pragma 4 (opt_propagation off 2), each extra definition of a reused
 * variable 1 (W59R3j..r). */
#pragma opt_dead_assignments off
void fn_804754F4(Rt2dPath *sub, const RwV2d *p, s32 depth) {
    RwBool stop = --depth < 0;

    if (stop) {
        s32 count = fn_8047E03C(sub->segments);
        Rt2dPathNode *node = (Rt2dPathNode *)fn_8047DDBC(sub->segments, 0x30190);
        f32 dy;
        f32 dx;
        f32 length;
        f32 squared;
        f32 inverse;

        node->type = 1;
        node->pos.x = p[3].x;
        node->pos.y = p[3].y;
        dy = p[3].y - node[-1].pos.y;
        dx = node[-1].pos.x - p[3].x;
        squared = dy * dy + dx * dx;
        length = fn_80482340(squared);
        inverse = fn_80482394(squared);
        node->normal.x = dy * inverse;
        node->normal.y = dx * inverse;
        node->dist = node[-1].dist + length;
        if (count > 1) {
            f32 scale;
            f32 py = node[-1].normal.y;
            f32 px = node[-1].normal.x;
            f32 sumX;
            f32 sumY;

            sumY = py + node->normal.y;
            sumX = px + node->normal.x;
            scale = 1.0f / (px * sumX + py * sumY);
            node[-1].normal.x = sumX * scale;
            node[-1].normal.y = sumY * scale;
        } else {
            node[-1].normal = node->normal;
        }
    } else {
        f32 bx;
        f32 by;
        f32 ax;
        f32 blen;
        f32 x0;
        f32 y0;
        f32 tolerance;
        f32 x1;
        f32 ay;
        f32 dot;
        RwBool flat;
        f32 y1;

        y0 = p[0].y;
        tolerance = lbl_805E1950.flatDepth;
        y1 = p[1].y;
        x0 = p[0].x;
        x1 = p[1].x;
        bx = p[3].x - x0;
        by = p[3].y - y0;
        blen = bx * bx + by * by;
        ax = x1 - x0;
        ay = y1 - y0;
        dot = ax * bx + ay * by;

        flat = blen * ((ax * ax + ay * ay) - tolerance) < dot * dot;
        if (flat) {
            f32 cx = p[2].x - x0;
            f32 cy = p[2].y - y0;

            dot = cx * bx + cy * by;
            flat = blen * ((cx * cx + cy * cy) - tolerance) < dot * dot;
        }
        if (flat) {
            s32 count = fn_8047E03C(sub->segments);
            Rt2dPathNode *node = (Rt2dPathNode *)fn_8047DDBC(sub->segments, 0x30190);
            f32 length;
            f32 squared;
            f32 dy;
            f32 dx;
            f32 inverse;

            node->type = 1;
            node->pos.x = p[3].x;
            node->pos.y = p[3].y;
            dy = p[3].y - node[-1].pos.y;
            dx = node[-1].pos.x - p[3].x;
            squared = dy * dy + dx * dx;
            length = fn_80482340(squared);
            inverse = fn_80482394(squared);
            node->normal.x = dy * inverse;
            node->normal.y = dx * inverse;
            node->dist = node[-1].dist + length;
            if (count > 1) {
                f32 scale;
                f32 py = node[-1].normal.y;
                f32 px = node[-1].normal.x;
                f32 sumX;
                f32 sumY;

                sumY = py + node->normal.y;
                sumX = px + node->normal.x;
                scale = 1.0f / (px * sumX + py * sumY);
                node[-1].normal.x = sumX * scale;
                node[-1].normal.y = sumY * scale;
            } else {
                node[-1].normal = node->normal;
            }
        } else {
            RwV2d left[4];
            RwV2d right[4];
            RwV2d mid;

            ax = x0 + x1;
            left[1].x = 0.5f * ax;
            ax = x1 + p[2].x;
            mid.x = 0.5f * ax;
            ay = y0 + y1;
            left[1].y = 0.5f * ay;
            ay = y1 + p[2].y;
            mid.y = 0.5f * ay;
            ax = p[3].x + p[2].x;
            right[2].x = 0.5f * ax;
            ay = p[3].y + p[2].y;
            right[2].y = 0.5f * ay;
            ax = left[1].x + mid.x;
            left[2].x = 0.5f * ax;
            ay = left[1].y + mid.y;
            left[2].y = 0.5f * ay;
            ay = right[2].y + mid.y;
            right[1].x = 0.5f * (right[2].x + mid.x);
            right[1].y = 0.5f * ay;
            left[3].x = 0.5f * (left[2].x + right[1].x);
            ay = left[2].y + right[1].y;
            left[3].y = 0.5f * ay;
            left[0] = p[0];
            right[0] = left[3];
            right[3] = p[3];
            fn_804754F4(sub, left, depth);
            fn_804754F4(sub, right, depth);
        }
    }
}
#pragma opt_dead_assignments reset

/* Flattens `src` into `dst`: lines and moves are copied, curves become lines. */
Rt2dPath *fn_804758C8(Rt2dPath *dst, const Rt2dPath *src) {
    s32 count;
    Rt2dPathNode *node;
    s32 i;

    lbl_805E1950.flatDepth = fn_80474168();
    if (src->numSegment == -1) {
        node = (Rt2dPathNode *)fn_8047DFAC(src->segments);
    } else {
        node = (Rt2dPathNode *)src->segments;
    }
    count = src->numSegment;
    if (count == -1) {
        count = fn_8047E03C(src->segments);
    }
    for (i = 0; i < count; i++, node++) {
        if (node->type == 2) {
            RwV2d curve[4];

            curve[0] = node[-1].pos;
            curve[1] = node[0].pos;
            curve[2] = node[1].pos;
            curve[3] = node[2].pos;
            fn_804754F4(dst, curve, lbl_805E1950.field_0x330);
            i += 2;
            node += 2;
        } else if (node->type == 1) {
            SubPathLineto(dst, &node->pos);
        } else {
            *(Rt2dPathNode *)fn_8047DDBC(dst->segments, 0x301A1) = *node;
        }
    }
    if (src->closed) {
        fn_80475260(dst);
    }
    return dst;
}

/* Drops the sub-paths that hold nothing but their starting point. Inlined five times. */
#pragma inline_depth(5)
Rt2dPath *fn_80475B4C(Rt2dPath *path) {
    if (path != 0) {
        path->next = fn_80475B4C(path->next);
        if (fn_8047E03C(path->segments) == 1) {
            path = fn_80474BEC(path);
        }
    }
    return path;
}

#pragma inline_depth(8)

/* Destroys a path and the sub-paths chained to it. Retail inlines the recursion seven times
 * (depth 7; see the note at fn_80474C7C). */
#pragma inline_depth(7)
RwBool fn_80475E2C(Rt2dPath *path) {
    RwBool ok = path != 0;

    if (ok) {
        fn_80475E2C(fn_80474BEC(path));
    }
    return ok;
}

#pragma inline_depth(8)

/* Empties a path: frees its nodes and destroys the sub-paths chained to it. */
void fn_804760C8(Rt2dPath *path) {
    if (path->numSegment == -1) {
        fn_8047DFC8(path->segments);
    } else if (path->segments != 0) {
        RWSRCGLOBAL(rwfree)(path->segments);
    }
    path->segments = 0;
    path->numSegment = 0;
    if (path->next != 0) {
        fn_804760C8(path->next);
        fn_80475E2C(path->next);
        path->next = 0;
    }
}

/* A new, empty, locked path. */
Rt2dPath *fn_80476490(void) {
    Rt2dPath *path = (Rt2dPath *)RWSRCGLOBAL(memoryAlloc)(lbl_805E1950.pathFreeList, 0x301A1);

    if (path != 0) {
        path->segments = 0;
        path->numSegment = 0;
        path->closed = 0;
        path->flat = 1;
        path->next = 0;
        path->curr = path;
        path->inset = 0.0f;
        fn_80476510(path);
    }
    return path;
}

/* Locks a path for editing: every sub-path's node array becomes a growable list. Inlined three
 * times.
 * Matches since wave 57 (see the end; it was 36 rows from retail by the count of
 * probes/RenderWare_Rt2dPath_W42e.py): with the list assigned after its declaration and the
 * count declared before the nodes, the outer level matches; in the first inlined level retail
 * keeps the next sub-path in r28, its list in r29 and its count in r27 (here r27, r28, r29),
 * and in the two after it the count and the nodes trade r27/r28. Wave 42 tried
 * the 120 orders of all five locals at the top (W42f), their block placement (W42g), the node and
 * count reads as conditional expressions or inline helpers (W42d/e) and an early return.
 * Wave 49 (tools/alloctrace.py + colsim.py): each expansion numbers its locals next < list <
 * count < nodes, the first expansion highest. Retail's registers need the first level's count
 * numbered between the second level's nodes and count, and the third level's count above its
 * nodes (colsim --greedy: two renumberings, no single one); no declaration order can do that, so
 * the count is probably not a local of the expansion in retail.
 * Wave 51 (probes/RenderWare_Rt2dPath_W51m.py and W51p.py; the other tables were generated and not
 * kept): the node array and count read through inline helpers (any of six declaration orders,
 * inline depth 3..6) lose instructions; a static inline recursion helper beside the function (both
 * orders of definition, 36 declaration pairs) or the function as a wrapper round one is no better
 * than 36 rows; declaring the count and nodes in the inner block does not move their numbers; the
 * next sub-path in a local (24 orders, three placements) is worse; shapesearch --depth 2 --cross
 * finds nothing.
 * Wave 53 (R3, probes/RenderWare_Rt2dPath_W53R3*.py, autowant): only the relative order of list,
 * count and nodes matters (block or function scope gives the same object); list, nodes, count
 * leaves 6 wrong nodes and colsim then wants the function's own count above its nodes (reverse
 * declaration order) while every expansion wants it below (declaration order), plus the second
 * level's count inside the third level's range: no declaration order serves both. The count as a
 * later web (first assigned in the entry test) gives the same objects.
 * Wave 56 (R3, probes/RenderWare_Rt2dPath_W56R3*.py, colsim): with the declaration order below,
 * the three expansions' counts numbered in the frontend-temporary slot (below every
 * expansion, above the function's list) give every retail register; a count getter inline is
 * not expanded inside the third level (GC/2.7 stops there whatever the inline pragmas), a
 * ternary in place is a back-end temporary (155 rows), and `register`, a nested block or no
 * result variable give 36-48 rows.
 * Wave 57 (R3, probes/RenderWare_Rt2dPath_W57R3.py): matches. The nodes test reads the segment
 * count into `count` too, so the count used for the copy is the variable's second web. Later webs
 * are numbered above the declared locals and below the inline expansions' locals (wave 56 R2),
 * which is the slot colsim asked for, in the function and in each of its three expansions. The
 * count first assigned in the entry test (wave 53) was not such a web: a single-use value there is
 * folded back into the compare. */
#pragma inline_depth(3)
Rt2dPath *fn_80476510(Rt2dPath *path) {
    Rt2dPath *result = path;

    if (path != 0 && path->numSegment != -1) {
        RwSList *list;
        s32 count;
        Rt2dPathNode *nodes;

        list = fn_8047DC90(sizeof(Rt2dPathNode), 0x301A1);
        if (list != 0) {
            /* The segment count is read twice into one variable: once to choose where the nodes
             * are, again for the copy (see the comment above the function). */
            count = path->numSegment;
            if (count == -1) {
                nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
            } else {
                nodes = (Rt2dPathNode *)path->segments;
            }
            count = path->numSegment;
            if (count == -1) {
                count = fn_8047E03C(path->segments);
            }
            if (count != 0) {
                void *copy = fn_8047DEA0(list, count, 0x301A1);

                if (copy != 0) {
                    memcpy(copy, nodes, count * sizeof(Rt2dPathNode));
                }
                RWSRCGLOBAL(rwfree)(nodes);
            }
            path->numSegment = -1;
            path->segments = list;
            fn_80476510(path->next);
        } else {
            result = 0;
        }
    }
    return result;
}

#pragma inline_depth(8)

/* Unlocks a path: every sub-path's list becomes a plain array again. Inlined seven times. */
#pragma inline_depth(7)
Rt2dPath *fn_80476830(Rt2dPath *path) {
    if (path != 0 && path->numSegment == -1) {
        s32 count = fn_8047E03C(path->segments);

        path->segments = (RwSList *)fn_8047E044(path->segments);
        path->numSegment = count;
        fn_80476830(path->next);
    }
    return path;
}

#pragma inline_depth(8)

/* Closes the path module. */
void fn_80476A0C(void) {
    fn_80475E2C(lbl_805E1950.scratchPath);
    fn_8047FCDC(lbl_805E1950.pathFreeList);
    lbl_805E1950.pathFreeList = 0;
}

/* Opens the path module: the free list of paths and the scratch path. */
RwBool fn_80476A58(void) {
    lbl_805E1950.pathFreeList =
        fn_8047FC04(sizeof(Rt2dPath), lbl_805EDE50, 4, lbl_805EDE54, &lbl_805E26A8, 0x401A1);
    lbl_805E1950.scratchPath = fn_80476490();
    fn_80476510(lbl_805E1950.scratchPath);
    return 1;
}
