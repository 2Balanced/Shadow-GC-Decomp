/* RenderWare core: the palette quantiser (0x8048D85C-0x8049043C).
 * Colours go into an octree of 16-way nodes (one address bit per channel and level, from a table
 * that spreads a channel's bits one per nibble), weighted so that red counts 0.509 and blue 0.194;
 * resolving a palette sums the tree's moments and either takes every leaf or cuts the colour
 * space into boxes of least variance (Wu), then maps each image pixel to its leaf's index.
 * The file owns the tree depth (.sdata, padded to 8), the bit-spreading table (.bss), the
 * initialiser of the black the sums start from (.sbss2, a local's all-zero initialiser) and its
 * constant pool (.sdata2 0x805FB360-0x805FB380).
 * Boundary: the file starts with its helpers at 0x8048D85C (after _rwObjectHasFrameReleaseFrame)
 * and ends at 0x8049043C, where the GameCube driver's immediate-mode 2D file starts with its own
 * constant pool (0x805FB380): that tail (0x8048F5D0-0x8049043C) was cut into old Game/RwCpp54.
 * The recursive walks are inlined into themselves several levels deep, as in retail; the depth
 * (and, where retail inlined a larger body than GC/2.7's default allows, the size limit) is set
 * per function with #pragma inline_depth/inline_max_size, and the box cut is kept out of
 * automatic inlining (retail calls it). Several helpers take pointers to non-const (the const
 * lever: their loads stay behind the prologue and the stores).
 * Wave 47 (r1): fn_8048F1E4 matches; its two expanded leaf colours come from a static inline copy
 * of fn_8048DAC8 (PalQuantLeafColour) whose channel products each divide by the weight in place
 * (`leaf->r * (1.0f / leaf->weight)`: the channel's load is then numbered ahead of the constant and
 * the weight, as retail colours them) and whose channel integers are declared r, a, b, g, one per
 * line; fn_8048DAC8 itself kept its own spelling (until wave 59: one body, see below).
 * Before wave 58, NonMatching (7 of 21): fn_8048E300 and fn_8048E47C (the box walks). Since wave 43 they compute
 * each box test's four differences into locals and return early when a test fails, which gives
 * retail's branch shape, and take the position as a pointer to non-const, so that it is reloaded
 * behind the recursive call as retail does (probes/RenderWare_RwPaletteQuantize_W43*.py):
 * fn_8048E300 is down to 7 rows (the position's first word and the cell size trade r10/r11),
 * fn_8048E47C to 47 (from 114; the inner test as two nested groups, as retail has it, and
 * `#pragma opt_lifetimes off` around it, but the groups' values take other volatile and saved
 * registers). fn_8048E748 (float registers of the two halves, 45 rows), fn_8048EB24 (116 rows with
 * `#pragma opt_strength_reduction off` around it, 160 without; wave 43's pragma sweep,
 * probes/RenderWare_W43_pragmas_b.py),
 * fn_8048F5D0 (registers, 148 rows), fn_8048FAB0 (99 rows).
 * Wave 51 (R3), link blockers outside the rows: PalQuantLeafAddPixel is `static inline` (as a plain
 * static GC/2.7 also emitted it out of line, 0x128 bytes retail does not have) and fn_804900D4 is
 * global (as a static inline its out-of-line copy went to the end of .text; retail has it ahead of
 * fn_804903F8). Still open: fn_8048F1E4's depth-limited call goes to the out-of-line
 * PalQuantLeafColour (0xDC bytes retail lacks) where retail calls fn_8048DAC8. Calling fn_8048DAC8
 * from fn_8048F1E4 with one body for both: every channel declaration order, scope and type, the
 * reciprocal inline or in a variable, CSE'd conversions and a pragma scoped to the standalone
 * definition leave either fn_8048DAC8 6 rows (g and a trade r4/r6) or fn_8048F1E4 17 or more
 * (probes/RenderWare_RwPaletteQuantize_W51R3*.py); a separate inline walk copy that calls
 * fn_8048DAC8 changes the inlining nesting.
 * Wave 52 (R4): fn_8048E300 with the far corner written `pos[k] + (1 << level) - col0[k]` adds
 * in retail's operand order (add rD,pos,size) but leaves 8 rows: the position's first word and
 * the cell size still trade r10/r11 (colsim: the position's node numbered after the size's) and
 * the second test's first subtraction is scheduled early in r7 (retail r0); a size variable puts
 * the size in a saved register (probes/RenderWare_RwPaletteQuantize_W52R4.py).
 * C, cflags_rw_core (configure.py).
 * Wave 53 (R4): fn_8048E300's position loads are CSE temps numbered from the second test backwards,
 * all below the size; no order or getter changes that (probes/RenderWare_RwPaletteQuantize_W53R4.py).
 * Wave 57 (R4): fn_8048E300 matches. The position's four words and the cell size are locals
 * declared p0, size, p1, p2, p3, so they are numbered p3 < p2 < p1 < size < p0, the order retail
 * colours them in (colsim: any such order below the first test's back-end temporaries); as CSE
 * temps the size always came above the words. The second test computes its first difference last,
 * so that its compare folds into `subf.` before the first scheduling pass, as in retail
 * (probes/RenderWare_RwPaletteQuantize_W57R4.py, L1; L1n with the source order is 2 rows).
 * fn_8048E47C takes the same locals and computes the first difference of its second, third and
 * fourth tests last (retail folds each of those compares before the first scheduling pass: the
 * first and second differences of the third and fourth tests share r0), without wave 43's
 * `#pragma opt_lifetimes off` (retail's differences change registers between the tests): 41 rows
 * (47 before), all registers. colsim finds orders of its nodes that give retail's registers, with
 * the far corners, positions and box corners coloured in that order; the declaration orders of
 * them as locals tried do not give it
 * (probes/RenderWare_RwPaletteQuantize_W57R4e.py).
 * The unit's last @N (.sbss2) is @685 after both changes, @683 before (locals -5 each, the pragma
 * +12; retail @581); symbols.txt keeps retail's names, so nothing is renumbered.
 * Wave 58 (R4): all 21 functions match. fn_8048E47C loads the box corners after the positions,
 * computes the third test's differences 1, 2, 3, 0 and declares a0 apart, between the positions
 * and the box corners (contrived, for the registers). fn_8048E748 takes its upper half from a
 * static inline PalQuantLeafSub (the inverse of fn_8048D9C8; an expansion's locals are numbered
 * above the scalarised struct fields). fn_8048FAB0 shares width, x, height and dst, declared in
 * that order at function level, between its four loops (a variable's later webs are numbered as
 * one group, the groups in reverse first-reference order), each case in a block of its own.
 * fn_8048EB24: palQuantDepth is u32 (so `level - 1 + (8 - palQuantDepth)` is not reassociated),
 * the test is `0 < level`, the colour non-const and strength reduction left on; fn_8048D8A8 scales
 * by leaf->weight without a local. fn_8048F5D0 counts in a local copy of maxColors, sums and
 * indexes the boxes through static inlines PalQuantBoxSum and PalQuantBoxIndex, and fn_8048E300
 * takes an s32 index (probes/RenderWare_RwPaletteQuantize_W58R4*.py).
 * Wave 58 left the link open: fn_8048F1E4's depth-limited call went to the out-of-line
 * PalQuantLeafColour (.text +0xDC) where retail calls fn_8048DAC8; a wrapper
 * `fn_8048DAC8 { PalQuantLeafColour(color, leaf); }` adds a nesting level in fn_8048F1E4 that no
 * inline_depth, inline_max_size or always_inline setting separates, and with one body the
 * standalone and an expansion number declared channel integers in mirror order (W58R4j/k).
 * Wave 59 (R4): Matching, the file links. One body serves fn_8048DAC8 and its copies in
 * fn_8048F1E4 and fn_8048F5D0 (the static inline PalQuantLeafColour is gone): PalQuantLeafColour's
 * float spelling, and the channel integers in a local `int` array. GC/2.7 splits a local aggregate
 * of int members (an array or a struct; not of long: s32 aggregates stay in memory) into scalars
 * numbered by first assignment, the same way in a function and in an expansion, where declared
 * locals are numbered last-declared first in a function and first-declared first in an expansion.
 * A helper inlined into the body (always_inline included) or a one-expression conversion inline
 * numbers right too, but sits one level deeper than fn_8048D85C, so fn_8048F1E4's second copy calls
 * it; dead clears of g, b, a under opt_dead_assignments off scoped to the standalone (the
 * conversions then become later webs) fix its integers but keep c's green and alpha copies and
 * reschedule its floats (26 rows) (probes/RenderWare_RwPaletteQuantize_W59R4.py). The .sdata -4
 * is the padding before RwGameCubeDevice's .sdata (main.dol OK). @N: the 255.99f constant
 * (fn_8048DAC8's first) moves from @69 to @74 (retail @53: the array costs one number per element,
 * the in-place reciprocal one; plain int locals would give @70, r plus a three-element array @73),
 * the last (.sbss2) from @685 to @666 (retail @581: PalQuantLeafColour's definition and uses gone). */
