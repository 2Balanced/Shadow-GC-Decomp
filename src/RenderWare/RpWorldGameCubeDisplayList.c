/* RenderWare world plugin, GameCube: writing triangle lists and strips into display lists,
 * 0x8046D8C8..0x8046EE8C. fn_8046D8C8 counts the strips an index list is cut into at its
 * degenerate triangles, fn_8046DA24 writes their indices, fn_8046E3E0 their primitive headers,
 * and fn_8046E594 writes a whole display list. Names are inferred from behaviour.
 *
 * Source file: fn_8046E594's jump table (.data 0x8056DB50..0x8056DBA8, padded to 8 bytes after
 * 0x8056DBA4) and its own int-to-float double (.sdata2 0x805FB210): the file after it pools a
 * second copy (0x805FB218), so the two are separate files. The strip helpers have no data;
 * fn_8046DA24 and fn_8046E3E0 serve only fn_8046E594 and stand with it. Old units Game/RwCpp33
 * (end) and RwCpp34 (first function).
 *
 * Built as C with CodeWarrior GC 1.3.2, -O4,p, no stmw/lmw (cflags_rw_132). The GX command byte
 * is passed as a 32-bit value all the way down (retail truncates it only at the store).
 * fn_8046D8C8 differs in its first six instructions (retail stores the two zeroes through r9
 * before the counter's li r9,0; 15 orders probed, probes/RenderWare_RpWorldGameCubeDisplayList.py),
 * fn_8046E3E0 in its registers, fn_8046E594 (first draft, 90%) in registers and scheduling;
 * fn_8046DA24 (the strip index writer, written in wave 42 in the shape of fn_8046E3E0) has
 * retail's 623 instructions, unrolled copies included, but GC 1.3.2 gives its counters and the
 * copies' pointers other registers (retail: run r12, vertex count r11, strip count r6 and the
 * copy pointers in r20-r29, a 0x40-byte frame).
 * Wave 43: `#pragma opt_common_subs off` around fn_8046E3E0 takes it from 58 to 46 rows (not
 * kept); no scoped optimizer pragma changes fn_8046D8C8 (probes/RenderWare_W43_pragmas.py,
 * RenderWare_RpWorldGameCubeDisplayList_W43.py: initialisation orders).
 * Wave 53 (R5): fn_8046E3E0 matches (EMIT_STRIP steps the strip count before the run's reset).
 * fn_8046E594: TEX4..TEX7's scale is `(1 << (vat >> n)) & 0x1F` like TEX1..TEX3 (retail's srwi,
 * slw, clrlwi) and the normal's `count = 1` is set before the index copy (retail keeps it across
 * the call in r18, hence _savegpr_18): every instruction retail's but for the TEX blocks' order of
 * the format argument; the registers are left (colsim --greedy: no single renumbering, 6 nodes
 * wrong after three; retail colours the vertex offset and attr first and the list and the
 * position offset last). fn_8046DA24: retail's unrolled copies keep one pointer per copy (a chain
 * of adds); no pragma or loop spelling gives it (W53R5e/f/g).
 * Wave 56 (R5, schedtrace): the scales go through the inline rwToF32.  Its returned float reaches
 * f1 through an fmr the allocator deletes, so each block is scheduled again after allocation:
 * retail's `stw 0x43300000` before `li r3,1` (TEX0 now as retail; fn_8046E594 251 -> 237 rows,
 * register-blind 40 -> 26; locals, a vat local and inline helpers for the format or the whole call
 * change nothing, W56R5/b/c/d/e).  Left in TEX1..TEX3 and TEX5..TEX7: retail computes the format
 * (rlwinm r5) right after the scale's srwi, the vat word in r4 (ours last, the word in r5); the
 * post-allocation pass ranks the constant's lfd (height 5) above it, so retail's format was
 * already before the index load when registers were given.  The registers are as before
 * (alloctrace: every node pushed by degree; ours colours the index walk, a copy of numIndices,
 * attr and the vertex offset first; retail the vertex offset, attr, then the parameters from swap
 * down, and the list and the position offset last).  Building with GC 1.0..2.7: 1.3 and later
 * all give this code; 1.2.5n and earlier are further off.
 * Wave 57 (R2): fn_8046E594 matches.  TEX1..TEX3 and TEX5..TEX7 compute the format into a
 * variable before the call (assigned in six blocks it is not propagated, so the vat word outlives
 * the format and takes r4 as in retail; `#pragma opt_propagation off` showed it), TEX0 keeps its
 * format in place and its scale through rwToF32, the others cast; `vtxOffset` is declared before
 * `attr` and set in the loop's initialisation after it.  These steps also bring the unit's
 * compiler temporaries to retail's count: the jump table and the double are @566/@568 as in
 * symbols.txt (they were @584/@586).  The .data gap (-4) is padding: flipped to Matching, main.dol
 * has retail's section sizes and differs only inside fn_8046DA24 and fn_8046E594 (before this
 * wave's match).  Left: fn_8046DA24 (420 rows), whose unrolled copies keep one register per copy
 * in retail; loop spellings, a signed or narrower vertexSize, scoped pragmas and GC 1.3 to 2.7
 * do not give it (probes/RenderWare_RpWorldGameCubeDisplayList_W57R2a.py for fn_8046E594's
 * forms and @N costs, W57R2b for fn_8046DA24).
 */
