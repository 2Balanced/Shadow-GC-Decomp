/* RenderWare core: image resampling (0x8048A178-0x8048ADE0).
 * The mean colour of one row span and of a block of rows of a 32-bit image, RwImageResample and
 * RwImageCreateResample (which converts a source of another depth first and inlines the
 * resample). The file owns its constant pool (.sdata2 0x805FB328-0x805FB358).
 * Boundary: the frame hierarchy sync after 0x8048ADE0 uses no constants; the 1.0f at 0x805FB358
 * is the texture module's (this pool already has one at 0x805FB330).
 * fn_8048A178 matches with the pixel address formed before the span ends (x0 >> 16 written in
 * place) and each partial pixel converted before its weight (wave 42,
 * probes/RenderWare_RwImageResample_W42.py: every order of the four prologue statements).
 * NonMatching: fn_8048A790 (29 rows, saved registers only): retail's span ends are written
 * srcY + yStep - 1 (GC/2.7 turns that into retail's addi/add; srcY + (yStep - 1) is reassociated),
 * and the outer locals take retail's registers in this declaration order, but retail colours both
 * parameters before the four row locals, which no order of the 34560 declaration orders, scopes,
 * store forms, strength-reduced spellings or inlined row helpers tried in wave 42 does
 * (probes/RenderWare_RwImageResample_W42b.py); fn_8048A96C (RwImageCreateResample, 108 rows)
 * inlines RwImageResample twice and differs where that does (retail also reorders the flag update
 * in its inlined copies).
 * Wave 51 (R3, alloctrace/colsim): retail's order needs the four row locals pushed in the first
 * colouring pass, before the parameters. Writing the body as a static inline function that
 * fn_8048A790 returns turns the parameters and locals into expansion locals, numbered in
 * declaration order: with the outer locals declared destHeight, destWidth, yStep, srcY, xStep, y
 * and the row locals pixel, x, srcYEnd, srcX the parameters and outer locals take retail's
 * registers and only the row locals are left (19 rows): pixel's degree (27) is the only one under
 * 29, so it is pushed first and coloured last (r20) where retail has r23; srcX would need two
 * neighbours fewer (probes/RenderWare_RwImageResample_W51R3*.py). Not applied: it takes
 * fn_8048A96C from 108 rows to 151.
 * Wave 52 (R4): the inline body is not retail's shape either: it starts the column loop with a
 * copied zero (`li srcX,0; mr x,srcX`), which GC/2.7 gives only for an expanded loop, and retail's
 * standalone function has two `li` (its copies inside fn_8048A96C do have the `mr`). Traced in the
 * plain function: the row locals are v34 srcX, v35 x, v36 srcYEnd, v37 pixel, exactly retail's
 * r20..r23 if all four were pushed in the first simplify pass (after the parameters, which go in
 * the second). Pixel (27 neighbours) is; srcX would be with one neighbour fewer (29 -> 28), and
 * x and srcYEnd would then follow. srcX's extra neighbours are the row address's terms (the
 * cpPixels load and the stride product), live when the first scheduling pass puts its `li` in the
 * multiply's latency slots; a variable reused for those terms, parameter copies (propagated
 * away, or extra code under opt_propagation off) and pointer spellings change nothing
 * (probes/RenderWare_RwImageResample_W52R4*.py). C, cflags_rw_core (configure.py).
 * Wave 53 (R4): one byte variable for the four conversions under opt_lifetimes off is numbered as a
 * declared local and renumbers the row locals (probes/RenderWare_RwImageResample_W53R4.py).
 * Wave 54 (R4): fn_8048A790 MATCHES. Retail pushes the four row locals in the first colouring pass
 * but xStep/yStep (30 neighbours) only after the parameters, so the row locals are declared first
 * (numbered above the outer locals, visited after them) and a short-lived declared local below
 * srcX, the row base `base` kept by `#pragma opt_propagation off`, is pushed first and takes srcX
 * to 28 neighbours; the source height as a declared local (numbered below the temporaries) gives
 * the prologue's volatile registers (probes/RenderWare_RwImageResample_W54R4c..e.py).
 * fn_8048A96C (30 rows, saved registers of the depth-32 copy only): a load through the function's
 * own const-pointer PARAMETER gets no memory edge, through any local (const or not), global or
 * cast it is pinned behind the flag store, so the converted image's copy needed the source's width
 * and height read into declared locals ahead of the flag update (61 -> 30 rows,
 * probes/RenderWare_RwImageResample_W54R4g..i.py). colsim (autowant --greedy) then wants the
 * converted copy's pixel and srcYEnd numbered with the caller's locals (v61 -> 32.3, v62 -> 35.31);
 * the calls' statement forms and nesting and block-local row variables leave it (W54R4j, k).
 * Wave 55 (R4): the unit LINKS. Retail's copies in fn_8048A96C number the row pointer and the
 * span end below both expansions' locals: written as row[x * 4 + i] (a strength-reduced pointer)
 * and srcY + yStep - 1 in the call (a temporary hoisted out of the column loop) they match
 * (W55R4.py). The standalone function then needs one more low-numbered node next to srcX
 * (colsim: the cpPixels load or a converted byte as a declared local), which no block local,
 * kept copy or pragma gives without opt_propagation off, and that breaks the pointer's start
 * (W55R4b.py); so fn_8048A96C calls the inlined form as a source-only static inline. */