#include "Game/rw/r6.h"

RwFreeList *fn_8047FBD8(s32 entrySize, s32 entriesPerBlock, s32 alignment, u32 hint);
RwBool fn_8047FCDC(RwFreeList *list);

static u32 palQuantDepth = 6;
static u32 palQuantSpread[256];

#define PALQUANTADDRESS(c, shift)                                                                  \
    ((palQuantSpread[(c)->red >> (shift)] << 3) | (palQuantSpread[(c)->green >> (shift)] << 2) |   \
     (palQuantSpread[(c)->blue >> (shift)] << 1) | palQuantSpread[(c)->alpha >> (shift)])

/* Takes the channel weights back out of a colour. */
void fn_8048D85C(RwRGBAReal *color) {
    color->red /= 0.5093697f;
    color->blue /= 0.19420783f;
}

/* An empty leaf. */
void fn_8048D880(rwPalQuantLeaf *leaf) {
    leaf->index = 0;
    leaf->weight = 0.0f;
    leaf->r = 0.0f;
    leaf->g = 0.0f;
    leaf->b = 0.0f;
    leaf->a = 0.0f;
    leaf->var = 0.0f;
}

/* Adds a colour, weighted by the leaf's weight, to a leaf's sums. */
void fn_8048D8A8(rwPalQuantLeaf *leaf, const RwRGBA *color) {
    RwRGBAReal c;

    leaf->var -= (leaf->r * leaf->r + leaf->g * leaf->g + leaf->b * leaf->b + leaf->a * leaf->a) /
                 leaf->weight;
    if (leaf->var < 0.0f) {
        leaf->var = 0.0f;
    }
    c.red = (1.0f / 255.0f) * color->red;
    c.green = (1.0f / 255.0f) * color->green;
    c.blue = (1.0f / 255.0f) * color->blue;
    c.alpha = (1.0f / 255.0f) * color->alpha;
    c.red *= 0.5093697f;
    c.blue *= 0.19420783f;
    c.red *= leaf->weight;
    c.green *= leaf->weight;
    c.blue *= leaf->weight;
    c.alpha *= leaf->weight;
    leaf->r += c.red;
    leaf->g += c.green;
    leaf->b += c.blue;
    leaf->a += c.alpha;
}