#include <dolphin/types.h>
#include "Game/rw/r4.h"

void fn_8046DA24(u16 *stripIndices, u16 *attrIndices, u32 numIndices, s32 split, u32 vertexSize,
                u32 indexType, s32 swap, u8 *out);
void fn_8046E3E0(u16 *indices, u32 numIndices, s32 split, u32 vertexSize, u32 command, s32 swap,
                 u8 *out);

#define CLOSE_STRIP()            \
    do {                         \
        *numVertices += run + 2; \
        run = 0;                 \
        *numStrips += 1;         \
    } while (0)

/* Counts the strips and strip vertices a triangle strip's index list becomes once it is cut
 * at its degenerate triangles. With `swap` set a strip may only start on an even triangle, so
 * that its winding stays: an odd start takes one index more.
 * The indices are read by position (indices[i + k]), not through a moved pointer: the moved
 * pointer's copy, deleted after allocation, took the slot that retail gives the run's zero
 * (wave 52). */
void fn_8046D8C8(u16 *indices, u32 numIndices, s32 *numStrips, s32 *numVertices, s32 swap) {
    u32 run;
    u32 i;

    *numStrips = 0;
    *numVertices = 0;
    run = 0;
    for (i = 0; i < numIndices - 2; i++) {
        if (indices[i] != indices[i + 1] && indices[i] != indices[i + 2] && indices[i + 1] != indices[i + 2]) {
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
                        CLOSE_STRIP();
                    } else {
                        run++;
                    }
                } else {
                    CLOSE_STRIP();
                }
            } else {
                CLOSE_STRIP();
            }
        }
    }
    if (run != 0) {
        CLOSE_STRIP();
    }
}

/* Copies the attribute indices of the strip that ends before triangle i into its vertices in the
 * display list, one every vertexSize bytes after the strips written so far: one byte each for
 * GX_INDEX8 (2), two for GX_INDEX16 (3). */
/* Wave 53 (R5): the copy as an inline function (fn_8046DA24 614 -> 420 rows; retail's unrolled
 * copies still keep one pointer per copy, a chain of adds, where ours steps one pointer). */
static inline void rwCopyStrip(u8 *dst, u16 *src, u32 n, u32 vertexSize, u32 indexType) {
    u32 k;
    if (indexType == 2) {
        for (k = 0; k < n; k++) {
            *dst = *src;
            src++;
            dst += vertexSize;
        }
    } else if (indexType == 3) {
        for (k = 0; k < n; k++) {
            *(u16 *)dst = *src;
            src++;
            dst += vertexSize;
        }
    }
}

#define COPY_STRIP() rwCopyStrip(&out[numStrips * 3 + numVertices * vertexSize], &attrIndices[i - run], run + 2, vertexSize, indexType)
#define EMIT_COPY()             \
    do {                        \
        COPY_STRIP();           \
        numVertices += run + 2; \
        numStrips++;            \
        run = 0;                \
    } while (0)

/* Writes one attribute's indices into the vertices of the strips fn_8046D8C8 counts (cut at the
 * degenerate triangles of stripIndices), or of the one primitive without `split`. */
void fn_8046DA24(u16 *stripIndices, u16 *attrIndices, u32 numIndices, s32 split, u32 vertexSize,
                 u32 indexType, s32 swap, u8 *out) {
    u32 numStrips = 0;
    u32 numVertices = 0;
    u32 run = 0;
    u32 i;

    if (split) {
        for (i = 0; i < numIndices - 2; i++) {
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
        }
        if (run != 0) {
            COPY_STRIP();
        }
    } else if (indexType == 2) {
        for (i = 0; i < numIndices; i++) {
            *out = *attrIndices;
            attrIndices++;
            out += vertexSize;
        }
    } else if (indexType == 3) {
        for (i = 0; i < numIndices; i++) {
            *(u16 *)out = *attrIndices;
            attrIndices++;
            out += vertexSize;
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
        for (i = 0; i < numIndices - 2; i++) {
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
 * the scheduler again after allocation (retail stores 0x43300000 before `li r3,1`).  The result
 * goes through a local: the same code, and with it the unit's compiler temporaries come to
 * retail's count (fn_8046E594's jump table @566 and double @568; `return (f32)v;` gives @565). */
static inline f32 rwToF32(s32 v) {
    f32 f = v;
    return f;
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
    for (attr = GX_VA_PNMTXIDX, vtxOffset = 3; attr < GX_VA_TEX7 + 1; attr++) {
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
    }
}