#include "Game/rw/r6.h"

RwImage *fn_80487D08(s32 width, s32 height, s32 depth);
RwBool fn_80487DB0(RwImage *image);
RwImage *fn_80487E18(RwImage *image);
RwImage *fn_80487F50(RwImage *image);
RwImage *fn_804893B8(RwImage *dst, const RwImage *src);


#define RGBAREALFROMPIXEL(o, p)                                                                    \
    do {                                                                                           \
        (o).red = (1.0f / 255.0f) * (f32)(p)[0];                                                      \
        (o).green = (1.0f / 255.0f) * (f32)(p)[1];                                                    \
        (o).blue = (1.0f / 255.0f) * (f32)(p)[2];                                                     \
        (o).alpha = (1.0f / 255.0f) * (f32)(p)[3];                                                    \
    } while (0)

#define RGBAREALSCALE(o, s)                                                                        \
    do {                                                                                           \
        (o).red *= (s);                                                                            \
        (o).green *= (s);                                                                          \
        (o).blue *= (s);                                                                           \
        (o).alpha *= (s);                                                                          \
    } while (0)

#define RGBAREALADD(o, a)                                                                          \
    do {                                                                                           \
        (o).red = (o).red + (a).red;                                                               \
        (o).green = (o).green + (a).green;                                                         \
        (o).blue = (o).blue + (a).blue;                                                            \
        (o).alpha = (o).alpha + (a).alpha;                                                         \
    } while (0)

/* The mean colour of one row of a 32-bit image between two 16.16 x positions, end pixels
 * weighted by how much of them the span covers. */
void fn_8048A178(const RwImage *image, s32 x0, s32 x1, s32 y, RwRGBAReal *out) {
    f32 width = (f32)(x1 - x0) * (1.0f / 65536.0f);
    const u8 *pixel = image->cpPixels + (y >> 16) * image->stride + (x0 >> 16) * 4;
    s32 first = x0 >> 16;
    s32 last = x1 >> 16;

    if (first == last) {
        RGBAREALFROMPIXEL(*out, pixel);
        RGBAREALSCALE(*out, width);
    } else {
        s32 pos = (first + 1) << 16;
        f32 weight;
        RwRGBAReal color;
        s32 i;

        RGBAREALFROMPIXEL(*out, pixel);
        weight = (f32)(pos - x0) * (1.0f / 65536.0f);
        RGBAREALSCALE(*out, weight);
        pixel += 4;
        for (i = pos >> 16; i != last; i++) {
            RGBAREALFROMPIXEL(color, pixel);
            RGBAREALADD(*out, color);
            pixel += 4;
            pos += 0x10000;
        }
        RGBAREALFROMPIXEL(color, pixel);
        weight = (f32)(x1 - pos) * (1.0f / 65536.0f);
        RGBAREALSCALE(color, weight);
        RGBAREALADD(*out, color);
    }
    width = 1.0f / width;
    RGBAREALSCALE(*out, width);
}

/* The mean colour of a block of rows between two 16.16 y positions. */
void fn_8048A50C(const RwImage *image, s32 x0, s32 x1, s32 y0, s32 y1, RwRGBAReal *out) {
    f32 height = (f32)(y1 - y0) * (1.0f / 65536.0f);
    s32 first = y0 >> 16;
    s32 last = y1 >> 16;

    if (first == last) {
        fn_8048A178(image, x0, x1, y0, out);
        RGBAREALSCALE(*out, height);
    } else {
        s32 pos = (first + 1) << 16;
        RwRGBAReal row;
        f32 weight;

        fn_8048A178(image, x0, x1, y0, out);
        weight = (f32)(pos - y0) * (1.0f / 65536.0f);
        RGBAREALSCALE(*out, weight);
        for (first = pos >> 16; first != last; first++) {
            fn_8048A178(image, x0, x1, pos, &row);
            pos += 0x10000;
            out->red = row.red + out->red;
            out->green = row.green + out->green;
            out->blue = row.blue + out->blue;
            out->alpha = row.alpha + out->alpha;
        }
        fn_8048A178(image, x0, x1, pos, &row);
        weight = (f32)(y1 - pos) * (1.0f / 65536.0f);
        RGBAREALSCALE(row, weight);
        RGBAREALADD(*out, row);
    }
    height = 1.0f / height;
    RGBAREALSCALE(*out, height);
}