/* Merges two leaves; the variance grows by the distance between their means. */
void fn_8048D9C8(rwPalQuantLeaf *dst, rwPalQuantLeaf *a, rwPalQuantLeaf *b) {
    dst->var = a->var + b->var;
    if (a->weight > 0.0f && b->weight > 0.0f) {
        f32 ia = 1.0f / a->weight;
        f32 ib = 1.0f / b->weight;
        RwRGBAReal ca, cb;

        ca.red = a->r * ia;
        ca.green = a->g * ia;
        ca.blue = a->b * ia;
        ca.alpha = a->a * ia;
        cb.red = b->r * ib;
        cb.green = b->g * ib;
        cb.blue = b->b * ib;
        cb.alpha = b->a * ib;
        ca.red -= cb.red;
        ca.green -= cb.green;
        ca.blue -= cb.blue;
        ca.alpha -= cb.alpha;
        dst->var += (ca.red * ca.red + ca.green * ca.green + ca.blue * ca.blue +
                     ca.alpha * ca.alpha) / (ia + ib);
    }
    dst->r = a->r + b->r;
    dst->g = a->g + b->g;
    dst->b = a->b + b->b;
    dst->a = a->a + b->a;
    dst->weight = a->weight + b->weight;
}

/* The colour a leaf stands for. fn_8048F1E4 and fn_8048F5D0 expand it (fn_8048F1E4's deepest copy
 * calls it), so one body serves the function and its copies: the reciprocal is written in each
 * channel's product (each channel's load then comes before the division's, as in the copies), and
 * the channel integers are an int array, which GC/2.7 splits into scalars numbered by first
 * assignment in the function and in an expansion alike (declared int or long locals are numbered
 * last-declared first in a function but first-declared first in an expansion, and an array of long
 * stays in memory; wave 59). */
void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {
    RwRGBAReal c;
    int channel[4];

    c.red = leaf->r * (1.0f / leaf->weight);
    c.green = leaf->g * (1.0f / leaf->weight);
    c.blue = leaf->b * (1.0f / leaf->weight);
    c.alpha = leaf->a * (1.0f / leaf->weight);
    fn_8048D85C(&c);
    channel[0] = (int)(255.99f * c.red);
    channel[1] = (int)(255.99f * c.green);
    channel[2] = (int)(255.99f * c.blue);
    channel[3] = (int)(255.99f * c.alpha);

    color->red = 255;
    if (channel[0] < 255) {
        color->red = channel[0];
    }
    color->green = 255;
    if (channel[1] < 255) {
        color->green = channel[1];
    }
    color->blue = 255;
    if (channel[2] < 255) {
        color->blue = channel[2];
    }
    color->alpha = 255;
    if (channel[3] < 255) {
        color->alpha = channel[3];
    }
}

