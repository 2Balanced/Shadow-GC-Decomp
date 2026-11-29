/* RenderWare 3.7 GameCube driver: raster rendering and clearing (0x80497FB4..0x8049952B). The GX
 * set-up for drawing a raster as a textured quad, the raster blit, the driver's RasterRender,
 * RasterRenderFast and RasterRenderScaled, the clear quad and the RasterClear, RasterClearRect and
 * SetRasterContext standard functions. The file owns two pixel-space projections and position
 * matrices and its message and jump table (.data 0x8056EA90..0x8056EBCF), the raster context
 * (.sbss 0x805F1668) and its constants (.sdata2 0x805FB3E0..0x805FB417, which repeat the Im2D
 * file's 0.0, 1.0, 2.0 and -2.0: a pool of its own). Built as C with the driver's flags (-O4,p,
 * no automatic inlining, writable strings).
 *
 * Names are inferred from behaviour; definitions are in retail address order.
 * Shapes that decide the code (wave 42): the render state values are passed as pointers, as
 * RwRenderStateSet takes them (a pointer conditional keeps the blit's filter a branch); the
 * two-halves limit of the blit set-up is the line read into a local and reduced with -=; the
 * depth switch of the clear worker lists 24 (a jump table) and its 4-bit value is
 * ((value << 4 & 0xF0) | (value & 0xF)) & 0xFF. The pool ends in 4 bytes of padding. */
#include <dolphin/types.h>
#include <dolphin/gx.h>
#include <dolphin/gx/GXPrivate.h>
#include "Game/rw/r7.h"

extern RwDlRenderMode *lbl_805F164C;  /* render mode in use (RwGameCubeDevice.c) */
extern RwInt32 lbl_805F15F0;          /* nonzero: the frame is drawn in two halves */
extern RwInt32 lbl_805EDF28;          /* nonzero while the top half is drawn */
extern RwInt32 lbl_805F1648;          /* the line where the two halves meet */
extern RwInt32 lbl_805F15E8;          /* the pixel format GX is set to (RwGameCubeDevice.c) */
extern RwInt32 lbl_805F15E4;          /* the pixel format asked for (RwGameCubeDevice.c) */
extern RwInt32 lbl_805F1658;          /* offset of the driver's data in a raster (RwGameCubeRaster.c) */
extern RwDlRenderState lbl_805E3210;  /* the render state cache (RwGameCubeRenderState.c) */

void *memset(void *dst, int c, unsigned long n);
void *fn_80489118(RwDlRGBA *rgba, RwInt32 pixel, RwInt32 format); /* RwRGBASetFromPixel */
void *fn_80489F70(void *raster, RwUInt32 level, RwInt32 mode);      /* RwRasterLock */
void fn_80489B40(void *raster);                                     /* RwRasterUnlock */
RwBool fn_80497668(RwBool enable);       /* fog on/off */
void fn_80497778(RwInt32 off);           /* the alpha test off/on */
void fn_804978C0(RwInt32 src, RwInt32 dest); /* the blend functions */
RwBool fn_80497474(RwInt32 state, void *param); /* RwRenderStateGet */
RwBool fn_80497904(RwInt32 state, void *value); /* RwRenderStateSet */
void fn_80497804(void);                  /* the current raster's texture on map 0 */

u32 fn_8037F1BC(void); /* VIGetNextField */

/* .sbss: the raster the clear and render functions work on (SetRasterContext). */
RwDlRaster *lbl_805F1668;

/* The pixel-space orthographic projection and the position matrix of the raster blit. */
static f32 sDlBlitProjection[7] = {1.0f, 1.0f, -1.0f, 1.0f, 1.0f, -1.0f, -1.0f};
static Mtx sDlBlitPosMtx = {
    {1.0f, 0.0f, 0.0f, 0.5f},
    {0.0f, 1.0f, 0.0f, 0.5f},
    {0.0f, 0.0f, -1.0f, 0.0f},
};

