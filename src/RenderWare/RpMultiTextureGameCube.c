/* RenderWare multi-texture effects, GameCube attach and vertex streams, 0x804A6C74..0x804A869C:
 * fn_804A6C74 attaches everything the GameCube effects need (the multi-texture plugin, the
 * platform's material extension 0x129 with 12 bytes of extra data, the effect stream callbacks and
 * the engine plugin 0x129; RpMatFXPluginAttach calls it), then the instancing of the extra vertex
 * stream (normal, binormal and tangent per vertex) that bump-mapping texture generation needs:
 * fn_804A8478 tests for it and fn_804A8120 builds it (RpMatFXGameCube.c and RpSkin's GameCube
 * code call both), fn_804A6F8C walks a mesh's strip triangles, fn_804A6CDC / fn_804A6E34 find a
 * triangle's vertices (8- and 16-bit indices).
 * fn_804A8558 computes one triangle's binormal and tangent and was hand-written paired-single
 * assembly in the original (no prologue; psq_l/psq_st through GQR5..7, cr1/cr2): it is kept as
 * an asm function at the end of the file (wave 46).
 * Data: .sdata2 0x805FB498..0x805FB4C0 (fn_804A6F8C's three five-byte index tables, FLT_MAX and the
 * int to float constant; fn_804A8120 shares FLT_MAX).
 * Built with cflags_rw_r5.  Functions keep their fn_ symbols.
 * Status: fn_804A6C74, fn_804A8120, fn_804A8478, fn_804A6CDC and fn_804A6E34 match (wave 53).
 * fn_804A6F8C (wave 43) has retail's instructions, branches and
 * stack frame (the triangle-list lookups GcnListTriangle8/16 are expanded where retail has them,
 * with retail's reload of the first vertex); its saved registers are a permutation of retail's
 * (retail gives the list and the instance r31/r30, GC/2.7 gives them to the index pointer and the
 * stride; declaration orders do not move them while the lookups are inline functions; written in
 * place they do, but then the first vertex's load merges with the marker test's), and the three
 * local tables keep retail's .sdata2 order (declared types, sizes, normal scales) with their stack
 * slots in GC/2.7's order.
 * Wave 46: fn_804A6CDC/fn_804A6E34 (23 rows each, retail v1 r11 / v2 r12, an extra `mr` in ours):
 * v1/v2 declaration orders and types, the restart test without `next`, in an inline helper by
 * pointer, compare orders and v0's type change nothing that helps
 * (probes/RenderWare_RpMultiTextureGameCube_W46a1*.py). fn_804A6F8C: `#pragma opt_lifetimes off`
 * halves it (1113 -> 526 shapesearch rows, not kept).
 * Wave 47 (r2, alloctrace): the restart test is `v1 == v2` (retail compares v1 first; 23 -> 16
 * rows). What is left is the whole v1/v2 swap: in each block the INDEX() loads go into
 * temporaries that are not coalesced into v1/v2, and the temporary made second is coloured first
 * (r11), so v1, which copies the first, ends in r12. Swapping the loads, the declarations, the
 * scoped optimizer pragmas, register/u8 spellings, v1/v2 as later webs of a variable and
 * shapesearch (--depth 2 --cross) do not change it (probes/RenderWare_RpMultiTextureGameCube_W47r2*.py).
 * Wave 51 (R5): v1 declared u32 (v2 u8/u16) gives retail's registers everywhere (16 -> 7 rows):
 * the second strip load then goes straight into v1 with no copy. But v1 = v2 and the odd-triangle
 * swap then gain clrlwi and the final one is lost, so retail's v1 has the narrow type; INDEX
 * spellings, compare operand orders, `next` as u32 and moving `i++` do not move the u8 form
 * (probes/RenderWare_RpMultiTextureGameCube_W51r5.py). Not kept.
 * Wave 52 (R5): GcnListTriangle8/16 are `static inline`: as plain `static` functions GC/2.7 also
 * emitted unused out-of-line copies (.text +640 -> +16). fn_804A6CDC with v1/v2 wide and narrowed
 * at the final uses (u32/s32 x u8 swap and `next`, casts or byte locals) is worse (8 to 59 rows,
 * probes/RenderWare_RpMultiTextureGameCube_W52R5.py).
 * Wave 53 (R5): fn_804A6CDC and fn_804A6E34 match. v1, v2, next and the swap temporary are 32-bit
 * (each strip load goes straight into its variable, the copies stay plain `mr`), the swap saves v2,
 * and the final uses read two narrow locals (n1, n2) declared ahead of everything and assigned
 * after the strip logic, under `#pragma opt_propagation off` so the copies are not propagated away:
 * as named locals their narrowing nodes are numbered low and coloured before v0 (retail's r0/r5,
 * v0 r10). Without the pragma the narrowing is a back-end temporary and v0 takes r0 (52 rows);
 * opt_dead_assignments/opt_common_subs off do the same, opt_lifetimes/opt_loop_invariants do not
 * (probes/RenderWare_RpMultiTextureGameCube_W53R5*.py).
 * fn_804A6F8C, wave 53: register-blind it is 39 rows from retail (the format block's schedule and
 * two `mr` where retail builds gqrPos/gqrNbt in place, retail's `li 0; mr; mr` zero chain, one
 * copied zero); the rest is the saved-register permutation. GC/2.7 colours the locals in
 * declaration order and the parameters last, retail gives list/instance r31/r30 first. The list
 * lookups GcnListTriangle8/16 in fn_804A6CDC's new form under opt_dead_assignments off halve the
 * rows (1101 -> 520) but keep the parameters last; declaration orders then change nothing
 * (W53R5f/h). Not kept.
 * Wave 56 (R5, alloctrace): GC/2.7 cannot simplify fn_804A6F8C's graph by degree and pushes the
 * long-lived values by spill cost (the lowest cost/degree first), which colours them data, stride,
 * uv, nbt, pos, the list loops' count, offset, instance, list (r31 down); retail colours them list,
 * instance, count, offset, stride, pos, uv, nbt, data: nearly the reverse, i.e. ascending cost. The
 * loops' own webs (i, i * stride, the strip loops' count) are retail's up to that renaming. 51 of
 * the list's neighbours are coalesced copies: the list lookups' case loads (6 per expansion) and
 * the format block's three. With GcnListTriangle8/16's v1/v2 wide (u32, narrowed by a cast at
 * the use) every instruction stays retail's, the copies go and the graph is simplified by degree
 * alone (1101 -> 646 rows), but all eight values are then pushed in one pass (pos r31 ... instance
 * r24); colsim finds no mix of narrow and wide lookups, and no per-node neighbour counts, that
 * give retail's passes. GC 2.0/2.5/2.6 build the unit identically, 2.0p1 and 3.0 break other
 * functions (probes/RenderWare_RpMultiTextureGameCube_W56R5*.py). Not kept.
 * Wave 57 (R2): the format block as an expanded inline (GcnSetQuantisation(&tri, format,
 * &savedGqr5): tables, sizes, GQR values and the mfspr/mtspr), its statements in retail's schedule
 * order (gqrPos, posSize, gqrNbt, nbtSize, gqrUv, uvSize), the zeros as three statements and `i`
 * counting both stream loops gives retail's 1125 instructions and register-blind 0 (1068 rows, the
 * saved-register permutation only). Evidence for an inline: retail's table slots ascend in .sdata2
 * order (types 16, sizes 24, scales 32), as GC/2.7 places an expanded inline's locals; named locals
 * at any scope take reverse declaration order (W57R2a/b). Not kept, by the @N rule: the inline's
 * tables are numbered at its definition (@77-79, retail @95-97) and FLT_MAX lands on @584 (retail
 * @576); this source is @87/@568, retail's gap exactly, 8 short before the tables. Measured costs:
 * a `for` loop 5 numbers, an empty inline definition 3, a GcnListTriangle8/16 expansion 21,
 * GcnSetQuantisation's 16, u8 rather than u32 v1/v2 2 per expansion, unused locals and constant
 * arguments none. An inline shape so needs 18 more numbers before its definition and 26 fewer
 * after it: probably another split into helpers. In place, the schedule order (+2 numbers) gives
 * 18 blind rows and reusing `i` (+1) 17. probes/RenderWare_RpMultiTextureGameCube_W57R2g.py holds
 * the inline (inl), the stride loop inside it too (inl_stride: blind 0, @82/@588) and inl with
 * GcnListTriangle8's v1/v2 u32 (blind 8, FLT_MAX @576); W57R2c-f the forms on the way.
 */