/* No children yet. */
void fn_8048DBA4(rwPalQuantNode **child) {
    child[0] = NULL;
    child[1] = NULL;
    child[2] = NULL;
    child[3] = NULL;
    child[4] = NULL;
    child[5] = NULL;
    child[6] = NULL;
    child[7] = NULL;
    child[8] = NULL;
    child[9] = NULL;
    child[10] = NULL;
    child[11] = NULL;
    child[12] = NULL;
    child[13] = NULL;
    child[14] = NULL;
    child[15] = NULL;
}

/* The leaf of a colour address, created on the way down. */
#pragma push
#pragma inline_max_size(800)
#pragma inline_depth(3)
rwPalQuantNode *fn_8048DBEC(rwPalQuant *pq, rwPalQuantNode *node, u32 address, s32 depth) {
    if (!depth) {
        return node;
    }
    if (!node->child[address & 0xF]) {
        rwPalQuantNode *child =
            (rwPalQuantNode *)RwEngineInstance->memoryAlloc(pq->cubeFreeList, 0x30411);

        node->child[address & 0xF] = child;
        fn_8048DBA4(child->child);
        if (depth == 1) {
            fn_8048D880(&child->leaf);
        }
    }
    return fn_8048DBEC(pq, node->child[address & 0xF], address >> 4, depth - 1);
}
#pragma pop

/* _rwPalQuantAddImage: every pixel's colour goes to its leaf with the given weight. */
/* A pixel's weighted colour (the bits below the leaf's address) added to its leaf. */
static inline void PalQuantLeafAddPixel(rwPalQuantLeaf *leaf, RwRGBA *color, f32 weight) {
    u8 mask = (1 << (8 - palQuantDepth)) - 1;
    RwRGBAReal c;

    c.red = (1.0f / 255.0f) * (u8)(color->red & mask);
    c.green = (1.0f / 255.0f) * (u8)(color->green & mask);
    c.blue = (1.0f / 255.0f) * (u8)(color->blue & mask);
    c.alpha = (1.0f / 255.0f) * (u8)(color->alpha & mask);
    c.red *= 0.5093697f;
    c.blue *= 0.19420783f;
    leaf->weight += weight;
    leaf->var += weight * (c.red * c.red + c.green * c.green + c.blue * c.blue + c.alpha * c.alpha);
    c.red *= weight;
    c.green *= weight;
    c.blue *= weight;
    c.alpha *= weight;
    leaf->r += c.red;
    leaf->g += c.green;
    leaf->b += c.blue;
    leaf->a += c.alpha;
}

void fn_8048DEB0(rwPalQuant *pq, RwImage *image, f32 weight) {
    s32 width;
    s32 height;
    s32 stride;
    u8 *pixels;
    RwRGBA *palette;

    stride = image->stride;
    pixels = image->cpPixels;
    palette = image->palette;
    height = image->height;
    switch (image->depth) {
    case 4:
    case 8:
        while (height--) {
            u8 *pixel = pixels;

            width = image->width;
            while (width--) {
                RwRGBA *color = &palette[*pixel];
                rwPalQuantNode *node = fn_8048DBEC(pq, pq->root,
                    PALQUANTADDRESS(color, 8 - palQuantDepth), palQuantDepth);

                PalQuantLeafAddPixel(&node->leaf, color, weight);
                pixel++;
            }
            pixels += stride;
        }
        break;
    case 32:
        while (height--) {
            RwRGBA *color = (RwRGBA *)pixels;

            width = image->width;
            while (width--) {
                rwPalQuantNode *node = fn_8048DBEC(pq, pq->root,
                    PALQUANTADDRESS(color, 8 - palQuantDepth), palQuantDepth);

                PalQuantLeafAddPixel(&node->leaf, color, weight);
                color++;
            }
            pixels += stride;
        }
        break;
    }
}