/* Sets GX up for drawing a raster as a textured quad into a rectangle of the current raster:
 * 16-bit positions and float texture coordinates in vertex format 0, the texture replacing the
 * colour, a viewport over the frame buffer, a scissor box over the rectangle (clipped to the half
 * being drawn in two-halves mode), and the pixel-space projection and position matrix. */
void fn_80497FB4(RwDlRect *rect) {
    RwDlRenderMode *mode;
    GXClearVtxDesc();
    GXSetVtxDesc(9, 1);
    GXSetVtxAttrFmt(0, 9, 0, 3, 0);
    GXSetVtxDesc(0xD, 1);
    GXSetVtxAttrFmt(0, 0xD, 1, 4, 0);
    GXSetNumTexGens(1);
    GXSetTexCoordGen2(0, 1, 4, 0x3C, 0, 0x7D);
    GXSetNumTevStages(1);
    GXSetTevOrder(0, 0, 0, 0xFF);
    GXSetTevOp(0, 3);
    GXSetNumChans(0);
    GXSetChanCtrl(4, 0, 0, 0, 0, 0, 2);
    GXSetChanCtrl(5, 0, 0, 0, 0, 0, 2);
    mode = lbl_805F164C;
    if (mode->gx.field_rendering != 0) {
        GXSetViewportJitter(0.0f, 0.0f, mode->gx.fbWidth, mode->gx.xfbHeight, 0.0f, 1.0f, fn_8037F1BC() ^ 1);
    } else {
        GXSetViewport(0.0f, 0.0f, mode->gx.fbWidth, mode->gx.xfbHeight, 0.0f, 1.0f);
    }
    if (lbl_805F15F0 == 0) {
        GXSetScissor(lbl_805F1668->nOffsetX + rect->x, lbl_805F1668->nOffsetY + rect->y, rect->w, rect->h);
    } else if (lbl_805EDF28 != 0) {
        RwInt32 y = (lbl_805F1668->nOffsetY << 1) + rect->y;
        RwInt32 limit = lbl_805F1648 + 2;
        if (rect->h + y <= limit) {
            GXSetScissor(lbl_805F1668->nOffsetX + rect->x, y, rect->w, rect->h);
        } else if (y > limit) {
            GXSetScissor(0, 0, lbl_805F164C->gx.fbWidth, limit);
        } else {
            GXSetScissor(lbl_805F1668->nOffsetX + rect->x, y, rect->w, limit - y);
        }
        GXSetScissorBoxOffset(0, 0);
    } else {
        RwInt32 y = (lbl_805F1668->nOffsetY << 1) + rect->y;
        RwInt32 limit = lbl_805F1648;

        limit -= 2;
        if (y >= limit) {
            GXSetScissor(lbl_805F1668->nOffsetX + rect->x, y, rect->w, rect->h);
        } else {
            RwInt32 bottom = rect->h + y;
            if (bottom < limit) {
                GXSetScissor(0, limit, lbl_805F164C->gx.fbWidth, lbl_805F1648 + 2);
            } else {
                GXSetScissor(lbl_805F1668->nOffsetX + rect->x, limit, rect->w, bottom - limit);
            }
        }
        GXSetScissorBoxOffset(0, lbl_805F1648 - 2);
    }
    sDlBlitProjection[1] = 2.0f / lbl_805F164C->gx.fbWidth;
    sDlBlitProjection[3] = -2.0f / lbl_805F164C->gx.xfbHeight;
    GXSetProjectionv(sDlBlitProjection);
    GXLoadPosMtxImm(sDlBlitPosMtx, 0);
    GXSetCurrentMtx(0);
}

/* GXPosition2s16, the SDK's vertex writer for 16-bit positions. */
static inline void GXPosition2s16(const s16 x, const s16 y) {
    GXWGFifo.s16 = x;
    GXWGFifo.s16 = y;
}

/* The raster blit: draws a raster (its parent's texture, at the raster's offset in it) as a quad
 * into a rectangle of the current raster. The render states it changes are saved first and put
 * back after; the texture is filtered linearly when the render is scaled, and blended unless the
 * render is a copy. Unscaled, the quad has the raster's own size. */
