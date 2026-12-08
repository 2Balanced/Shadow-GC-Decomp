/* RenderWare world plugin, GameCube: writing triangle lists and strips into display lists,
 * 0x8046DA24..0x8046EE8C. fn_8046DA24 writes one attribute's indices into the strips that the
 * strip counter fn_8046D8C8 (RpWorldGameCubeStripCount.c) counts, fn_8046E3E0 their primitive
 * headers, and fn_8046E594 writes a whole display list. Names are inferred from behaviour.
 *
 * Source file: fn_8046E594's jump table (.data 0x8056DB50..0x8056DBA8, padded to 8 bytes after
 * 0x8056DBA4) and its own int-to-float double (.sdata2 0x805FB210): the file after it pools a
 * second copy (0x805FB218), so the two are separate files. The strip helpers have no data;
 * fn_8046DA24 and fn_8046E3E0 serve only fn_8046E594 and stand with it. The strip counter before
 * them is not part of this file: the compiler temporaries before the jump table leave no room for
 * it (wave 58, below). Old units Game/RwCpp33 (end) and RwCpp34 (first function).
 *
 * Built as C with CodeWarrior GC 1.3.2, -O4,p, no stmw/lmw (cflags_rw_132). Every function and
 * section matches; the unit is Matching (wave 58). The GX command byte is passed as a 32-bit value
 * all the way down (retail truncates it only at the store).
 * Wave 43: `#pragma opt_common_subs off` around fn_8046E3E0 takes it from 58 to 46 rows (not
 * kept) (probes/RenderWare_W43_pragmas.py, RenderWare_RpWorldGameCubeDisplayList_W43.py).
 * Wave 53 (R5): fn_8046E3E0 matches (EMIT_STRIP steps the strip count before the run's reset).
 * fn_8046E594: TEX4..TEX7's scale is `(1 << (vat >> n)) & 0x1F` like TEX1..TEX3 (retail's srwi,
 * slw, clrlwi) and the normal's `count = 1` is set before the index copy (retail keeps it across
 * the call in r18, hence _savegpr_18).
 * Wave 56 (R5, schedtrace): TEX0's scale goes through the inline rwToF32 (see there).
 * Wave 57 (R2): fn_8046E594 matches.  TEX1..TEX3 and TEX5..TEX7 compute the format into a
 * variable before the call (assigned in six blocks it is not propagated, so the vat word outlives
 * the format and takes r4 as in retail; `#pragma opt_propagation off` showed it), TEX0 keeps its
 * format in place and its scale through rwToF32, the others cast; `vtxOffset` is declared before
 * `attr` and set after it (probes/RenderWare_RpWorldGameCubeDisplayList_W57R2a.py).  The .data gap
 * (-4) is padding.
 * Wave 58 (R2): fn_8046DA24 matches (420 rows -> 0; probes/RenderWare_RpWorldGameCubeDisplayList_
 * W58R2a.py .. W58R2o.py).  Retail's unrolled copy loops keep one register per copy, a chain of
 * adds: the destination steps through a cast (`dst = (u8 *)dst + vertexSize` on a `void *`), so
 * each unrolled copy of the step is a lifetime of its own (a `u8 *` stepped with `+=` stays one
 * register).  The registers then follow from four details: the destination is an inline's
 * parameter or a local, never the function's own `out`; each copy loop has a counter of its own
 * (one counter for both loops makes the second a later lifetime, coloured first); the copy takes
 * its source before its destination (an inline's arguments are evaluated right to left); and the
 * destination is written `out + numStrips * 3 + numVertices * vertexSize`.  The path without
 * `split` writes its two loops itself, on `i`: through the inline, its `k = 0` is merged with the
 * strip count's zero and the colouring changes.
 * The unit's compiler temporaries: the ten unrolled loops make 70 lifetimes, one @N number each
 * (`#pragma opt_lifetimes off` on fn_8046DA24 alone: 72 fewer), so with the strip counter in front
 * the jump table was @636 against retail's @566.  The strip counter alone costs 53 numbers (its
 * body emptied: @583) and no spelling of the three functions here with retail's code saves 70, so
 * retail's file starts at fn_8046DA24 (@579 without it).  The other 13 are spelling, measured with
 * identical code: every loop is a `while` (7, one each; a `for` costs one more), the copy's
 * second test comes after an early return (5) and rwToF32 returns the conversion directly (1).
 * (Early returns in the split paths would give one each instead of loops; the uniform form is
 * kept.)  The jump table and the double are @566/@568 as in symbols.txt.
 */
#include <dolphin/types.h>
#include "Game/rw/r4.h"

void fn_8046DA24(u16 *stripIndices, u16 *attrIndices, u32 numIndices, s32 split, u32 vertexSize,
                u32 indexType, s32 swap, u8 *out);