/* Gives every leaf of a box the palette index of the box. */
void fn_8048E300(rwPalQuantNode *node, s32 *pos, s32 level, const rwPalQuantBox *box,
                 s32 index) {
    s32 a0, a1, a2, a3;
    /* Declared in this order: the compiler numbers locals last-declared first, and retail
     * colours the four position words and the size as p3 < p2 < p1 < size < p0 (wave 57). */
    s32 p0, size, p1, p2, p3;

    if (!node) {
        return;
    }
    p0 = pos[0];
    size = 1 << level;
    p1 = pos[1];
    p2 = pos[2];
    p3 = pos[3];
    a0 = p0 + size - box->col0[0];
    a1 = p1 + size - box->col0[1];
    a2 = p2 + size - box->col0[2];
    a3 = p3 + size - box->col0[3];
    if (a0 <= 0 || a1 <= 0 || a2 <= 0 || a3 <= 0) {
        return;
    }
    a1 = p1 - box->col1[1];
    a2 = p2 - box->col1[2];
    a3 = p3 - box->col1[3];
    a0 = p0 - box->col1[0];
    if (a0 >= 0 || a1 >= 0 || a2 >= 0 || a3 >= 0) {
        return;
    }
    if (!level) {
        node->leaf.index = index;
    } else {
        s32 i;

        for (i = 0; i < 16; i++) {
            s32 sub[4];

            sub[0] = pos[0] + (((i >> 3) & 1) << (level - 1));
            sub[1] = pos[1] + (((i >> 2) & 1) << (level - 1));
            sub[2] = pos[2] + (((i >> 1) & 1) << (level - 1));
            sub[3] = pos[3] + ((i & 1) << (level - 1));
            fn_8048E300(node->child[i], sub, level - 1, box, index);
        }
    }
}

/* Sums the leaves of a box. */
void fn_8048E47C(rwPalQuantNode *node, s32 *pos, s32 level, const rwPalQuantBox *box,
                 rwPalQuantLeaf *sum) {
    s32 e0, e1, e2, e3;
    s32 p0, p1, p2, p3;
    /* a0 apart (contrived, for the registers): GC/2.7 then numbers it between the positions
     * and the box's corners, where retail colours the second test's first difference. */
    s32 a0;
    s32 c00, c01, c02, c03;
    s32 c10, c11, c12, c13;
    s32 a1, a2, a3;
    s32 b0, b1, b2, b3;
    s32 d0, d1, d2, d3;

    if (!node) {
        return;
    }
    p0 = pos[0];
    p1 = pos[1];
    p2 = pos[2];
    p3 = pos[3];
    c00 = box->col0[0];
    c01 = box->col0[1];
    c02 = box->col0[2];
    c03 = box->col0[3];
    e0 = p0 + (1 << level);
    e1 = p1 + (1 << level);
    e2 = p2 + (1 << level);
    e3 = p3 + (1 << level);
    b0 = e0 - c00;
    b1 = e1 - c01;
    b2 = e2 - c02;
    b3 = e3 - c03;
    if (b0 <= 0 || b1 <= 0 || b2 <= 0 || b3 <= 0) {
        return;
    }
    c10 = box->col1[0];
    c11 = box->col1[1];
    c12 = box->col1[2];
    c13 = box->col1[3];
    a0 = p0 - c10;
    a1 = p1 - c11;
    a2 = p2 - c12;
    a3 = p3 - c13;
    if (a0 >= 0 || a1 >= 0 || a2 >= 0 || a3 >= 0) {
        return;
    }
    d1 = p1 - c01;
    d2 = p2 - c02;
    d3 = p3 - c03;
    d0 = p0 - c00;
    if (d0 >= 0 && d1 >= 0 && d2 >= 0 && d3 >= 0) {
        a1 = c11 - e1;
        a2 = c12 - e2;
        a3 = c13 - e3;
        a0 = c10 - e0;
        if (a0 >= 0 && a1 >= 0 && a2 >= 0 && a3 >= 0) {
            fn_8048D9C8(sum, sum, &node->leaf);
            return;
        }
    }
    if (level > 0) {
        s32 i;

        for (i = 0; i < 16; i++) {
            s32 sub[4];

            sub[0] = pos[0] + (((i >> 3) & 1) << (level - 1));
            sub[1] = pos[1] + (((i >> 2) & 1) << (level - 1));
            sub[2] = pos[2] + (((i >> 1) & 1) << (level - 1));
            sub[3] = pos[3] + ((i & 1) << (level - 1));
            fn_8048E47C(node->child[i], sub, level - 1, box, sum);
        }
    }
}

/* The other half of a leaf: dst = a - b, its variance less the distance between the means (the
 * inverse of fn_8048D9C8). */