#include <dolphin/types.h>
#include "Game/rw/r8.h"

s32 fn_804A8E90(void);
s32 fn_804A8EFC(s32 platform, u32 pluginId, u32 extraSize);
s32 fn_804A5F08(void);
s32 fn_804A6C30(void);

void DCFlushRange(void *addr, u32 size);
void fn_80394F2C(void);
void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,
                 RwGameCubeVertexFormat *format);

/* Attaches plugin 0x129 and the callbacks it needs; RpMatFXPluginAttach calls it. */
s32 fn_804A6C74(void) {
    if (!fn_804A8E90()) return FALSE;
    if (!fn_804A8EFC(6, 0x129, 12)) return FALSE;
    if (fn_804A5F08() == FALSE) return FALSE;
    return fn_804A6C30();
}

/* The vertex data of one triangle of an indexed strip: where its positions, its normal (and
 * binormal and tangent) and its texture coordinates are. */
typedef struct GcnStripTriangle {
    u8 *pos[3];   /* 0x00 */
    u8 *nbt;      /* 0x0C: the first vertex's */
    u8 *uv[3];    /* 0x10 */
    u8 posSize;   /* 0x1C: bytes per position component */
    u8 nbtSize;   /* 0x1D: bytes per normal component */
    u8 uvSize;    /* 0x1E: bytes per texture coordinate component */
} GcnStripTriangle;