void fn_8046E3E0(u16 *indices, u32 numIndices, s32 split, u32 vertexSize, u32 command, s32 swap,
                 u8 *out);

/* Copies n attribute indices from `src` into the vertices of one strip in the display list, one
 * every vertexSize bytes from `dst`: one byte each for GX_INDEX8 (2), two for GX_INDEX16 (3).
 * The destination steps through a cast, so that each unrolled copy of the step is a value of its
 * own (retail's chain of adds); each loop has a counter of its own (see the file comment). */
static inline void rwCopyStrip(u16 *src, void *dst, u32 n, u32 vertexSize, u32 indexType) {
    if (indexType == 2) {
        u32 k;

        k = 0;
        while (k < n) {
            *(u8 *)dst = *src;
            src++;
            dst = (u8 *)dst + vertexSize;
            k++;
        }
        return;
    }
    if (indexType == 3) {
        u32 k;

        k = 0;
        while (k < n) {
            *(u16 *)dst = *src;
            src++;
            dst = (u8 *)dst + vertexSize;
            k++;
        }
    }
}

#define COPY_STRIP() rwCopyStrip(&attrIndices[i - run], out + numStrips * 3 + numVertices * vertexSize, run + 2, vertexSize, indexType)
/* Copies the strip that ends before triangle i and starts the next one. */
#define EMIT_COPY()             \
    do {                        \
        COPY_STRIP();           \
        numVertices += run + 2; \
        numStrips++;            \
        run = 0;                \
    } while (0)

/* Writes one attribute's indices into the vertices of the strips fn_8046D8C8 counts (cut at the
 * degenerate triangles of stripIndices), or of the one primitive without `split`; `out` is the
 * attribute's place in the first vertex after the first strip header. */
void fn_8046DA24(u16 *stripIndices, u16 *attrIndices, u32 numIndices, s32 split, u32 vertexSize,
                 u32 indexType, s32 swap, u8 *out) {
    u32 numStrips = 0;
    u32 numVertices = 0;
    u32 run = 0;
    u32 i;

    if (split) {
        i = 0;
        while (i < numIndices - 2) {
            if (stripIndices[0] != stripIndices[1] && stripIndices[0] != stripIndices[2] &&
                stripIndices[1] != stripIndices[2]) {
                if (run == 0 && (i & 1) && swap) {
                    run = 2;
                } else {
                    run++;
                }
            } else if (run != 0) {
                if (swap && i < numIndices - 3) {
                    if (stripIndices[1] != stripIndices[2] && stripIndices[1] != stripIndices[3] &&
                        stripIndices[2] != stripIndices[3]) {
                        if (((i + 1) & 1) == 0) {
                            EMIT_COPY();
                        } else {
                            run++;
                        }
                    } else {
                        EMIT_COPY();
                    }
                } else {
                    EMIT_COPY();
                }
            }
            stripIndices++;
            i++;
        }
        if (run != 0) {
            COPY_STRIP();
        }
    } else {
        void *dst = out;

        if (indexType == 2) {
            i = 0;
            while (i < numIndices) {
                *(u8 *)dst = *attrIndices;
                attrIndices++;
                dst = (u8 *)dst + vertexSize;
                i++;
            }
        } else if (indexType == 3) {
            i = 0;
            while (i < numIndices) {
                *(u16 *)dst = *attrIndices;
                attrIndices++;
                dst = (u8 *)dst + vertexSize;
                i++;
            }
        }
    }
}

#define WRITE_STRIP()                                              \
    do {                                                           \
        u8 *head = out + numStrips * 3 + numVertices * vertexSize;  \
        head[0] = command;                                         \
        *(u16 *)(head + 1) = run + 2;                              \
    } while (0)
#define EMIT_STRIP()            \
    do {                        \
        WRITE_STRIP();          \
        numVertices += run + 2; \
        numStrips++;            \
        run = 0;                \
    } while (0)

/* Writes the primitive headers (GX command byte and 16-bit vertex count) of the strips
 * fn_8046D8C8 counts into the display list at `out`, leaving `vertexSize` bytes for each
 * vertex after them. Without `split` the whole list is one primitive.
 * Wave 52: the indices read by position, the counter declared between the strip and vertex
 * counts (autowant) and the header address summed left to right give retail's registers; left
 * was the order of `numStrips++` and the vertex count's `+ 2`.
 * Wave 53 (R5): matches with the strip count stepped between the vertex count and the run's reset
 * (probes/RenderWare_RpWorldGameCubeDisplayList_W53R5c.py, n_rb). */