static inline void PalQuantLeafSub(rwPalQuantLeaf *dst, rwPalQuantLeaf *a, rwPalQuantLeaf *b) {
    dst->weight = a->weight - b->weight;
    dst->r = a->r - b->r;
    dst->g = a->g - b->g;
    dst->b = a->b - b->b;
    dst->a = a->a - b->a;
    dst->var = a->var - b->var;
    if (dst->weight > 0.0f && b->weight > 0.0f) {
        f32 ib = 1.0f / b->weight;
        f32 id = 1.0f / dst->weight;
        RwRGBAReal cb, cd;

        cb.red = b->r * ib;
        cb.green = b->g * ib;
        cb.blue = b->b * ib;
        cb.alpha = b->a * ib;
        cd.red = dst->r * id;
        cd.green = dst->g * id;
        cd.blue = dst->b * id;
        cd.alpha = dst->a * id;
        cb.red -= cd.red;
        cb.green -= cd.green;
        cb.blue -= cd.blue;
        cb.alpha -= cd.alpha;
        dst->var -= (cb.red * cb.red + cb.green * cb.green + cb.blue * cb.blue +
                     cb.alpha * cb.alpha) / (ib + id);
    }
}

/* The best cut of a box along one axis: a binary search for the cut that leaves the least
 * variance in the two halves. */
f32 fn_8048E748(rwPalQuantNode *root, rwPalQuantBox *box, s32 axis, s32 *cut,
                rwPalQuantLeaf *whole) {
    rwPalQuantBox half;
    s32 middle;
    s32 first, last;
    s32 range;
    f32 best;

    best = whole->var;
    half = *box;
    first = box->col0[axis];
    last = box->col1[axis];
    while ((range = last - first) > 1) {
        rwPalQuantLeaf lower;
        s32 pos[4];
        rwPalQuantLeaf upper;
        middle = first + (range >> 1);

        half.col1[axis] = middle;
        pos[0] = 0;
        pos[1] = 0;
        pos[2] = 0;
        pos[3] = 0;
        fn_8048D880(&lower);
        fn_8048E47C(root, pos, palQuantDepth, &half, &lower);
        PalQuantLeafSub(&upper, whole, &lower);
        if (0.0f == lower.weight) {
            first = middle;
        } else if (0.0f == upper.weight) {
            last = middle;
        } else {
            if (lower.var + upper.var < best) {
                best = lower.var + upper.var;
                cut[axis] = half.col1[axis];
            }
            if (lower.var < upper.var) {
                first = middle;
            } else {
                last = middle;
            }
        }
    }
    return best;
}

/* Cuts a box in two along the axis whose best cut leaves the least variance. */
#pragma push
#pragma auto_inline off
RwBool fn_8048E988(rwPalQuantNode *root, rwPalQuantLeaf *whole, rwPalQuantBox *box1,
                   rwPalQuantBox *box2) {
    f32 var[4];
    s32 cut[4];
    s32 axis;
    s32 i;

    var[0] = fn_8048E748(root, box1, 0, cut, whole);
    var[1] = fn_8048E748(root, box1, 1, cut, whole);
    var[2] = fn_8048E748(root, box1, 2, cut, whole);
    var[3] = fn_8048E748(root, box1, 3, cut, whole);
    axis = 0;
    for (i = 0; i < 4; i++) {
        if (var[i] < var[axis]) {
            axis = i;
        }
    }
    if (var[axis] < whole->var) {
        *box2 = *box1;
        box1->col1[axis] = box2->col0[axis] = (u8)cut[axis];
        return TRUE;
    }
    return FALSE;
}

#pragma pop
/* The sums of every node from its children, the leaves from their colour address. */
rwPalQuantNode *fn_8048EB24(rwPalQuantNode *node, RwRGBA *color, s32 level) {
    rwPalQuantNode *result = NULL;

    if (node) {
        result = node;
        if (0 < level) {
            s32 i;

            fn_8048D880(&node->leaf);
            for (i = 0; i < 16; i++) {
                RwRGBA sub;
                rwPalQuantNode *child;
                s32 shift = level - 1 + (8 - palQuantDepth);

                sub.red = color->red + (((i >> 3) & 1) << shift);
                sub.green = color->green + (((i >> 2) & 1) << shift);
                sub.blue = color->blue + (((i >> 1) & 1) << shift);
                sub.alpha = color->alpha + ((i & 1) << shift);
                child = fn_8048EB24(node->child[i], &sub, level - 1);
                if (child) {
                    fn_8048D9C8(&node->leaf, &node->leaf, &child->leaf);
                }
            }
        } else {
            fn_8048D8A8(&node->leaf, color);
        }
    }
    return result;
}

/* The number of leaves under a node. */
#pragma push
#pragma inline_depth(8)
int fn_8048EEFC(rwPalQuantNode *node, int level) {
    int i;
    int count = 0;

    if (node) {
        if (level > 0) {
            for (i = 0; i < 16; i++) {
                count += fn_8048EEFC(node->child[i], level - 1);
            }
        } else {
            count = 1;
        }
    }
    return count;
}