/* The binormal and tangent of one triangle (hand-written assembly, at the end of the file). */
void fn_804A8558(GcnStripTriangle *tri);

/* Strip triangle `i` of 8-bit indices `stride` bytes apart; degenerate triangles that only
 * restart the strip are stepped over, and odd triangles have their winding flipped. */
#pragma opt_propagation off
void fn_804A6CDC(GcnStripTriangle *tri, const u8 *indices, u32 stride, u8 *pos, u8 *nbt, u8 *uv,
                 s32 i) {
#define INDEX(k) (indices[stride * (k)])
    u8 n1;
    u8 n2;
    u32 v0 = INDEX(i);
    u32 v1;
    u32 v2;

    if (i < 2) {
        if (i == 0) {
            v1 = INDEX(1);
            v2 = INDEX(2);
        } else {
            v2 = INDEX(0);
            v1 = INDEX(2);
        }
    } else {
        v1 = INDEX(i - 2);
        v2 = INDEX(i - 1);
        if (v1 == v2) {
            u32 next = INDEX(i + 1);
            if (v0 == next) {
                v1 = INDEX(i + 2);
                i++;
                if (v0 == v1) {
                    v1 = INDEX(i + 2);
                    i++;
                }
                v2 = INDEX(i + 2);
            } else {
                v1 = v2;
                v2 = next;
            }
        }
        if (i & 1) {
            u32 swap = v2;
            v2 = v1;
            v1 = swap;
        }
    }
#undef INDEX
    n1 = v1;
    n2 = v2;
    tri->pos[0] = pos + v0 * (tri->posSize * 3);
    tri->pos[1] = pos + n1 * (tri->posSize * 3);
    tri->pos[2] = pos + n2 * (tri->posSize * 3);
    tri->nbt = nbt + v0 * (tri->nbtSize * 9);
    tri->uv[0] = uv + v0 * (tri->uvSize * 2);
    tri->uv[1] = uv + n1 * (tri->uvSize * 2);
    tri->uv[2] = uv + n2 * (tri->uvSize * 2);
}
#pragma opt_propagation reset