/* RwImageResample: each destination pixel is the mean of the source area it covers. The row base
 * and the source's width and height are kept as locals (opt_propagation off) for retail's registers
 * and schedule; see the file comment. */
#pragma opt_propagation off
RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {
    u8 *pixel;
    s32 srcYEnd;
    s32 x;
    s32 srcX;
    s32 y;
    s32 xStep;
    s32 srcY;
    s32 yStep;
    s32 destWidth;
    s32 destHeight;
    u8 *base;
    s32 width;
    s32 height;
    RwRGBAReal color;

    destWidth = destImage->width;
    destHeight = destImage->height;
    srcY = 0;
    width = sourceImage->width;
    height = sourceImage->height;
    destImage->flags |= sourceImage->flags & 2;
    xStep = 65536.0f * ((f32)width / (f32)destWidth);
    yStep = 65536.0f * ((f32)height / (f32)destHeight);
    for (y = 0; y < destHeight; y++) {
        base = destImage->cpPixels;
        pixel = base + destImage->stride * y;
        srcYEnd = srcY + yStep - 1;
        srcX = 0;
        for (x = 0; x < destWidth; x++) {
            fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcYEnd, &color);
            srcX += xStep;
            pixel[0] = 255.0f * color.red + 0.5f;
            pixel[1] = 255.0f * color.green + 0.5f;
            pixel[2] = 255.0f * color.blue + 0.5f;
            pixel[3] = 255.0f * color.alpha + 0.5f;
            pixel += 4;
        }
        srcY += yStep;
    }
    return destImage;
}
#pragma opt_propagation reset

/* RwImageResample as RwImageCreateResample inlines it. Retail's two copies there number the
 * row pointer and the span end as optimizer temporaries (the row written as row[x * 4 + i], a
 * strength-reduced pointer, and the span end an expression hoisted out of the column loop),
 * while the standalone function above numbers them as declared locals; no single body found
 * gives both (wave 55, probes/RenderWare_RwImageResample_W55R4*.py), so the inlined form is
 * written out here. Source-only helper: never emitted. */
static inline RwImage *resample_inline(RwImage *destImage, const RwImage *sourceImage) {
    u8 *row;
    s32 x;
    s32 srcX;
    s32 y;
    s32 xStep;
    s32 srcY;
    s32 yStep;
    s32 destWidth;
    s32 destHeight;
    s32 width;
    s32 height;
    RwRGBAReal color;

    destWidth = destImage->width;
    destHeight = destImage->height;
    srcY = 0;
    width = sourceImage->width;
    height = sourceImage->height;
    destImage->flags |= sourceImage->flags & 2;
    xStep = 65536.0f * ((f32)width / (f32)destWidth);
    yStep = 65536.0f * ((f32)height / (f32)destHeight);
    for (y = 0; y < destHeight; y++) {
        row = destImage->cpPixels + destImage->stride * y;
        srcX = 0;
        for (x = 0; x < destWidth; x++) {
            fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcY + yStep - 1, &color);
            srcX += xStep;
            row[x * 4 + 0] = 255.0f * color.red + 0.5f;
            row[x * 4 + 1] = 255.0f * color.green + 0.5f;
            row[x * 4 + 2] = 255.0f * color.blue + 0.5f;
            row[x * 4 + 3] = 255.0f * color.alpha + 0.5f;
        }
        srcY += yStep;
    }
    return destImage;
}

/* RwImageCreateResample: the source is copied to 32 bits first when it has another depth. */
RwImage *fn_8048A96C(const RwImage *srcImage, s32 width, s32 height) {
    RwImage *dstImage = fn_80487D08(width, height, 32);

    if (!dstImage) {
        return NULL;
    }
    if (!fn_80487E18(dstImage)) {
        fn_80487DB0(dstImage);
        return NULL;
    }
    if (srcImage->depth != 32) {
        RwImage *tmpImage = fn_80487D08(srcImage->width, srcImage->height, 32);

        if (!tmpImage) {
            fn_80487F50(dstImage);
            fn_80487DB0(dstImage);
            return NULL;
        }
        if (!fn_80487E18(tmpImage)) {
            fn_80487DB0(tmpImage);
            fn_80487F50(dstImage);
            fn_80487DB0(dstImage);
            return NULL;
        }
        fn_804893B8(tmpImage, srcImage);
        if (!resample_inline(dstImage, tmpImage)) {
            fn_80487F50(tmpImage);
            fn_80487DB0(tmpImage);
            fn_80487F50(dstImage);
            fn_80487DB0(dstImage);
            return NULL;
        }
        fn_80487F50(tmpImage);
        fn_80487DB0(tmpImage);
    } else if (!resample_inline(dstImage, srcImage)) {
        fn_80487F50(dstImage);
        fn_80487DB0(dstImage);
        return NULL;
    }
    return dstImage;
}