void fn_80498344(RwDlRaster *raster, RwDlRect *rect, RwBool scaled, RwBool blend) {
    RwDlRaster *parent = raster->parent;
    RwInt32 addressing;
    RwInt32 filter;
    RwInt32 zTest;
    RwInt32 zWrite;
    RwInt32 texture;
    f32 recipWidth;
    f32 recipHeight;
    fn_80497474(0xE, &addressing);
    fn_80497474(9, &filter);
    fn_80497474(3, &zTest);
    fn_80497474(4, &zWrite);
    fn_80497474(1, &texture);
    GXSetCullMode(0);
    if (blend) {
        fn_804978C0(5, 6);
    } else {
        fn_804978C0(2, 1);
    }
    fn_80497904(0xE, (void *)0);
    fn_80497904(9, scaled ? (void *)2 : (void *)1);
    fn_80497904(2, (void *)3);
    fn_80497904(1, (void *)parent);
    fn_80497804();
    fn_80497FB4(rect);
    GXBegin(0x80, 0, 4);
    if (scaled) {
        recipWidth = 1.0f / parent->width;
        recipHeight = 1.0f / parent->height;
        GXPosition2s16(lbl_805F1668->nOffsetX + rect->x, lbl_805F1668->nOffsetY + rect->y);
        GXTexCoord2f32(raster->nOffsetX * recipWidth, raster->nOffsetY * recipHeight);
        GXPosition2s16(lbl_805F1668->nOffsetX + rect->x, lbl_805F1668->nOffsetY + rect->y + rect->h);
        GXTexCoord2f32(raster->nOffsetX * recipWidth, (raster->nOffsetY + raster->height) * recipHeight);
        GXPosition2s16(lbl_805F1668->nOffsetX + rect->x + rect->w, lbl_805F1668->nOffsetY + rect->y + rect->h);
        GXTexCoord2f32((raster->nOffsetX + raster->width) * recipWidth,
                       (raster->nOffsetY + raster->height) * recipHeight);
        GXPosition2s16(lbl_805F1668->nOffsetX + rect->x + rect->w, lbl_805F1668->nOffsetY + rect->y);
        GXTexCoord2f32((raster->nOffsetX + raster->width) * recipWidth, raster->nOffsetY * recipHeight);
    } else {
        recipWidth = 1.0f / parent->width;
        recipHeight = 1.0f / parent->height;
        GXPosition2s16(lbl_805F1668->nOffsetX + rect->x, lbl_805F1668->nOffsetY + rect->y);
        GXTexCoord2f32(raster->nOffsetX * recipWidth, raster->nOffsetY * recipHeight);
        GXPosition2s16(lbl_805F1668->nOffsetX + rect->x, lbl_805F1668->nOffsetY + rect->y + raster->height);
        GXTexCoord2f32(raster->nOffsetX * recipWidth, (raster->nOffsetY + raster->height) * recipHeight);
        GXPosition2s16(lbl_805F1668->nOffsetX + rect->x + raster->width,
                       lbl_805F1668->nOffsetY + rect->y + raster->height);
        GXTexCoord2f32((raster->nOffsetX + raster->width) * recipWidth,
                       (raster->nOffsetY + raster->height) * recipHeight);
        GXPosition2s16(lbl_805F1668->nOffsetX + rect->x + raster->width, lbl_805F1668->nOffsetY + rect->y);
        GXTexCoord2f32((raster->nOffsetX + raster->width) * recipWidth, raster->nOffsetY * recipHeight);
    }
    GXSetCullMode(lbl_805E3210.cullMode - 1);
    fn_804978C0(lbl_805E3210.srcBlend, lbl_805E3210.destBlend);
    fn_80497904(0xE, (void *)addressing);
    fn_80497904(9, (void *)filter);
    fn_80497904(3, (void *)zTest);
    fn_80497904(4, (void *)zWrite);
    fn_80497904(1, (void *)texture);
}

/* Draws a raster into the current one (RwRasterRender and its variants): only into a camera
 * raster, from a normal, texture or camera texture raster; the rectangle's size is the
 * raster's own unless the render is scaled. */