void fn_8046E3E0(u16 *indices, u32 numIndices, s32 split, u32 vertexSize, u32 command, s32 swap,
                 u8 *out) {
    u32 numStrips = 0;
    u32 i;
    u32 numVertices = 0;
    u32 run = 0;

    if (split) {
        i = 0;
        while (i < numIndices - 2) {
            if (indices[i] != indices[i + 1] && indices[i] != indices[i + 2] &&
                indices[i + 1] != indices[i + 2]) {
                if (run == 0 && (i & 1) && swap) {
                    run = 2;
                } else {
                    run++;
                }
            } else if (run != 0) {
                if (swap && i < numIndices - 3) {
                    if (indices[i + 1] != indices[i + 2] && indices[i + 1] != indices[i + 3] &&
                        indices[i + 2] != indices[i + 3]) {
                        if (((i + 1) & 1) == 0) {
                            EMIT_STRIP();
                        } else {
                            run++;
                        }
                    } else {
                        EMIT_STRIP();
                    }
                } else {
                    EMIT_STRIP();
                }
            }
            i++;
        }
        if (run != 0) {
            WRITE_STRIP();
        }
    } else {
        out[0] = command;
        *(u16 *)(out + 1) = numIndices;
    }
}

/* Writes the indices of an indexed attribute after the vertices' earlier attributes and
 * steps over them: one byte each for GX_INDEX8, two for GX_INDEX16. */
#define INDEXED_ATTR(type)                                                                     \
    do {                                                                                       \
        fn_8046DA24(indices[GX_VA_POS], indices[attr], numIndices, split, vertexSize, (type),  \
                    swap, dst);                                                                \
        if ((type) == GX_INDEX8) {                                                             \
            vtxOffset += 1;                                                                    \
        } else if ((type) == GX_INDEX16) {                                                     \
            vtxOffset += 2;                                                                    \
        }                                                                                      \
    } while (0)

/* A fixed-point scale 1 << frac as a float (TEX0's).  An inline function: its returned value
 * reaches the float argument through a copy the allocator deletes, which sends the block through
 * the scheduler again after allocation (retail stores 0x43300000 before `li r3,1`).  Returning
 * the result through a local gives the same code and one @N number more (wave 57). */
static inline f32 rwToF32(s32 v) {
    return (f32)v;
}

/* Writes a display list for `numIndices` vertices into `list`: the primitive headers (one list,
 * or one strip per run with `split`), then every attribute of every vertex in descriptor
 * order, as indices or as data converted from the arrays `indices` holds for direct
 * attributes. `offset` is subtracted from direct positions.
 * TEX1..TEX3 and TEX5..TEX7, whose format and scale come from the same word, compute the format
 * into `format` first: a variable assigned in six blocks is not propagated into the call, so the
 * word stays live past the format and retail's registers follow (word r4, format r5).
 */