#pragma pop
/* Every leaf gets the next palette index and its colour. */
#pragma push
#pragma inline_max_size(800)
#pragma inline_depth(2)
int fn_8048F1E4(rwPalQuantNode *node, RwRGBA *palette, int index, int level) {
    if (node) {
        if (level > 0) {
            s32 i;

            for (i = 0; i < 16; i++) {
                index = fn_8048F1E4(node->child[i], palette, index, level - 1);
            }
        } else {
            fn_8048DAC8(&palette[index], &node->leaf);
            node->leaf.index = index;
            index++;
        }
    }
    return index;
}

#pragma pop
/* The palette index of a colour address: four bits per level (retail inlines the walk into
 * itself eight levels deep). */
#pragma inline_depth(8)
u8 fn_8048F4B4(rwPalQuantNode *node, u32 address, s32 level) {
    if (level == 0) {
        return node->leaf.index;
    }
    return fn_8048F4B4(node->child[address & 0xF], address >> 4, level - 1);
}
#pragma inline_depth(5)

/* Sums a box's leaves into a cleared leaf. */
static inline void PalQuantBoxSum(rwPalQuantNode *root, rwPalQuantBox *box, rwPalQuantLeaf *leaf) {
    s32 pos[4];

    pos[0] = 0;
    pos[1] = 0;
    pos[2] = 0;
    pos[3] = 0;
    fn_8048D880(leaf);
    fn_8048E47C(root, pos, palQuantDepth, box, leaf);
}

/* Gives a box's leaves its palette index. */
static inline void PalQuantBoxIndex(rwPalQuantNode *root, rwPalQuantBox *box, s32 index) {
    s32 pos[4];

    pos[0] = 0;
    pos[1] = 0;
    pos[2] = 0;
    pos[3] = 0;
    fn_8048E300(root, pos, palQuantDepth, box, index);
}

/* _rwPalQuantResolvePalette: up to maxColors colours, every leaf when there are few enough. */
s32 fn_8048F5D0(RwRGBA *palette, s32 maxColors, rwPalQuant *pq) {
    RwRGBA black = {0, 0, 0, 0};
    s32 count = maxColors;
    s32 leaves;
    s32 i;

    fn_8048EB24(pq->root, &black, palQuantDepth);
    for (i = 0; i < count; i++) {
        palette[i].red = 0;
        palette[i].green = 0;
        palette[i].blue = 0;
        palette[i].alpha = 0;
    }
    leaves = fn_8048EEFC(pq->root, palQuantDepth);
    if (leaves <= count) {
        count = leaves;
        fn_8048F1E4(pq->root, palette, 0, palQuantDepth);
    } else {
        pq->Mbox[0].col0[0] = 0;
        pq->Mbox[0].col0[1] = 0;
        pq->Mbox[0].col0[2] = 0;
        pq->Mbox[0].col0[3] = 0;
        pq->Mbox[0].col1[0] = 1 << palQuantDepth;
        pq->Mbox[0].col1[1] = 1 << palQuantDepth;
        pq->Mbox[0].col1[2] = 1 << palQuantDepth;
        pq->Mbox[0].col1[3] = 1 << palQuantDepth;
        PalQuantBoxSum(pq->root, &pq->Mbox[0], &pq->Mvol[0]);
        pq->Mvv[0] = pq->Mvol[0].var;
        for (i = 1; i < count; i++) {
            f32 maxVar = 0.0f;
            s32 next = -1;
            s32 k;

            for (k = 0; k < i; k++) {
                if (pq->Mvv[k] > maxVar) {
                    maxVar = pq->Mvv[k];
                    next = k;
                }
            }
            if (next == -1) {
                break;
            }
            if (fn_8048E988(pq->root, &pq->Mvol[next], &pq->Mbox[next], &pq->Mbox[i])) {
                PalQuantBoxSum(pq->root, &pq->Mbox[next], &pq->Mvol[next]);
                PalQuantBoxSum(pq->root, &pq->Mbox[i], &pq->Mvol[i]);
                pq->Mvv[next] = pq->Mvol[next].var;
                pq->Mvv[i] = pq->Mvol[i].var;
            } else {
                pq->Mvv[next] = 0.0f;
                i--;
            }
        }
        for (i = 0; i < count; i++) {
            PalQuantBoxIndex(pq->root, &pq->Mbox[i], i);
            fn_8048DAC8(&palette[i], &pq->Mvol[i]);
        }
    }
    return count;
}