RwBool fn_804988D4(RwDlRaster *raster, RwDlRect *rect, RwBool scaled, RwBool blend) {
    RwDlRect r;
    r.x = rect->x;
    r.y = rect->y;
    if (scaled) {
        r.w = rect->w;
        r.h = rect->h;
    } else {
        r.w = raster->width;
        r.h = raster->height;
    }
    switch (lbl_805F1668->cType) {
    case 0:
    case 4:
    case 5:
        switch (raster->cType) {
        case 0:
        case 1:
        case 2:
        case 4:
        case 5:
            RW_ERROR_STRING(2, "SRC, DST Raster render combination not supported");
            return 0;
        }
        break;
    case 2:
        switch (raster->cType) {
        case 0:
        case 4:
        case 5:
            fn_80498344(raster, &r, scaled, blend);
            break;
        case 1:
        case 2:
            RW_ERROR_STRING(2, "SRC, DST Raster render combination not supported");
            return 0;
        }
        break;
    default:
        RW_ERROR_STRING(2, "SRC, DST Raster render combination not supported");
        return 0;
    }
    return 1;
}

/* Driver standard functions RasterRender, RasterRenderFast and RasterRenderScaled. */
RwBool fn_80498A4C(void *out, void *inOut, RwInt32 num) {
    return fn_804988D4((RwDlRaster *)out, (RwDlRect *)inOut, 0, 1);
}

RwBool fn_80498A74(void *out, void *inOut, RwInt32 num) {
    return fn_804988D4((RwDlRaster *)out, (RwDlRect *)inOut, 0, 0);
}

RwBool fn_80498A9C(void *out, void *inOut, RwInt32 num) {
    return fn_804988D4((RwDlRaster *)out, (RwDlRect *)inOut, 1, 1);
}

/* The pixel-space orthographic projection and the position matrix of the clear quad. */
static f32 sDlClearProjection[7] = {1.0f, 1.0f, -1.0f, 1.0f, 1.0f, -1.0f, -1.0f};
static Mtx sDlClearPosMtx = {
    {1.0f, 0.0f, 0.0f, 0.5f},
    {0.0f, 1.0f, 0.0f, 0.5f},
    {0.0f, 0.0f, -1.0f, 0.0f},
};

/* Sets GX up for the clear quad: float positions in vertex format 0 coloured by the material
 * colour, and a viewport, scissor box and projection over the raster being cleared - a camera
 * texture's own 640x528 buffer in its pixel format, otherwise the frame buffer (clipped to the
 * half being drawn in two-halves mode). */
void fn_80498AC4(RwDlRaster *raster) {
    RwDlRenderMode *mode;
    GXClearVtxDesc();
    GXSetVtxDesc(9, 1);
    GXSetVtxAttrFmt(0, 9, 1, 4, 0);
    GXSetNumTexGens(0);
    GXSetNumTevStages(1);
    GXSetTevOrder(0, 0xFF, 0xFF, 4);
    GXSetTevOp(0, 4);
    GXSetNumChans(1);
    GXSetChanCtrl(4, 0, 0, 0, 0, 0, 2);
    GXSetChanCtrl(5, 0, 0, 0, 0, 0, 2);
    if (raster->cType == 5) {
        if (((RwDlRasterExt *)((u8 *)raster->parent + lbl_805F1658))->flags & 1) {
            if (lbl_805F15E4 != 1) {
                GXSetPixelFmt(1, 0);
                lbl_805F15E8 = 1;
            }
        } else if (lbl_805F15E4 != 0) {
            GXSetPixelFmt(0, 0);
            lbl_805F15E8 = 0;
        }
        GXSetViewport(0.0f, 0.0f, 640.0f, 528.0f, 0.0f, 1.0f);
        GXSetScissor(0, 0, 640, 528);
        sDlClearProjection[1] = 2.0f / 639.0f;
        sDlClearProjection[3] = -2.0f / 527.0f;
    } else {
        if (lbl_805F15E8 != lbl_805F15E4) {
            GXSetPixelFmt(lbl_805F15E4, 0);
            lbl_805F15E8 = lbl_805F15E4;
        }
        mode = lbl_805F164C;
        if (mode->gx.field_rendering != 0) {
            GXSetViewportJitter(0.0f, 0.0f, mode->gx.fbWidth, mode->gx.xfbHeight, 0.0f, 1.0f, fn_8037F1BC() ^ 1);
        } else {
            GXSetViewport(0.0f, 0.0f, mode->gx.fbWidth, mode->gx.xfbHeight, 0.0f, 1.0f);
        }
        if (lbl_805F15F0 == 0) {
            GXSetScissor(0, 0, lbl_805F164C->gx.fbWidth, lbl_805F164C->gx.xfbHeight);
        } else if (lbl_805EDF28 != 0) {
            GXSetScissor(0, 0, lbl_805F164C->gx.fbWidth, lbl_805F1648 + 2);
            GXSetScissorBoxOffset(0, 0);
        } else {
            GXSetScissor(0, lbl_805F1648 - 2, lbl_805F164C->gx.fbWidth, lbl_805F1648 + 2);
            GXSetScissorBoxOffset(0, lbl_805F1648 - 2);
        }
        sDlClearProjection[1] = 2.0f / lbl_805F164C->gx.fbWidth;
        sDlClearProjection[3] = -2.0f / lbl_805F164C->gx.xfbHeight;
    }
    GXSetProjectionv(sDlClearProjection);
    GXLoadPosMtxImm(sDlClearPosMtx, 0);
    GXSetCurrentMtx(0);
}