void fn_8046E594(RwGameCubeVtxDesc *desc, RwGameCubeDisplayList *list, u16 **indices, u32 numIndices,
                 s32 split, u32 vertexSize, s32 swap, u32 command, const RwV3d *offset) {
    u32 vtxOffset;
    u32 attr;
    u32 type;
    u32 format;

    fn_8046E3E0(indices[GX_VA_POS], numIndices, split, vertexSize, command, swap, list->data);
    attr = GX_VA_PNMTXIDX;
    vtxOffset = 3;
    while (attr < GX_VA_TEX7 + 1) {
        u8 *dst = (u8 *)list->data + vtxOffset;

        switch (attr) {
        case GX_VA_PNMTXIDX:
        case GX_VA_TEX0MTXIDX:
        case GX_VA_TEX0MTXIDX + 1:
        case GX_VA_TEX0MTXIDX + 2:
        case GX_VA_TEX0MTXIDX + 3:
        case GX_VA_TEX0MTXIDX + 4:
        case GX_VA_TEX0MTXIDX + 5:
        case GX_VA_TEX0MTXIDX + 6:
        case GX_VA_TEX0MTXIDX + 7:
            if ((1 << attr) & desc->vcdLo) {
                fn_8046DA24(indices[GX_VA_POS], indices[attr], numIndices, split, vertexSize,
                            GX_INDEX8, swap, dst);
                vtxOffset += 1;
            }
            break;
        case GX_VA_POS:
            type = RWGAMECUBE_POS_TYPE(desc);
            if (type == GX_DIRECT) {
                if ((desc->vatA & 1) == 1) {
                    fn_80466B58(dst, (const RwV3d *)indices[attr], (desc->vatA >> 1) & 7, numIndices,
                                vertexSize, offset, (f32)(1 << ((desc->vatA >> 4) & 0x1F)));
                    vtxOffset += fn_8046693C(desc);
                }
            } else if (type != GX_NONE) {
                INDEXED_ATTR(type);
            }
            break;
        case GX_VA_NRM:
            type = RWGAMECUBE_NRM_TYPE(desc);
            if (((desc->vatA >> 9) & 1) == 1) {
                if (type == GX_DIRECT) {
                    vtxOffset += fn_804669A0(desc) * 3;
                } else if (type != GX_NONE) {
                    u32 count;

                    if ((desc->vatA >> 31) == 0) {
                        count = 1;
                        fn_8046DA24(indices[GX_VA_POS], indices[attr], numIndices, split, vertexSize,
                                    type, swap, dst);
                    } else {
                        count = 3;
                    }
                    if (type == GX_INDEX8) {
                        vtxOffset += count;
                    } else if (type == GX_INDEX16) {
                        vtxOffset += count * 2;
                    }
                }
            } else {
                if (type == GX_DIRECT) {
                    fn_80467BC8(dst, (const RwV3d *)indices[attr], (desc->vatA >> 10) & 7, numIndices,
                                vertexSize);
                    vtxOffset += fn_804669A0(desc);
                } else if (type != GX_NONE) {
                    INDEXED_ATTR(type);
                }
            }
            break;
        case GX_VA_CLR0:
        case GX_VA_CLR1:
            type = RWGAMECUBE_CLR_TYPE(desc, attr - GX_VA_CLR0);
            if (type == GX_DIRECT) {
                fn_804699F0(dst, (const RwRGBA *)indices[attr],
                            (desc->vatA >> ((attr - GX_VA_CLR0) * 4 + 14)) & 7, numIndices, vertexSize);
                vtxOffset += fn_804669EC(desc, attr - GX_VA_CLR0);
            } else if (type != GX_NONE) {
                INDEXED_ATTR(type);
            }
            break;
        case GX_VA_TEX0:
            type = RWGAMECUBE_TEX_TYPE(desc, 0);
            if (type == GX_DIRECT) {
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (desc->vatA >> 22) & 7, numIndices, vertexSize,
                            rwToF32(1 << ((desc->vatA >> 25) & 0x1F)));
                vtxOffset += fn_80466A54(desc, 0);
            } else if (type != GX_NONE) {
                INDEXED_ATTR(type);
            }
            break;
        case GX_VA_TEX1:
            type = RWGAMECUBE_TEX_TYPE(desc, 1);
            if (type == GX_DIRECT) {
                format = (desc->vatB >> 1) & 7;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize,
                            (f32)((1 << (desc->vatB >> 4)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 1);
            } else if (type != GX_NONE) {
                INDEXED_ATTR(type);
            }
            break;
        case GX_VA_TEX2:
            type = RWGAMECUBE_TEX_TYPE(desc, 2);
            if (type == GX_DIRECT) {
                format = (desc->vatB >> 10) & 7;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize,
                            (f32)((1 << (desc->vatB >> 13)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 2);
            } else if (type != GX_NONE) {
                INDEXED_ATTR(type);
            }
            break;
        case GX_VA_TEX3:
            type = RWGAMECUBE_TEX_TYPE(desc, 3);
            if (type == GX_DIRECT) {
                format = (desc->vatB >> 19) & 7;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize,
                            (f32)((1 << (desc->vatB >> 22)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 3);
            } else if (type != GX_NONE) {
                INDEXED_ATTR(type);
            }
            break;
        case GX_VA_TEX4:
            type = RWGAMECUBE_TEX_TYPE(desc, 4);
            if (type == GX_DIRECT) {
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], (desc->vatB >> 28) & 7, numIndices, vertexSize,
                            (f32)((1 << desc->vatC) & 0x1F));
                vtxOffset += fn_80466A54(desc, 4);
            } else if (type != GX_NONE) {
                INDEXED_ATTR(type);
            }
            break;
        case GX_VA_TEX5:
            type = RWGAMECUBE_TEX_TYPE(desc, 5);
            if (type == GX_DIRECT) {
                format = (desc->vatC >> 6) & 7;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize,
                            (f32)((1 << (desc->vatC >> 9)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 5);
            } else if (type != GX_NONE) {
                INDEXED_ATTR(type);
            }
            break;
        case GX_VA_TEX6:
            type = RWGAMECUBE_TEX_TYPE(desc, 6);
            if (type == GX_DIRECT) {
                format = (desc->vatC >> 15) & 7;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize,
                            (f32)((1 << (desc->vatC >> 18)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 6);
            } else if (type != GX_NONE) {
                INDEXED_ATTR(type);
            }
            break;
        case GX_VA_TEX7:
            type = RWGAMECUBE_TEX_TYPE(desc, 7);
            if (type == GX_DIRECT) {
                format = (desc->vatC >> 24) & 7;
                fn_8046A270(dst, (const RwTexCoords *)indices[attr], format, numIndices, vertexSize,
                            (f32)((1 << (desc->vatC >> 27)) & 0x1F));
                vtxOffset += fn_80466A54(desc, 7);
            } else if (type != GX_NONE) {
                INDEXED_ATTR(type);
            }
            break;
        }
        attr++;
    }
}