/* The same for 16-bit indices. */
#pragma opt_propagation off
void fn_804A6E34(GcnStripTriangle *tri, const u8 *indices, u32 stride, u8 *pos, u8 *nbt, u8 *uv,
                 s32 i) {
#define INDEX(k) (*(const u16 *)(indices + stride * (k)))
    u16 n1;
    u16 n2;
    u32 v0 = INDEX(i);
    u32 v1;
    u32 v2;

    if (i < 2) {
        if (i == 0) {
            v1 = INDEX(1);
            v2 = INDEX(2);
        } else {
            v2 = INDEX(0);
            v1 = INDEX(2);
        }
    } else {
        v1 = INDEX(i - 2);
        v2 = INDEX(i - 1);
        if (v1 == v2) {
            u32 next = INDEX(i + 1);
            if (v0 == next) {
                v1 = INDEX(i + 2);
                i++;
                if (v0 == v1) {
                    v1 = INDEX(i + 2);
                    i++;
                }
                v2 = INDEX(i + 2);
            } else {
                v1 = v2;
                v2 = next;
            }
        }
        if (i & 1) {
            u32 swap = v2;
            v2 = v1;
            v1 = swap;
        }
    }
#undef INDEX
    n1 = v1;
    n2 = v2;
    tri->pos[0] = pos + v0 * (tri->posSize * 3);
    tri->pos[1] = pos + n1 * (tri->posSize * 3);
    tri->pos[2] = pos + n2 * (tri->posSize * 3);
    tri->nbt = nbt + v0 * (tri->nbtSize * 9);
    tri->uv[0] = uv + v0 * (tri->uvSize * 2);
    tri->uv[1] = uv + n1 * (tri->uvSize * 2);
    tri->uv[2] = uv + n2 * (tri->uvSize * 2);
}
#pragma opt_propagation reset

/* Triangle `i` of a list of 8-bit indexed triangles `stride` bytes apart: the other two vertices
 * of the triangle vertex `i` belongs to, in the same winding. */
static inline void GcnListTriangle8(GcnStripTriangle *tri, const u8 *indices, u32 stride, u8 *pos, u8 *nbt,
                             u8 *uv, s32 i) {
#define INDEX(k) (indices[stride * (k)])
    u32 v0 = INDEX(i);
    u8 v2;
    u8 v1;

    switch (i % 3) {
    case 0:
        v1 = INDEX(i + 1);
        v2 = INDEX(i + 2);
        break;
    case 1:
        v1 = INDEX(i + 1);
        v2 = INDEX(i - 1);
        break;
    case 2:
        v1 = INDEX(i - 2);
        v2 = INDEX(i - 1);
        break;
    default:
        return;
    }
#undef INDEX
    tri->pos[0] = pos + v0 * (tri->posSize * 3);
    tri->pos[1] = pos + v1 * (tri->posSize * 3);
    tri->pos[2] = pos + v2 * (tri->posSize * 3);
    tri->nbt = nbt + v0 * (tri->nbtSize * 9);
    tri->uv[0] = uv + v0 * (tri->uvSize * 2);
    tri->uv[1] = uv + v1 * (tri->uvSize * 2);
    tri->uv[2] = uv + v2 * (tri->uvSize * 2);
}

/* The same for 16-bit indices. */
static inline void GcnListTriangle16(GcnStripTriangle *tri, const u8 *indices, u32 stride, u8 *pos, u8 *nbt,
                              u8 *uv, s32 i) {
#define INDEX(k) (*(const u16 *)(indices + stride * (k)))
    u32 v0 = INDEX(i);
    u16 v2;
    u16 v1;

    switch (i % 3) {
    case 0:
        v1 = INDEX(i + 1);
        v2 = INDEX(i + 2);
        break;
    case 1:
        v1 = INDEX(i + 1);
        v2 = INDEX(i - 1);
        break;
    case 2:
        v1 = INDEX(i - 2);
        v2 = INDEX(i - 1);
        break;
    default:
        return;
    }
#undef INDEX
    tri->pos[0] = pos + v0 * (tri->posSize * 3);
    tri->pos[1] = pos + v1 * (tri->posSize * 3);
    tri->pos[2] = pos + v2 * (tri->posSize * 3);
    tri->nbt = nbt + v0 * (tri->nbtSize * 9);
    tri->uv[0] = uv + v0 * (tri->uvSize * 2);
    tri->uv[1] = uv + v1 * (tri->uvSize * 2);
    tri->uv[2] = uv + v2 * (tri->uvSize * 2);
}