/* Clears a rectangle of a raster by drawing the clear quad: in the colour (clear mode 1), and/or
 * in depth (mode 2: the Z test always passes and Z is written; with no colour to clear, colour
 * writes are off), with blending, culling and fog off; the cached render state is put back
 * after. */
void fn_80498E08(RwDlRaster *raster, RwDlRect *rect, RwDlRGBA *color, RwInt32 clearMode) {
    RwBool fog = 0;
    GXColor c;
    if (clearMode & 1) {
        c.r = color->red;
        c.g = color->green;
        c.b = color->blue;
        c.a = color->alpha;
        if (clearMode & 2) {
            GXSetZMode(1, 7, 1);
        } else {
            GXSetZMode(1, 7, 0);
        }
    } else if (clearMode & 2) {
        c.r = 0;
        c.g = 0;
        c.b = 0;
        c.a = 0xFF;
        GXSetZMode(1, 7, 1);
        GXSetColorUpdate(0);
    } else {
        return;
    }
    GXSetChanMatColor(4, c);
    GXSetBlendMode(1, 1, 0, 0);
    GXSetCullMode(0);
    fn_80497778(1);
    if (lbl_805E3210.fogEnabled) {
        fn_80497668(0);
        fog = 1;
    }
    fn_80498AC4(raster);
    GXBegin(0x80, 0, 4);
    GXPosition3f32(rect->x, rect->y, 0.99999994f);
    GXPosition3f32(rect->x, rect->y + rect->h, 0.99999994f);
    GXPosition3f32(rect->x + rect->w, rect->y + rect->h, 0.99999994f);
    GXPosition3f32(rect->x + rect->w, rect->y, 0.99999994f);
    if (fog) {
        fn_80497668(1);
    }
    fn_804978C0(lbl_805E3210.srcBlend, lbl_805E3210.destBlend);
    GXSetZMode(1, lbl_805E3210.zFunc, lbl_805E3210.zWrite);
    GXSetCullMode(lbl_805E3210.cullMode - 1);
    GXSetColorUpdate(1);
}

/* RasterClearRect's worker: clears a rectangle of the current raster to a pixel value - a camera
 * raster with the clear quad in the value's colour, a Z raster with a depth-only clear quad, and a
 * normal or texture raster in memory, locked for the time (with one memset when the rectangle is
 * the whole raster and the value is 0 or -1). */