/* _rwPalQuantMatchImage: each pixel's palette index, two to a byte when packing 4-bit pixels. */
void fn_8048FAB0(u8 *dstPixels, s32 dstStride, s32 dstDepth, RwBool dstPacked, rwPalQuant *pq,
                 RwImage *img) {
    s32 srcStride = img->stride;
    u8 *srcPixels = img->cpPixels;
    /* shared by the four loops, declared in this order (their registers in each loop) */
    u32 width;
    u32 x;
    u32 height;
    u8 *dst;

    if (dstDepth == 4 && dstPacked == TRUE) {
        switch (img->depth) {
        case 4:
        case 8: {
            RwRGBA *palette = img->palette;

            height = img->height;
            while (height--) {
                u8 *src = srcPixels;

                dst = dstPixels;
                width = img->width;
                for (x = 0; x < width; x++) {
                    s32 shift = 8 - palQuantDepth;
                    RwRGBA *color = &palette[*src++];
                    u8 index = fn_8048F4B4(pq->root, PALQUANTADDRESS(color, shift), palQuantDepth);

                    if (x & 1) {
                        *dst = *dst & 0xF;
                        *dst |= (index & 0xF) << 4;
                        dst++;
                    } else {
                        *dst = *dst & 0xF0;
                        *dst |= index & 0xF;
                    }
                }
                srcPixels += srcStride;
                dstPixels += dstStride;
            }
            break;
        }
        case 32: {
            height = img->height;
            while (height--) {
                RwRGBA *color = (RwRGBA *)srcPixels;

                dst = dstPixels;
                width = img->width;
                for (x = 0; x < width; x++) {
                    s32 shift = 8 - palQuantDepth;
                    u32 address = PALQUANTADDRESS(color, shift);
                    u8 index;

                    color++;
                    index = fn_8048F4B4(pq->root, address, palQuantDepth);
                    if (x & 1) {
                        *dst = *dst & 0xF;
                        *dst |= (index & 0xF) << 4;
                        dst++;
                    } else {
                        *dst = *dst & 0xF0;
                        *dst |= index & 0xF;
                    }
                }
                srcPixels += srcStride;
                dstPixels += dstStride;
            }
            break;
        }
        }
    } else {
        switch (img->depth) {
        case 4:
        case 8: {
            RwRGBA *palette = img->palette;

            height = img->height;
            while (height--) {
                u8 *src = srcPixels;

                dst = dstPixels;
                width = img->width;
                while (width--) {
                    s32 shift = 8 - palQuantDepth;
                    RwRGBA *color = &palette[*src++];

                    *dst++ = fn_8048F4B4(pq->root, PALQUANTADDRESS(color, shift), palQuantDepth);
                }
                srcPixels += srcStride;
                dstPixels += dstStride;
            }
            break;
        }
        case 32: {
            height = img->height;
            while (height--) {
                RwRGBA *color = (RwRGBA *)srcPixels;

                dst = dstPixels;
                width = img->width;
                while (width--) {
                    s32 shift = 8 - palQuantDepth;
                    u32 address = PALQUANTADDRESS(color, shift);

                    color++;
                    *dst++ = fn_8048F4B4(pq->root, address, palQuantDepth);
                }
                srcPixels += srcStride;
                dstPixels += dstStride;
            }
            break;
        }
        }
    }
}

/* _rwPalQuantInit: the bit-spreading table, the node free list and an empty root. */
RwBool fn_8048FED8(rwPalQuant *pq) {
    u32 i;
    u32 bit;
    u32 count;
    u32 spread;
    rwPalQuantNode *root;

    count = 1 << palQuantDepth;
    for (i = 0; i < count; i++) {
        spread = 0;
        for (bit = 0; bit < palQuantDepth; bit++) {
            spread |= (i & (1 << bit)) ? (1 << ((palQuantDepth - 1 - bit) * 4)) : 0;
        }
        palQuantSpread[i] = spread;
    }
    pq->cubeFreeList = fn_8047FBD8(sizeof(rwPalQuantNode), 0x400, 4, 0x30411);
    pq->root = (rwPalQuantNode *)RwEngineInstance->memoryAlloc(pq->cubeFreeList, 0x30411);
    root = pq->root;
    for (i = 0; i < 16; i++) {
        root->child[i] = NULL;
    }
    return TRUE;
}

/* Frees a subtree (retail inlines it into itself eight levels deep). */
#pragma inline_depth(8)
void fn_804900D4(rwPalQuant *pq, rwPalQuantNode *node, int level) {
    if (node != NULL) {
        if (level > 0) {
            int i;

            for (i = 0; i < 16; i++) {
                fn_804900D4(pq, node->child[i], level - 1);
            }
        }
        RwEngineInstance->memoryFree(pq->cubeFreeList, node);
    }
}

/* _rwPalQuantTerm. */
void fn_804903F8(rwPalQuant *pq) {
    fn_804900D4(pq, pq->root, palQuantDepth);
    pq->root = NULL;
    fn_8047FCDC(pq->cubeFreeList);
}
#pragma inline_depth(5)