/* Fills in the extra vertex stream (normal, binormal and tangent) of the vertices of a mesh whose
 * binormal is still unset: for every such vertex the binormal and tangent of the triangle it
 * belongs to are computed (fn_804A8558, which reads the vertices through GQR5..7, set here to the
 * vertex format's quantisation).  The display list holds triangle strips or triangle lists.
 * The 16-bit normals of 8-bit indexed vertices are compared with the float marker, as retail
 * does. */
void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,
                 RwGameCubeVertexFormat *format) {
    GcnStripTriangle tri;
    volatile u32 savedGqr5;
    volatile u32 restoreGqr5;
    register u32 gqr;
    register u32 gqrPos;
    register u32 gqrNbt;
    register u32 gqrUv;
    u8 *pos = (u8 *)instance->streams[0].data;
    u8 *nbt = (u8 *)instance->streams[1].data;
    u8 *uv;
    u8 *data;
    u32 offset;
    u32 stride;
    u32 count;
    u32 i;
    u32 k;

    for (k = 2; ((u8 *)&instance->streams[k].info)[0] != 0xD; k++) {
    }
    uv = (u8 *)instance->streams[k].data;
    stride = 0;
    for (k = 0; k < instance->numStreams; k++) {
        stride = ((u8 *)&instance->streams[k].info)[2] == 3 ? stride + 2 : stride + 1;
    }
    if (format != NULL) {
        u8 types[5] = {4, 6, 5, 7, 0};
        u8 sizes[5] = {1, 1, 2, 2, 4};
        u8 normalFrac[5] = {0, 6, 0, 14, 0};

        tri.posSize = sizes[format->positionType];
        tri.nbtSize = sizes[format->normalType];
        tri.uvSize = sizes[format->texCoordType];
        gqrPos = types[format->positionType] | (format->positionShift << 8);
        gqrPos |= gqrPos << 16;
        gqrNbt = types[format->normalType] | (normalFrac[format->normalType] << 8);
        gqrNbt |= gqrNbt << 16;
        gqrUv = types[format->texCoordType] | (format->texCoordShift << 8);
        gqrUv |= gqrUv << 16;
    } else {
        tri.posSize = 4;
        tri.nbtSize = 4;
        gqrPos = gqrNbt = gqrUv = 0;
    }
    /* The GQRs are special registers C cannot reach. */
    asm {
        mfspr gqr, GQR5
    }
    savedGqr5 = gqr;
    asm {
        mtspr GQR5, gqrPos
        mtspr GQR6, gqrNbt
        mtspr GQR7, gqrUv
    }
    data = (u8 *)list->data;
    offset = 0;
    if (*data == 0x98) {
        if (format != NULL) {
            if (format->normalType == 1) {
                while (offset < list->size) {
                    offset += 3;
                    count = *(u16 *)(data + 1);
                    data += 3;
                    if (((u8 *)&instance->streams[0].info)[2] == 3) {
                        for (i = 0; i < count; i++) {
                            if (nbt[*(u16 *)(data + stride * i) * 9 + 3] == 0xFF) {
                                fn_804A6E34(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    } else {
                        for (i = 0; i < count; i++) {
                            if (nbt[data[stride * i] * 9 + 3] == 0xFF) {
                                fn_804A6CDC(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    }
                    data += stride * count;
                    offset += stride * count;
                    if (*data == 0) break;
                }
            } else if (format->normalType == 3) {
                while (offset < list->size) {
                    offset += 3;
                    count = *(u16 *)(data + 1);
                    data += 3;
                    if (((u8 *)&instance->streams[0].info)[2] == 3) {
                        for (i = 0; i < count; i++) {
                            if (((u16 *)nbt)[*(u16 *)(data + stride * i) * 9 + 3] == 0xFFFF) {
                                fn_804A6E34(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    } else {
                        for (i = 0; i < count; i++) {
                            if (((u16 *)nbt)[data[stride * i] * 9 + 3] == 3.4028235e38f) {
                                fn_804A6CDC(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    }
                    data += stride * count;
                    offset += stride * count;
                    if (*data == 0) break;
                }
            } else {
                while (offset < list->size) {
                    offset += 3;
                    count = *(u16 *)(data + 1);
                    data += 3;
                    if (((u8 *)&instance->streams[0].info)[2] == 3) {
                        for (i = 0; i < count; i++) {
                            if (((f32 *)nbt)[*(u16 *)(data + stride * i) * 9 + 3] == 3.4028235e38f) {
                                fn_804A6E34(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    } else {
                        for (i = 0; i < count; i++) {
                            if (((f32 *)nbt)[data[stride * i] * 9 + 3] == 3.4028235e38f) {
                                fn_804A6CDC(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    }
                    data += stride * count;
                    offset += stride * count;
                    if (*data == 0) break;
                }
            }
        } else {
            while (offset < list->size) {
                offset += 3;
                count = *(u16 *)(data + 1);
                data += 3;
                if (((u8 *)&instance->streams[0].info)[2] == 3) {
                    for (i = 0; i < count; i++) {
                        if (((f32 *)nbt)[*(u16 *)(data + stride * i) * 9 + 3] == 3.4028235e38f) {
                            fn_804A6E34(&tri, data, stride, pos, nbt, uv, i);
                            fn_804A8558(&tri);
                        }
                    }
                } else {
                    for (i = 0; i < count; i++) {
                        if (((f32 *)nbt)[data[stride * i] * 9 + 3] == 3.4028235e38f) {
                            fn_804A6CDC(&tri, data, stride, pos, nbt, uv, i);
                            fn_804A8558(&tri);
                        }
                    }
                }
                data += stride * count;
                offset += stride * count;
                if (*data == 0) break;
            }
        }
    } else {
        if (format != NULL) {
            if (format->normalType == 1) {
                while (offset < list->size) {
                    offset += 3;
                    count = *(u16 *)(data + 1);
                    data += 3;
                    if (((u8 *)&instance->streams[0].info)[2] == 3) {
                        for (i = 0; i < count; i++) {
                            if (nbt[*(u16 *)(data + stride * i) * 9 + 3] == 0xFF) {
                                GcnListTriangle16(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    } else {
                        for (i = 0; i < count; i++) {
                            if (nbt[data[stride * i] * 9 + 3] == 0xFF) {
                                GcnListTriangle8(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    }
                    data += stride * count;
                    offset += stride * count;
                    if (*data == 0) break;
                }
            } else if (format->normalType == 3) {
                while (offset < list->size) {
                    offset += 3;
                    count = *(u16 *)(data + 1);
                    data += 3;
                    if (((u8 *)&instance->streams[0].info)[2] == 3) {
                        for (i = 0; i < count; i++) {
                            if (((u16 *)nbt)[*(u16 *)(data + stride * i) * 9 + 3] == 0xFFFF) {
                                GcnListTriangle16(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    } else {
                        for (i = 0; i < count; i++) {
                            if (((u16 *)nbt)[data[stride * i] * 9 + 3] == 3.4028235e38f) {
                                GcnListTriangle8(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    }
                    data += stride * count;
                    offset += stride * count;
                    if (*data == 0) break;
                }
            } else {
                while (offset < list->size) {
                    offset += 3;
                    count = *(u16 *)(data + 1);
                    data += 3;
                    if (((u8 *)&instance->streams[0].info)[2] == 3) {
                        for (i = 0; i < count; i++) {
                            if (((f32 *)nbt)[*(u16 *)(data + stride * i) * 9 + 3] == 3.4028235e38f) {
                                GcnListTriangle16(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    } else {
                        for (i = 0; i < count; i++) {
                            if (((f32 *)nbt)[data[stride * i] * 9 + 3] == 3.4028235e38f) {
                                GcnListTriangle8(&tri, data, stride, pos, nbt, uv, i);
                                fn_804A8558(&tri);
                            }
                        }
                    }
                    data += stride * count;
                    offset += stride * count;
                    if (*data == 0) break;
                }
            }
        } else {
            while (offset < list->size) {
                offset += 3;
                count = *(u16 *)(data + 1);
                data += 3;
                if (((u8 *)&instance->streams[0].info)[2] == 3) {
                    for (i = 0; i < count; i++) {
                        if (((f32 *)nbt)[*(u16 *)(data + stride * i) * 9 + 3] == 3.4028235e38f) {
                            GcnListTriangle16(&tri, data, stride, pos, nbt, uv, i);
                            fn_804A8558(&tri);
                        }
                    }
                } else {
                    for (i = 0; i < count; i++) {
                        if (((f32 *)nbt)[data[stride * i] * 9 + 3] == 3.4028235e38f) {
                            GcnListTriangle8(&tri, data, stride, pos, nbt, uv, i);
                            fn_804A8558(&tri);
                        }
                    }
                }
                data += stride * count;
                offset += stride * count;
                if (*data == 0) break;
            }
        }
    }
    gqr = restoreGqr5 = savedGqr5;
    asm {
        mtspr GQR5, gqr
    }
}

/* Prepares the extra vertex stream of an instance (stream 1: normal, binormal and tangent per
 * vertex): the binormal's first component of every vertex is set to its largest value, then
 * fn_804A6F8C fills the stream in for each mesh whose material generates texture coordinates from
 * the geometry. */
void fn_804A8120(RwGameCubeRenderNode *node, RwGameCubeVertexFormat *format, s32 numVertices) {
    RwGameCubeInstance *instance = (RwGameCubeInstance *)(node->resEntry + 0x18);
    RwGameCubeDisplayList *list;
    RpMeshHeader *header = node->meshHeader;
    RpMesh *mesh;
    s32 i;

    list = (RwGameCubeDisplayList *)&instance->streams[1] + (instance->numStreams - 1);

    if (format != NULL) {
        if (format->normalType == 1) {
            u8 *nbt = (u8 *)instance->streams[1].data;
            nbt += 3;
            for (i = 0; i < numVertices; i++) {
                *nbt = 0xFF;
                nbt += 9;
            }
        } else if (format->normalType == 3) {
            u16 *nbt = (u16 *)instance->streams[1].data;
            nbt += 3;
            for (i = 0; i < numVertices; i++) {
                *nbt = 0xFFFF;
                nbt += 9;
            }
        } else {
            f32 *nbt = (f32 *)instance->streams[1].data;
            nbt += 3;
            for (i = 0; i < numVertices; i++) {
                *nbt = 3.4028235e38f;
                nbt += 9;
            }
        }
    } else {
        f32 *nbt = (f32 *)instance->streams[1].data;
        nbt += 3;
        for (i = 0; i < numVertices; i++) {
            *nbt = 3.4028235e38f;
            nbt += 9;
        }
    }
    mesh = (RpMesh *)(header + 1);
    for (i = 0; i < header->numMeshes; list++, mesh++, i++) {
        u8 *data = (u8 *)fn_804A90C8(mesh->material, 6);
        if (data != NULL) {
            u8 *matInstance = *(u8 **)(data + 0x30);
            if (matInstance != NULL && *(s32 *)matInstance == 6) {
                GcnMatInstanceBody *body = (GcnMatInstanceBody *)fn_804A60D0(matInstance);
                s32 j;
                for (j = 0; j < body->numTexGens; j++) {
                    GcnMatTexGen *texGen = &body->texGens[j];
                    if (texGen->src == 2 || texGen->src == 3 ||
                        (texGen->type >= 2 && texGen->type <= 9)) {
                        fn_804A6F8C(instance, list, format);
                        break;
                    }
                }
            }
        }
    }
    DCFlushRange(instance->streams[1].data, numVertices * ((u8 *)&instance->streams[1].info)[1]);
    fn_80394F2C();
}

/* Whether a mesh of the node has a material whose instance data generates texture coordinates
 * from the geometry, which needs the extra vertex streams. */
s32 fn_804A8478(RwGameCubeRenderNode *node) {
    RpMeshHeader *header = node->meshHeader;
    RpMesh *mesh = (RpMesh *)(header + 1);
    s32 i;

    for (i = 0; i < header->numMeshes; i++, mesh++) {
        u8 *data = (u8 *)fn_804A90C8(mesh->material, 6);
        if (data != NULL) {
            u8 *instance = *(u8 **)(data + 0x30);
            if (instance != NULL && *(s32 *)instance == 6) {
                GcnMatInstanceBody *body = (GcnMatInstanceBody *)fn_804A60D0(instance);
                s32 j;
                for (j = 0; j < body->numTexGens; j++) {
                    GcnMatTexGen *texGen = &body->texGens[j];
                    if (texGen->src == 2 || texGen->src == 3 ||
                        (texGen->type >= 2 && texGen->type <= 9)) {
                        return TRUE;
                    }
                }
            }
        }
    }
    return FALSE;
}

/* fn_804A8558: one triangle's binormal and tangent, hand-written paired-single assembly in the
 * original. No compiler prologue or frame; it reads the positions through GQR5, the texture
 * coordinates through GQR7 and the basis stream through GQR6 (psq_l/psq_st with those quantisers),
 * compares in cr1 and cr2 (ps_cmpu0), and uses ps_sum0/ps_sum1/ps_rsqrte, none of which GC/2.7
 * generates from C. */
asm void fn_804A8558(GcnStripTriangle *tri) {
    nofralloc
    lbz r4, 28(r3)
    rotlwi r4, r4, 1
    lwz r5, 0(r3)
    psq_l f0, 0(r5), 0, 5
    add r5, r5, r4
    psq_l f1, 0(r5), 1, 5
    lwz r5, 4(r3)
    psq_l f2, 0(r5), 0, 5
    add r5, r5, r4
    psq_l f3, 0(r5), 1, 5
    lwz r5, 8(r3)
    psq_l f4, 0(r5), 0, 5
    add r5, r5, r4
    psq_l f5, 0(r5), 1, 5
    lwz r5, 16(r3)
    psq_l f6, 0(r5), 0, 7
    lwz r5, 20(r3)
    psq_l f7, 0(r5), 0, 7
    lwz r5, 24(r3)
    psq_l f8, 0(r5), 0, 7
    ps_sub f9, f2, f0
    ps_sub f10, f3, f1
    ps_sub f11, f4, f0
    ps_sub f12, f5, f1
    ps_sub f0, f7, f6
    ps_sub f1, f8, f6
    ps_muls1 f2, f9, f1
    ps_muls1 f3, f10, f1
    ps_muls1 f4, f11, f0
    ps_muls1 f5, f12, f0
    ps_sub f6, f4, f2
    ps_sub f7, f5, f3
    ps_merge10 f1, f1, f1
    ps_mul f0, f0, f1
    ps_merge10 f1, f0, f0
    ps_cmpu0 cr2, f1, f0
    lbz r4, 29(r3)
    rotlwi r5, r4, 1
    lwz r6, 12(r3)
    psq_l f8, 0(r6), 0, 6
    add r6, r6, r5
    psq_l f9, 0(r6), 1, 6
    add r6, r6, r4
    ps_mul f10, f8, f6
    ps_mul f11, f9, f7
    ps_sum1 f12, f10, f10, f10
    ps_sum0 f12, f11, f11, f12
    ps_merge00 f12, f12, f12
    ps_neg f12, f12
    ps_madd f0, f8, f12, f6
    ps_madd f1, f9, f12, f7
    ps_mul f2, f0, f0
    ps_mul f3, f1, f1
    ps_sum1 f12, f2, f2, f2
    ps_sum0 f12, f3, f3, f12
    ps_sub f4, f4, f4
    ps_cmpu0 cr1, f12, f4
    ble cr1, L_804A864C
    ps_rsqrte f12, f12
    ps_muls0 f0, f0, f12
    ps_muls0 f1, f1, f12
L_804A864C:
    ps_muls0 f2, f0, f9
    ps_muls0 f3, f8, f1
    ps_merge10 f8, f8, f8
    ps_mul f4, f0, f8
    ps_merge10 f5, f2, f3
    ps_merge10 f6, f3, f2
    ps_merge10 f7, f4, f4
    ps_sub f2, f5, f6
    ps_sub f3, f4, f7
    bge cr2, L_804A867C
    ps_neg f0, f0
    ps_neg f1, f1
L_804A867C:
    psq_st f0, 0(r6), 0, 6
    add r6, r6, r5
    psq_st f1, 0(r6), 1, 6
    add r6, r6, r4
    psq_st f2, 0(r6), 0, 6
    add r6, r6, r5
    psq_st f3, 0(r6), 1, 6
    blr
}