RwBool fn_804990D4(RwDlRaster *raster, RwDlRect *rect, RwInt32 value) {
    RwBool locked;
    switch (lbl_805F1668->cType) {
    case 2: {
        RwDlRGBA color;
        fn_80489118(&color, value, RW_RASTER_FORMAT(lbl_805F1668));
        rect->x += lbl_805F1668->nOffsetX;
        rect->y += lbl_805F1668->nOffsetY;
        fn_80498E08(raster, rect, &color, 1);
        break;
    }
    case 1:
        rect->x += lbl_805F1668->nOffsetX;
        rect->y += lbl_805F1668->nOffsetY;
        fn_80498E08(raster, rect, NULL, 2);
        break;
    case 0:
    case 4:
    case 5:
        locked = 0;
        if (lbl_805F1668->parent == lbl_805F1668 && lbl_805F1668->nOffsetX == 0 &&
            lbl_805F1668->nOffsetY == 0 && lbl_805F1668->width == rect->w &&
            lbl_805F1668->height == rect->h) {
            if (!(lbl_805F1668->privateFlags & 4)) {
                locked = 1;
                fn_80489F70(lbl_805F1668, 0, 9);
            }
            if (value == 0 || value == -1) {
                memset(lbl_805F1668->cpPixels, value, lbl_805F1668->stride * lbl_805F1668->height);
                if (locked) {
                    fn_80489B40(lbl_805F1668);
                }
                return 1;
            }
        } else if (!(lbl_805F1668->privateFlags & 4)) {
            locked = 1;
            fn_80489F70(lbl_805F1668, 0, 3);
        }
        switch (lbl_805F1668->depth) {
        case 4: {
            RwInt32 y;
            value = ((value << 4 & 0xF0) | (value & 0xF)) & 0xFF;
            for (y = 0; y < rect->h; y++) {
                memset(lbl_805F1668->cpPixels + lbl_805F1668->stride * (rect->y + y) + (rect->x >> 1), value,
                       rect->w >> 1);
            }
            break;
        }
        case 8: {
            RwInt32 y;
            value = (RwUInt8)value;
            for (y = 0; y < rect->h; y++) {
                memset(lbl_805F1668->cpPixels + lbl_805F1668->stride * (rect->y + y) + rect->x, value, rect->w);
            }
            break;
        }
        case 16: {
            RwInt32 y;
            RwUInt16 value16 = value;
            for (y = 0; y < rect->h; y++) {
                RwUInt16 *pixel =
                    (RwUInt16 *)(lbl_805F1668->cpPixels + lbl_805F1668->stride * (rect->y + y) + rect->x * 2);
                RwInt32 x;
                for (x = 0; x < rect->w; x++) {
                    *pixel++ = value16;
                }
            }
            break;
        }
        case 32: {
            RwInt32 y;
            for (y = 0; y < rect->h; y++) {
                RwUInt32 *pixel =
                    (RwUInt32 *)(lbl_805F1668->cpPixels + lbl_805F1668->stride * (rect->y + y) + rect->x * 4);
                RwInt32 x;
                for (x = 0; x < rect->w; x++) {
                    *pixel++ = value;
                }
            }
            break;
        }
        case 24:
        default:
            RW_ERROR(0x8000000C);
            break;
        }
        if (locked) {
            fn_80489B40(lbl_805F1668);
        }
        break;
    default:
        RW_ERROR(0x8000000D);
        return 0;
    }
    return 1;
}

/* Driver standard function RasterClearRect: clears a rectangle of the current raster. */
RwBool fn_804994B8(void *out, void *inOut, RwInt32 num) {
    return fn_804990D4(lbl_805F1668, inOut, num);
}

/* Driver standard function RasterClear: clears the whole current raster. */
RwBool fn_804994DC(void *out, void *inOut, RwInt32 num) {
    RwDlRect rect;
    rect.x = 0;
    rect.y = 0;
    rect.w = lbl_805F1668->width;
    rect.h = lbl_805F1668->height;
    return fn_804990D4(lbl_805F1668, &rect, num);
}

/* Driver standard function SetRasterContext: sets the current raster. */
RwBool fn_80499520(void *out, void *inOut, RwInt32 num) {
    lbl_805F1668 = (RwDlRaster *)inOut;
    return 1;
}
