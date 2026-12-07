/* RenderWare 2D toolkit (Rt2d): fonts, 0x80470AC4..0x80473E9C. Reading a font from a metrics
 * file (name.met along the font path: METRICS1 and METRICS2 bitmap fonts, METRICS3 outline fonts
 * made of paths) or a stream, showing and measuring strings, the list of fonts read so far, and
 * the module's open and close. The functions are the toolkit's font API, kept under their fn_
 * names (the descriptions say which API function each one is): the game reads, shows, measures
 * and destroys fonts, and sets their path and texture dictionary.
 *
 * Source file: its own .sdata2 pool (0x805FB230..0x805FB250; it repeats the brush file's 0.0f),
 * .data (0x8056DCE8..0x8056DD68: the metrics parsers' format strings and the three header
 * lines), .sdata (0x805EDDF8..0x805EDE50: the short strings, the two free lists' parameters,
 * "fonts\\", ".met" and "r"), .bss (0x805E1908..0x805E1950: the two free lists) and .sbss
 * (0x805F1538: the module's open flag). Every function from 0x80470AC4 to 0x80473E8C reads or
 * writes the font members of the toolkit's globals (lbl_805E1950, which the device file after
 * this one defines as the first object of its .bss): fn_80473E8C sets the texture dictionary
 * the readers use. The device file starts with the camera hook fn_80473E9C and pools its
 * constants from 0x805FB250. Old units Game/RwCpp35 (end), RwCpp36 and RwCpp37 (first part).
 *
 * Built as C with CodeWarrior GC 1.3.2, -O4,p, no stmw/lmw, with writable strings
 * (cflags_rw_132_sdata: retail keeps the literals in .data and .sdata).
 * Matching: fn_80470AC4 (wave 43: the string cursor is taken from the parameter inside the
 * font test, after the flag set-up, which puts its prologue move first), fn_80472C14,
 * fn_80473118, fn_80473260, fn_80473460, fn_80473528, fn_8047353C, fn_80473584, fn_804736CC,
 * fn_80473CE0, fn_80473D10, fn_80473D38, fn_80473E8C, fn_80472A60 (wave 46).
 * Wave 43 wrote the three missing readers and the bitmap show function (probes/
 * RenderWare_Rt2dFont_W43*.py record the shapes tried). Under GC 1.3.2 the saved registers
 * follow the declaration order of the locals, and two levers came out of the readers: the new
 * glyph taken with a post-increment (glyphs[numGlyphs++]) gives retail's two induction
 * registers for the glyph array, and the capacity step written ahead of the memset of the new
 * glyphs is scheduled before the call, as retail has it; the code list's size is signed.
 * Left: fn_80470C54 (98.8%: the float registers of three of its four shaded vertices; its
 * colour is four products, four sums and a (u8)(RwInt32) conversion, the flat colour an inline
 * byte copy that loads before it stores), fn_804724AC (METRICS3, 99.7%: the path and the glyph
 * array trade r17/r18), fn_8047149C (METRICS1, 99.4%: scratch registers of the image path and
 * the new code list), fn_80471A54 (METRICS2, 83%: a draft with retail's control flow; retail
 * spills a dozen values to the stack and does not hoist the cell's bottom edge),
 * fn_80471300 (its fill loop's bound is the count, kept across the allocation; wave 46, 24 rows
 * to 12 with the bound `num`, the width as `range + 1` and a climbed declaration order,
 * probes/RenderWare_Rt2dFont_W46c.py: retail still forms the unrolled count from the range,
 * `range - 7`, where this forms `num - 8`, and has the count and range in r31/r27 swapped),
 * and fn_804737E4 (the path cursor and the file trade registers with the globals' base).
 * Wave 46: fn_80472A60 matches with its texture loop written over a declared pointer that walks
 * from the font (`slot[0x14 / 4]`, declared ahead of the counter; probes/RenderWare_Rt2dFont_W46.py):
 * GC 1.3.2's own strength-reduced pointer for `font->texture[i]` is coloured ahead of the counter. The scoped optimizer pragmas
 * (opt_common_subs, opt_loop_invariants, opt_lifetimes, ...; probes/RenderWare_W43_pragmas.py)
 * change none of these for the better.
 * Wave 50 (R2): tools/alloctrace.py, colsim/autowant and tools/schedtrace.py now read GC 1.3.2
 * too (its Coloring.c and Scheduler.c are 2.7's code at other addresses). The four helpers are
 * `static inline`: GC 1.3.2 emitted a plain static function out of line as well as inlining it
 * (1068 bytes of .text retail does not have). fn_804724AC and fn_8047149C match: locals are
 * numbered in reverse declaration order, block locals below the function's, and the new code
 * list (and its size) had to be function-level locals declared where retail's colouring order
 * puts them (fn_804724AC: ahead of the glyph array; fn_8047149C: in the places of the texture and
 * the result, which move to the end of the list). fn_80471300 is at 2 rows with no range or
 * count variable at all (`highest - lowest + 1` written out in the allocation, the fill loop's
 * bound and the wide count: the unroller then forms `range - 7` and the CSE keeps the count):
 * left, the globals' lis takes r3 where retail's takes r4 (retail's lis must interfere with the
 * incoming r3, i.e. be scheduled ahead of the parameter copy in pass 0; probes/
 * RenderWare_Rt2dFont_W50d.py, W50f.py). Still open: fn_80470C54 (3 loads one slot late: in pass 1
 * the alpha delta load ties with the blue product and wins on source order; in the second
 * vertex retail colours the shading factor before the four products, f4, which needs that web
 * numbered above the colour's product webs; declaration places, block-local factors and the
 * macro's own factor change no index, probes/RenderWare_Rt2dFont_W50e.py), fn_804737E4 (retail
 * starts the path loop with `li r4,0; lwz p; mr r28,r4`, the file's zero a copy of the counter's,
 * which no spelling of the two zeroes tried gives, W50c.py) and fn_80471A54.
 * Wave 52 (R4): fn_804737E4 has retail's instructions (53 -> 39 rows, registers only) with the
 * font-path search as a static inline function (FontFindMetrics). fn_80471300 traced again: its
 * block 1 is scheduled a second time after allocation (a dead `li 0` is deleted), so retail's
 * globals' lis in r4 needs the first pass to put the lis ahead of the parameter copy (then r3 is
 * still live and the lis avoids it); the copy is urgent (ALAP 0, the count load and its compare
 * are the block's critical path, 6) and the lis has height 5 and a higher opcode class, so the
 * first pass cannot do it while the block's instructions are retail's.
 * Wave 56 (R4): fn_804737E4 matches (see FontFindMetrics: its cursor declared first and the open
 * behind an inline of its own). fn_80471300 matches with no globals or code-list variable at all: both loops read
 * `lbl_805E1950.glyphCodes[i]`, so the globals' address is the compiler's own pooled base, whose
 * lis pass 0 schedules ahead of the parameter copy (r3 still live: r4, as retail). A globals
 * pointer or a code-list local alone (W50d na_noglob, W50f nocodes) keeps the lis behind the
 * copy; under opt_propagation off the lis does move first but the loop index is no longer
 * folded (probes/RenderWare_Rt2dFont_W56R4.py). fn_80470C54 (41 rows, not applied): the second
 * vertex's factor must be numbered above its colour products; the shading as an inline function
 * whose factor parameter is written (`t = t;`, kept as a variable of the expansion) for vertices
 * 1-3 and a plain one for vertex 0 gives 30 rows (W56R4.py mw_e); colsim then wants each of
 * those vertices' blue sum numbered above its alpha product, and vertices 2/3 still schedule
 * the alpha product last (retail: second). fn_80471A54 was not attempted this wave.
 * Wave 57 (R4): the unit links (Matching; main.dol OK; .data -6, .sdata -6 and .sbss -4 are only
 * alignment padding, shown by flipping the unit before its last function matched and diffing
 * main.dol word by word). fn_80471A54 matches (363 rows and .text +52 to 0; see its comment:
 * the declaration order of its locals, `len` first, and the cell's bottom edge a glyph-block
 * local; probes/RenderWare_Rt2dFont_W57R4*.py). fn_80470C54 matches with one RwRGBAReal for the
 * glyph's four vertices (declared next to `t` in the glyph block and passed to FONTSHADE): with
 * a colour of each vertex's own, vertex 0's products are numbered above its factor and blue sum
 * but vertex 1 needs the reverse, which no per-vertex spelling gave (W56R4 mw_e, 30 rows).
 * The @N count: fn_80470C54's float constant is @164 (retail @166) as before; fn_80471A54 uses
 * as many numbers before its constants as retail (154) and two more after them (87, retail 85),
 * which the bottom edge as a variable costs wherever it is declared (W57R4d; written out, the
 * conversion is hoisted out of the loop and the code differs). symbols.txt keeps retail's @N
 * names for this unit, which the source has never reproduced, so nothing there is renumbered. */
#include <dolphin/types.h>
#include "Game/rw/r4.h"

/* The 2D toolkit's current transformation matrix (the device file). */
void fn_804747A0(void);             /* Rt2dCTMPush */
void fn_804748C8(void);             /* Rt2dCTMPop */
void fn_804748FC(f32 x, f32 y);     /* Rt2dCTMScale */
void fn_80474964(f32 x, f32 y);     /* Rt2dCTMTranslate */
void fn_80473FD0(RwV2d *origin, RwV2d *xstep, RwV2d *ystep); /* Rt2dDeviceGetMetric */
RwMatrix *fn_804749CC(void);        /* the current 2D-to-world matrix */
f32 fn_804823F0(const RwV2d *v);    /* RwV2dLength */

/* Paths (the path files). */
void fn_804771C0(Rt2dPath *path, Rt2dBrush *brush); /* Rt2dPathFill */
s32 fn_80475E2C(Rt2dPath *path);                    /* Rt2dPathDestroy */
Rt2dPath *fn_80476490(void);                        /* Rt2dPathCreate */
Rt2dPath *fn_80476510(Rt2dPath *path);              /* Rt2dPathLock */
Rt2dPath *fn_80476830(Rt2dPath *path);              /* Rt2dPathUnlock */
Rt2dPath *fn_80475B4C(Rt2dPath *path);              /* drops the empty sub-paths */
Rt2dPath *fn_80474C7C(Rt2dPath *path, f32 x, f32 y); /* Rt2dPathMoveto */
Rt2dPath *fn_80474EA0(Rt2dPath *path, f32 x, f32 y); /* Rt2dPathLineto */
Rt2dPath *fn_80474FF8(Rt2dPath *path, f32 x1, f32 y1, f32 x2, f32 y2, f32 x3, f32 y3); /* Rt2dPathCurveto */
Rt2dPath *fn_80475260(Rt2dPath *path);              /* Rt2dPathClose */

/* rwSList, a growable array (RwCpp43). */
RwSList *fn_8047DC90(s32 entrySize, u32 hint); /* create */
void *fn_8047DFAC(RwSList *list);              /* the entries */
s32 fn_8047DFC8(RwSList *list);                /* destroy */

/* Streams, files and textures. */
void *fn_8047D784(RwStream *stream, f32 *reals, u32 size);   /* RwStreamReadReal */
void *fn_8047D868(RwStream *stream, s32 *ints, u32 size);    /* RwStreamReadInt32 */
u32 fn_80480D4C(RwStream *stream, void *buffer, u32 length); /* RwStreamRead */
void *fn_8047A178(const RwChar *name, const RwChar *mode);   /* opens a file */
RwChar *fn_8047A518(RwChar *buffer, s32 size, void *file);   /* reads a line */
s32 fn_8047A388(void *file);                                 /* closes a file */
RwTexture *fn_8048D130(const RwChar *name, const RwChar *mask); /* RwTextureRead */
RwTexDictionary *fn_8048CA64(void);                          /* RwTexDictionaryCreate */
RwTexDictionary *fn_8048D0D8(void);                          /* RwTexDictionaryGetCurrent */
RwBool fn_8047A67C(const RwChar *name);                      /* whether a file exists */
void fn_804885DC(const RwChar *path);                        /* RwImageSetPath */
RwTexDictionary *fn_8048D0C4(RwTexDictionary *dict);         /* RwTexDictionarySetCurrent */
void *fn_8047D684(RwStream *stream, s16 *ints, u32 size);    /* RwStreamReadInt16 */
RwBool fn_8047CF50(RwStream *stream, u32 type, u32 *lengthOut, u32 *versionOut); /* RwStreamFindChunk */
void *fn_8047DEA0(RwSList *list, s32 count, u32 hint);       /* rwSList: count new entries */
Rt2dPath *fn_80476C4C(RwStream *stream);                     /* Rt2dPathStreamRead */
s32 fn_8048CB38(RwTexDictionary *dict);                      /* RwTexDictionaryDestroy */
int fn_803A8DA8(const void *a, const void *b, unsigned long n); /* memcmp */

/* RenderWare's image (RwImage): the METRICS2 reader cuts its glyphs from one. */
typedef struct RwImage {
    /* 0x00 */ s32 flags;
    /* 0x04 */ s32 width;
    /* 0x08 */ s32 height;
    /* 0x0C */ s32 depth;
    /* 0x10 */ s32 stride;
    /* 0x14 */ u8 *cpPixels;
} RwImage;
RwImage *fn_80487D08(s32 width, s32 height, s32 depth); /* RwImageCreate */
RwBool fn_80487DB0(RwImage *image);                     /* RwImageDestroy */
RwImage *fn_80487E18(RwImage *image);                   /* RwImageAllocatePixels */
RwImage *fn_804899A8(RwImage *image, RwRaster *raster); /* RwImageSetFromRaster */

Rt2dFont *fn_80470C54(Rt2dFont *font, const RwChar *string, f32 height, RwV2d *anchor,
                      Rt2dBrush *brush);
Rt2dFont *fn_80470AC4(Rt2dFont *font, const RwChar *text, const RwV2d *anchor, Rt2dBrush *brush,
                      f32 height);
Rt2dFont *fn_80472A60(Rt2dFont *font, RwStream *stream);
Rt2dFont *fn_80471300(Rt2dFont *font);
Rt2dFont *fn_80471A54(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line);
Rt2dFont *fn_804724AC(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line);
s32 fn_804736CC(Rt2dFont *font);
Rt2dFont *fn_804737E4(const RwChar *name);
const RwChar *fn_80473460(const RwChar *path);
u32 fn_80473528(Rt2dFont *(*callback)(const RwChar *name));
f32 fn_80473584(Rt2dFont *font, const u8 *string, f32 height);

/* Shows `string` with an outline font from `anchor`, each glyph's path filled with `brush` and
 * scaled by `height` (the show function of METRICS3 fonts). */
Rt2dFont *fn_80470AC4(Rt2dFont *font, const RwChar *text, const RwV2d *anchor, Rt2dBrush *brush,
                      f32 height) {
    Rt2dFontGlyph *glyphs;
    const u8 *string;
    s32 step;
    u8 mask;
    s32 hi;
    s32 shiftLo;
    s32 shiftHi;
    s32 code;

    if (font != NULL) {
        glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
        if (font->flag & 2) {
            step = 2;
            mask = 0xFF;
            hi = 1;
            shiftLo = 8;
            shiftHi = 0;
        } else {
            step = 1;
            mask = 0;
            hi = 0;
            shiftLo = 0;
            shiftHi = 0;
        }
        string = (const u8 *)text;
        fn_804747A0();
        fn_80474964(anchor->x, anchor->y);
        fn_804748FC(height, height);
        fn_80474964(0.0f, -font->baseline);
        code = (string[0] << shiftLo) | ((mask & string[hi]) << shiftHi);
        while (code > 0) {
            s32 glyph;

            if (code >= 0x80) {
                s32 ext = code - font->wideBase;
                if (ext >= 0 && ext < font->wideCount) {
                    glyph = font->wideMap[ext];
                } else {
                    glyph = -1;
                }
            } else {
                glyph = font->map[code];
            }
            string += step;
            if (glyph >= 0) {
                Rt2dFontGlyph *g = &glyphs[glyph];
                if (g->texture == NULL) {
                    fn_804771C0(g->path, brush);
                    fn_80474964(g->width + font->intergap, 0.0f);
                }
            }
            code = (string[0] << shiftLo) | ((mask & string[hi]) << shiftHi);
        }
        fn_804748C8();
    }
    return font;
}

/* A vertex colour: the brush colour at `t` across the string (base + delta * t, worked out in
 * `col`), or its flat colour. */
#define FONTSHADE(out, col, base, d, t)           \
    do {                                          \
        (col).red = (d).red * (t);                \
        (col).green = (d).green * (t);            \
        (col).blue = (d).blue * (t);              \
        (col).alpha = (d).alpha * (t);            \
        (col).red = (base).red + (col).red;       \
        (col).green = (base).green + (col).green; \
        (col).blue = (base).blue + (col).blue;    \
        (col).alpha = (base).alpha + (col).alpha; \
        (out).red = (u8)(RwInt32)(col).red;       \
        (out).green = (u8)(RwInt32)(col).green;   \
        (out).blue = (u8)(RwInt32)(col).blue;     \
        (out).alpha = (u8)(RwInt32)(col).alpha;   \
    } while (0)
static inline void FontCopyRGBA(RwRGBA *out, const RwRGBA *in) {
    RwUInt8 r = in->red;
    RwUInt8 g = in->green;
    RwUInt8 b = in->blue;
    RwUInt8 a = in->alpha;

    out->red = r;
    out->green = g;
    out->blue = b;
    out->alpha = a;
}
#define FONTFLAT(out, in) FontCopyRGBA(&(out), &(in))

/* Shows `string` with a bitmap font from `anchor`, scaled by `height`: each glyph is a quad of
 * its texture, coloured with the brush (shaded across the string's width when the brush's
 * colours vary) and drawn through Im3D in batches of up to 16 quads, a batch ending where the
 * texture changes. The anchor moves to the end of the string. */
Rt2dFont *fn_80470C54(Rt2dFont *font, const RwChar *string, f32 height, RwV2d *anchor,
                      Rt2dBrush *brush) {
    f32 pos;
    f32 x;
    f32 recip;
    f32 layerDepth = lbl_805E1950.layerDepth;
    Rt2dFontGlyph *glyphs;
    RwIm3DVertex *vert;
    RwTexture *texture;
    s32 numIndices;
    s32 step;
    u8 mask;
    s32 hi;
    s32 shiftLo;
    s32 shiftHi;
    s32 code;
    const u8 *s;
    RwMatrix *ltm;

    if (font != NULL) {
        glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
        if (font->flag & 2) {
            step = 2;
            mask = 0xFF;
            hi = 1;
            shiftLo = 8;
            shiftHi = 0;
        } else {
            step = 1;
            mask = 0;
            hi = 0;
            shiftLo = 0;
            shiftHi = 0;
        }
        fn_804747A0();
        fn_80474964(anchor->x, anchor->y);
        fn_804748FC(height, height);
        fn_80474964(0.0f, -font->baseline);
        ltm = fn_804749CC();
        s = (const u8 *)string;
        recip = 1.0f / fn_80473584(font, s, 1.0f);
        pos = 0.0f;
        code = (s[0] << shiftLo) | ((mask & s[hi]) << shiftHi);
        vert = (RwIm3DVertex *)lbl_805E1950.brushBuffer;
        x = pos;
        texture = NULL;
        numIndices = 0;
        while (code > 0) {
            s32 glyph;

            if (code >= 0x80) {
                s32 ext = code - font->wideBase;
                if (ext >= 0 && ext < font->wideCount) {
                    glyph = font->wideMap[ext];
                } else {
                    glyph = -1;
                }
            } else {
                glyph = font->map[code];
            }
            s += step;
            if (glyph >= 0) {
                Rt2dFontGlyph *g = &glyphs[glyph];
                f32 t;
                RwRGBAReal col; /* the four vertices' shaded colour (wave 57 note above) */

                if (g->texture != texture || numIndices > 90) {
                    if (numIndices != 0) {
                        if (fn_8049A82C((RwIm3DVertex *)lbl_805E1950.brushBuffer,
                                        vert - (RwIm3DVertex *)lbl_805E1950.brushBuffer, ltm, 5)) {
                            fn_8049A95C(3, &lbl_805E1950.quadIndices[0][0], numIndices);
                            fn_8049A90C();
                        }
                    }
                    if (g->texture != texture) {
                        RwRenderStateSet(9, g->texture->filterAddressing & 0xFF);
                        RwRenderStateSet(1, g->texture->raster);
                        texture = g->texture;
                    }
                    numIndices = 0;
                    vert = (RwIm3DVertex *)lbl_805E1950.brushBuffer;
                    if (brush->texture != NULL && (brush->flags & 2)) {
                        brush->flags &= ~2;
                    }
                }
                vert[0].objVertex.x = x;
                vert[0].objVertex.y = 0.0f;
                vert[0].objVertex.z = layerDepth;
                vert[0].u = g->rect[0];
                vert[0].v = g->rect[3];
                if (brush->flags & 1) {
                    t = pos * recip;
                    FONTSHADE(vert[0].color, col, brush->v[2].color, brush->v[3].color, t);
                } else {
                    FONTFLAT(vert[0].color, brush->color);
                }
                vert[1].objVertex.x = x;
                vert[1].objVertex.y = 1.0f;
                vert[1].objVertex.z = layerDepth;
                vert[1].u = g->rect[0];
                vert[1].v = g->rect[1];
                if (brush->flags & 1) {
                    t = pos * recip;
                    FONTSHADE(vert[1].color, col, brush->v[0].color, brush->v[1].color, t);
                } else {
                    FONTFLAT(vert[1].color, brush->color);
                }
                vert[2].objVertex.x = x + g->width;
                vert[2].objVertex.y = 0.0f;
                vert[2].objVertex.z = layerDepth;
                vert[2].u = g->rect[2];
                vert[2].v = g->rect[3];
                if (brush->flags & 1) {
                    t = (pos + g->width) * recip;
                    FONTSHADE(vert[2].color, col, brush->v[2].color, brush->v[3].color, t);
                } else {
                    FONTFLAT(vert[2].color, brush->color);
                }
                vert[3].objVertex.x = x + g->width;
                vert[3].objVertex.y = 1.0f;
                vert[3].objVertex.z = layerDepth;
                vert[3].u = g->rect[2];
                vert[3].v = g->rect[1];
                if (brush->flags & 1) {
                    t = (pos + g->width) * recip;
                    FONTSHADE(vert[3].color, col, brush->v[0].color, brush->v[1].color, t);
                } else {
                    FONTFLAT(vert[3].color, brush->color);
                }
                vert += 4;
                numIndices += 6;
                x += g->width + font->intergap;
                pos += g->width + font->intergap;
            }
            code = (s[0] << shiftLo) | ((mask & s[hi]) << shiftHi);
        }
        if (numIndices != 0) {
            if (fn_8049A82C((RwIm3DVertex *)lbl_805E1950.brushBuffer,
                            vert - (RwIm3DVertex *)lbl_805E1950.brushBuffer, ltm, 5)) {
                fn_8049A95C(3, &lbl_805E1950.quadIndices[0][0], numIndices);
                fn_8049A90C();
            }
        }
        anchor->x += x * height;
        fn_804748C8();
    }
    return font;
}

/* Builds a font's table of glyphs for the character codes from 0x80 on (the codes are in the
 * toolkit's glyph code list while the font is read). */
Rt2dFont *fn_80471300(Rt2dFont *font) {
    s32 highest;
    s32 found;
    s32 lowest;
    s16 *table;
    s32 i;

    lowest = 0xFFFF;
    highest = 0;
    found = 0;
    for (i = 0; i < font->glyphCount; i++) {
        s32 code = lbl_805E1950.glyphCodes[i];
        if (code > 0) {
            if (code < lowest) {
                lowest = code;
            }
            if (code > highest) {
                highest = code;
            }
            found = 1;
        }
    }
    if (found > 0) {
        table = (s16 *)RwMalloc((highest - lowest + 1) * 2, 0x30190);
        if (table == NULL) {
            return NULL;
        }
        for (i = 0; i < highest - lowest + 1; i++) {
            table[i] = -1;
        }
        for (i = 0; i < font->glyphCount; i++) {
            s32 code = lbl_805E1950.glyphCodes[i];
            if (code > 0) {
                table[code - lowest] = i;
            }
        }
        font->wideCount = highest - lowest + 1;
        font->wideBase = lowest;
        font->wideMap = table;
    }
    return font;
}

/* Reads a METRICS1 font (a bitmap font in one texture): the texture's name (and its mask's, or
 * an "m" file next to it), the height of a line in pixels, then a line for each glyph with its
 * character code and its rectangle in the texture. */
Rt2dFont *fn_8047149C(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line) {
    RwChar *name;
    s32 width;
    s32 lineHeight;
    s32 capacity;
    s32 numGlyphs;
    s32 newCount;
    s32 *codes;
    s32 *newCodes;
    s16 *map;
    Rt2dFontGlyph *glyphs;
    s32 height;
    s32 numItems;
    RwTexDictionary *current;
    s32 code;
    s32 left;
    s32 right;
    s32 top;
    s32 bottom;
    f32 invWidth;
    f32 invHeight;
    Rt2dFont *result;
    RwTexture *texture;

    current = fn_8048D0D8();
    fn_8048D0C4(lbl_805E1950.currentTexDict);
    result = font;
    font->isOutline = 0;
    numGlyphs = 0;
    capacity = font->glyphCount;
    if (capacity == 0) {
        capacity = 0x100;
    }
    codes = lbl_805E1950.glyphCodes;
    map = font->map;
    fn_8047DEA0(font->glyphs, capacity, 0x30190);
    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
    memset(glyphs, 0, capacity * sizeof(Rt2dFontGlyph));
    fn_8047A518(line, 0x100, file);
    name = lbl_805E1950.fontName;
    numItems = lbl_805F15B4->stringFuncs.rwsscanf(line, "%s %s\n", buffer, name);
    if (numItems == 1 || numItems == 2) {
        fn_804885DC(lbl_805E1950.fontPath);
        if (numItems == 1) {
            lbl_805F15B4->stringFuncs.vecSprintf(name, "%sm%s", lbl_805E1950.fontPath, buffer);
            if (fn_8047A67C(name)) {
                lbl_805F15B4->stringFuncs.vecSprintf(name, "m%s", buffer);
                texture = fn_8048D130(buffer, name);
            } else {
                texture = fn_8048D130(buffer, NULL);
            }
        } else {
            texture = fn_8048D130(buffer, name);
        }
        if (texture != NULL) {
            font->texture[0] = texture;
            width = texture->raster->width;
            height = texture->raster->height;
            fn_8047A518(line, 0x100, file);
            lbl_805F15B4->stringFuncs.rwsscanf(line, "%d", &lineHeight);
            invWidth = 1.0f / (f32)width;
            invHeight = 1.0f / (f32)height;
            while (result == font && fn_8047A518(line, 0x100, file) != NULL) {
                if (lbl_805F15B4->stringFuncs.rwsscanf(line, "%i %i %i %i %i\n", &code, &left, &top,
                                                         &right, &bottom) == 5) {
                    Rt2dFontGlyph *glyph;

                    if (code > 0xFFFF) {
                        result = NULL;
                        continue;
                    }
                    if (numGlyphs >= lbl_805E1950.numGlyphCodes) {
                        s32 k;

                        newCount = lbl_805E1950.numGlyphCodes + 32;
                        newCodes = (s32 *)RwMalloc(newCount * sizeof(s32), 0x30190);

                        memcpy(newCodes, codes, lbl_805E1950.numGlyphCodes * sizeof(s32));
                        for (k = lbl_805E1950.numGlyphCodes; k < newCount; k++) {
                            newCodes[k] = -1;
                        }
                        if (codes != NULL) {
                            RwFree(codes);
                        }
                        lbl_805E1950.glyphCodes = newCodes;
                        codes = newCodes;
                        lbl_805E1950.numGlyphCodes = newCount;
                    }
                    if (code >= 0x80) {
                        font->flag |= 2;
                        codes[numGlyphs] = code;
                    } else {
                        map[code] = numGlyphs;
                    }
                    glyph = &glyphs[numGlyphs++];
                    glyph->rect[0] = (0.5f + (f32)left) * invWidth;
                    glyph->rect[1] = (0.5f + (f32)top) * invHeight;
                    glyph->rect[2] = (0.5f + (f32)right) * invWidth;
                    glyph->rect[3] = (0.5f + (f32)bottom) * invHeight;
                    glyph->texture = texture;
                    glyph->width = (f32)(right - left) / (f32)(bottom - top);
                    glyph->textureIndex = 0;
                    if (numGlyphs >= capacity) {
                        fn_8047DEA0(font->glyphs, 32, 0x30190);
                        glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
                        capacity += 32;
                        memset(&glyphs[numGlyphs], 0, 32 * sizeof(Rt2dFontGlyph));
                    }
                }
            }
            if (result == font) {
                font->glyphCount = numGlyphs;
                fn_80471300(font);
                if (lbl_805E1950.glyphCodes != NULL) {
                    memset(lbl_805E1950.glyphCodes, -1, lbl_805E1950.numGlyphCodes * sizeof(s32));
                }
                font->height = (f32)(bottom - top);
                font->baseline = (f32)lineHeight / font->height;
                font->intergap = 0.0f;
            }
        } else {
            result = NULL;
        }
    }
    fn_8048D0C4(current);
    return result;
}

/* Decodes the UTF-8 character at `s` into `code`; returns its length in bytes, or -1. */
static inline s32 FontDecodeUTF8(const RwChar *s, s32 *code) {
    s32 c = s[0];

    if ((c & 0x80) == 0) {
        *code = c;
        return 1;
    }
    if ((c & 0xE0) == 0xC0) {
        *code = ((c & 0x1F) << 6) | (s[1] & 0x3F);
        return 2;
    }
    if ((c & 0xF0) == 0xE0) {
        *code = ((c & 0x0F) << 12) | ((s[1] & 0x3F) << 6) | (s[2] & 0x3F);
        return 3;
    }
    if ((c & 0xF8) == 0xF0) {
        *code = ((c & 0x07) << 18) | ((s[1] & 0x3F) << 12) | ((s[2] & 0x3F) << 6) | (s[3] & 0x3F);
        return 4;
    }
    if ((c & 0xFC) == 0xF8) {
        *code = ((c & 0x03) << 24) | ((s[1] & 0x3F) << 18) | ((s[2] & 0x3F) << 12) |
                ((s[3] & 0x3F) << 6) | (s[4] & 0x3F);
        return 5;
    }
    if ((c & 0xFE) == 0xFC) {
        *code = ((c & 0x01) << 30) | ((s[1] & 0x3F) << 24) | ((s[2] & 0x3F) << 18) |
                ((s[3] & 0x3F) << 12) | ((s[4] & 0x3F) << 6) | (s[5] & 0x3F);
        return 6;
    }
    return -1;
}

/* Reads a METRICS2 font (a bitmap font cut from up to four images): for each texture a line with
 * its name (and its mask's), the height of a line in pixels, then the characters of its glyphs
 * in reading order (UTF-8, over as many lines as needed). The image is cut into rows of cells
 * at the pixels that have the colour of its top-left pixel; each cell is one glyph.
 * Wave 57: the locals are declared in the order retail's registers and spill slots give (GC 1.3.2
 * numbers them in reverse declaration order: the saved registers are handed out from r31 down in
 * that order, the spilled ones get their stack slots in it); `len` is one variable for both line
 * moves and must be declared first: anywhere else GC 1.3.2 hoists the glyph code list's address
 * out of the loops and keeps no induction variable for the new glyph. The cell's bottom edge is a
 * local of the glyph block (its sum is hoisted to the row, the rest stays in the block), and the
 * pixel offset is `x * bpp` (an induction variable of the compiler's). */
Rt2dFont *fn_80471A54(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line) {
    s32 len;
    Rt2dFontGlyph *glyph;
    RwImage *image;
    s32 imageWidth;
    s32 imageHeight;
    s32 width;
    s32 height;
    RwChar *name;
    RwUInt32 index;
    s32 capacity;
    s16 *map;
    RwTexDictionary *current;
    Rt2dFont *result;
    RwUInt32 numItems;
    s32 row;
    s32 code;
    s32 numGlyphs;
    s32 newCount;
    s32 *codes;
    s32 *newCodes;
    Rt2dFontGlyph *glyphs;
    RwChar *cursor;
    s32 lineHeight;

    index = 0;
    current = fn_8048D0D8();
    fn_8048D0C4(lbl_805E1950.currentTexDict);
    result = font;
    font->isOutline = 0;
    numGlyphs = 0;
    capacity = font->glyphCount;
    if (capacity == 0) {
        capacity = 0x100;
    }
    codes = lbl_805E1950.glyphCodes;
    map = font->map;
    cursor = NULL;
    fn_8047DEA0(font->glyphs, capacity, 0x30190);
    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
    memset(glyphs, 0, capacity * sizeof(Rt2dFontGlyph));
    image = NULL;
    imageHeight = 0;
    name = lbl_805E1950.fontName;
    imageWidth = 0;
    while (index < 4 && fn_8047A518(line, 0x100, file) != NULL &&
           (numItems = lbl_805F15B4->stringFuncs.rwsscanf(line, "%s %s\n", buffer, name)) != 0) {
        RwTexture *texture;
        RwRaster *raster;

        if (numItems != 1 && numItems != 2) {
            break;
        }
        fn_804885DC(lbl_805E1950.fontPath);
        if (numItems == 1) {
            texture = fn_8048D130(buffer, NULL);
        } else {
            texture = fn_8048D130(buffer, name);
        }
        if (texture != NULL) {
            s32 bpp;
            s32 cellHeight;
            s32 i;
            u8 *pixels;
            f32 invWidth;
            f32 invHeight;

            font->texture[index] = texture;
            raster = texture->raster;
            width = raster->width;
            height = raster->height;
            if (image != NULL) {
                if (imageWidth != width) {
                    fn_80487DB0(image);
                    image = NULL;
                } else if (imageHeight != height) {
                    fn_80487DB0(image);
                    image = NULL;
                }
            }
            if (image == NULL) {
                image = fn_80487D08(width, height, 32);
                fn_80487E18(image);
            }
            fn_804899A8(image, raster);
            imageWidth = width;
            imageHeight = height;
            invWidth = 1.0f / (f32)width;
            invHeight = 1.0f / (f32)height;
            fn_8047A518(line, 0x100, file);
            lbl_805F15B4->stringFuncs.rwsscanf(line, "%d", &lineHeight);
            cellHeight = 0;
            pixels = image->cpPixels;
            bpp = image->depth >> 3;
            for (i = 1; i < height; i++) {
                if (fn_803A8DA8(pixels, pixels + image->stride * i, bpp) == 0) {
                    cellHeight = i;
                    break;
                }
            }
            if (cellHeight > 0) {
                for (row = 0; row < height && result == font; row += cellHeight) {
                    s32 x;
                    s32 start = 0;

                    for (x = 1; x < width && result == font; x++) {
                        if (fn_803A8DA8(pixels, pixels + image->stride * row + x * bpp, bpp) == 0) {
                            s32 cellWidth = x - start;
                            s32 n;

                            if (cellWidth == 1) {
                                break;
                            }
                            if (cursor == NULL || *cursor == '\n' || *cursor == '\0') {
                                fn_8047A518(line, 0x100, file);
                                cursor = line;
                            } else if (cursor - line >= 0x80) {
                                /* the rest of a line that filled the buffer (retail compares the
                                 * end's offset unsigned) */
                                len = rwstrlen(cursor);
                                if ((RwUInt32)(cursor + len - line) == 0xFF) {
                                    memcpy(line, cursor, len + 1);
                                    cursor = line;
                                    if (line[len - 1] == '\n') {
                                        len--;
                                    }
                                    fn_8047A518(line + len, 0x100 - len, file);
                                }
                            } else if (cursor - line >= 0x80) {
                                /* never reached (the test above is the same); retail has it,
                                 * branching on the same compare */
                                len = rwstrlen(cursor);
                                memcpy(line, cursor, len + 1);
                                cursor = line;
                                if (line[len - 1] == '\n') {
                                    len--;
                                }
                                fn_8047A518(line + len, 0x100 - len, file);
                            }
                            n = FontDecodeUTF8(cursor, &code);
                            if (n > 0 && code <= 0xFFFF) {
                                s32 bottom = row + cellHeight;

                                cursor += n;
                                if (numGlyphs >= lbl_805E1950.numGlyphCodes) {
                                    s32 k;

                                    newCount = lbl_805E1950.numGlyphCodes + 32;
                                    newCodes = (s32 *)RwMalloc(newCount * sizeof(s32), 0x30190);
                                    memcpy(newCodes, codes, lbl_805E1950.numGlyphCodes * sizeof(s32));
                                    for (k = lbl_805E1950.numGlyphCodes; k < newCount; k++) {
                                        newCodes[k] = -1;
                                    }
                                    if (codes != NULL) {
                                        RwFree(codes);
                                    }
                                    lbl_805E1950.glyphCodes = newCodes;
                                    codes = newCodes;
                                    lbl_805E1950.numGlyphCodes = newCount;
                                }
                                if (code >= 0x80) {
                                    font->flag |= 2;
                                    codes[numGlyphs] = code;
                                } else {
                                    map[code] = numGlyphs;
                                }
                                glyph = &glyphs[numGlyphs++];
                                glyph->rect[0] = (2.5f + (f32)start) * invWidth;
                                glyph->rect[1] = (2.5f + (f32)row) * invHeight;
                                glyph->rect[2] = ((f32)x - 0.5f) * invWidth;
                                glyph->rect[3] = ((f32)bottom - 0.5f) * invHeight;
                                glyph->texture = texture;
                                glyph->width = (f32)(cellWidth - 3) / (f32)(bottom - row - 3);
                                glyph->textureIndex = index;
                                if (numGlyphs >= capacity) {
                                    fn_8047DEA0(font->glyphs, 32, 0x30190);
                                    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
                                    capacity += 32;
                                    memset(&glyphs[numGlyphs], 0, 32 * sizeof(Rt2dFontGlyph));
                                }
                            } else {
                                index = 4;
                                result = NULL;
                            }
                            start = x;
                        }
                    }
                }
                cursor = NULL;
                font->height = (f32)cellHeight - 3.0f;
                index++;
                font->baseline = (f32)lineHeight / font->height;
                font->intergap = 0.0f;
            } else {
                index = 4;
                result = NULL;
            }
        } else {
            index = 4;
            result = NULL;
        }
    }
    if (image != NULL) {
        fn_80487DB0(image);
    }
    if (result == font) {
        font->glyphCount = numGlyphs;
        fn_80471300(font);
        if (lbl_805E1950.glyphCodes != NULL) {
            memset(lbl_805E1950.glyphCodes, -1, lbl_805E1950.numGlyphCodes * sizeof(s32));
        }
    }
    fn_8048D0C4(current);
    return result;
}


/* Reads a METRICS3 font (an outline font): the font's name, then for each glyph a line with its
 * character (UTF-8, after one leading character) and the glyph's path between "begin" and "end"
 * as moveto, lineto, curveto and closepath lines; the last point read before "end" gives the
 * glyph's width. */
Rt2dFont *fn_804724AC(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line) {
    RwChar name[128];
    f32 x[3];
    f32 y[3];
    Rt2dFont *result;
    s32 code;
    s32 capacity;
    s32 numGlyphs;
    s32 newCount;
    s32 *codes;
    Rt2dPath *path;
    s32 *newCodes;
    Rt2dFontGlyph *glyphs;
    s16 *map;

    font->isOutline = 1;
    font->height = 1.0f;
    font->baseline = 0.0f;
    font->intergap = 0.0f;
    result = font;
    path = NULL;
    fn_8047A518(line, 0x100, file);
    numGlyphs = 0;
    capacity = font->glyphCount;
    if (capacity == 0) {
        capacity = 0x100;
    }
    codes = lbl_805E1950.glyphCodes;
    map = font->map;
    fn_8047DEA0(font->glyphs, capacity, 0x30190);
    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
    memset(glyphs, 0, capacity * sizeof(Rt2dFontGlyph));
    if (lbl_805F15B4->stringFuncs.rwsscanf(line, "%[^\n]", name) == 1) {
        code = 0;
        while (result == font && fn_8047A518(line, 0x100, file) != NULL) {
            if (code == 0) {
                if (FontDecodeUTF8(&line[1], &code) < 0 || code > 0xFFFF) {
                    result = NULL;
                }
            } else if (lbl_805F15B4->stringFuncs.rwstrcmp(line, "begin\n") == 0) {
                path = fn_80476490();
                fn_80476510(path);
            } else if (lbl_805F15B4->stringFuncs.rwstrcmp(line, "end\n") == 0) {
                Rt2dPath *outline = fn_80475B4C(path);
                Rt2dFontGlyph *glyph;

                fn_80476830(outline);
                if (numGlyphs >= lbl_805E1950.numGlyphCodes) {
                    s32 k;

                    newCount = lbl_805E1950.numGlyphCodes + 32;
                    newCodes = (s32 *)RwMalloc(newCount * sizeof(s32), 0x30190);
                    memcpy(newCodes, codes, lbl_805E1950.numGlyphCodes * sizeof(s32));
                    for (k = lbl_805E1950.numGlyphCodes; k < newCount; k++) {
                        newCodes[k] = -1;
                    }
                    if (codes != NULL) {
                        RwFree(codes);
                    }
                    lbl_805E1950.glyphCodes = newCodes;
                    codes = newCodes;
                    lbl_805E1950.numGlyphCodes = newCount;
                }
                if (code >= 0x80) {
                    font->flag |= 2;
                    codes[numGlyphs] = code;
                } else {
                    map[code] = numGlyphs;
                }
                glyph = &glyphs[numGlyphs++];
                glyph->path = outline;
                glyph->width = x[0];
                code = 0;
                path = NULL;
                if (numGlyphs >= capacity) {
                    fn_8047DEA0(font->glyphs, 32, 0x30190);
                    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
                    capacity += 32;
                    memset(&glyphs[numGlyphs], 0, 32 * sizeof(Rt2dFontGlyph));
                }
            } else if (path != NULL) {
                if (lbl_805F15B4->stringFuncs.rwsscanf(line, "moveto %f %f\n", &x[0], &y[0]) == 2) {
                    fn_80474C7C(path, x[0], y[0]);
                } else if (lbl_805F15B4->stringFuncs.rwsscanf(line, "lineto %f %f\n", &x[0], &y[0]) == 2) {
                    fn_80474EA0(path, x[0], y[0]);
                } else if (lbl_805F15B4->stringFuncs.rwsscanf(line, "curveto %f %f %f %f %f %f\n", &x[0],
                                                              &y[0], &x[1], &y[1], &x[2], &y[2]) == 6) {
                    fn_80474FF8(path, x[0], y[0], x[1], y[1], x[2], y[2]);
                } else if (lbl_805F15B4->stringFuncs.rwstrcmp(line, "closepath\n") == 0) {
                    fn_80475260(path);
                }
            }
        }
    }
    if (result == font) {
        font->glyphCount = numGlyphs;
        fn_80471300(font);
        if (lbl_805E1950.glyphCodes != NULL) {
            memset(lbl_805E1950.glyphCodes, -1, lbl_805E1950.numGlyphCodes * sizeof(s32));
        }
        font->show = (Rt2dFontShowFunc)fn_80470AC4;
    }
    return result;
}

/* A new, empty font. */
static inline Rt2dFont *FontCreate(void) {
    Rt2dFont *font = (Rt2dFont *)RwFreeListAlloc(lbl_805E1950.fontFreeList, 0x30199);
    u32 i;

    if (font == 0) {
        return 0;
    }
    font->isOutline = 1;
    font->height = 1.0f;
    font->baseline = 0.0f;
    font->intergap = 0.0f;
    font->flag = 0;
    for (i = 0; i < 4; i++) {
        font->texture[i] = 0;
    }
    font->wideCount = 0;
    font->glyphCount = 0;
    font->wideBase = 0;
    font->wideMap = 0;
    font->glyphs = fn_8047DC90(sizeof(Rt2dFontGlyph), 0x30190);
    font->show = fn_80470C54;
    font->unk13C = 0;
    font->unk140 = 0;
    for (i = 0; i < 128; i++) {
        font->map[i] = -1;
    }
    return font;
}

/* Reads the glyphs and the textures of a bitmap font from `stream`. */
Rt2dFont *fn_80472A60(Rt2dFont *font, RwStream *stream) {
    char name[32];
    s32 numTextures;
    Rt2dFontGlyph *glyph;
    RwTexture **slot;
    s32 i;
    Rt2dFontGlyph *glyphs;

    glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
    glyph = glyphs;
    for (i = 0; i < font->glyphCount; i++) {
        if (fn_8047D784(stream, glyph->rect, 16) == NULL) {
            return NULL;
        }
        if (fn_8047D784(stream, &glyph->width, 4) == NULL) {
            return NULL;
        }
        if (fn_80480D4C(stream, &glyph->textureIndex, 1) != 1) {
            return NULL;
        }
        glyph->path = NULL;
        glyph++;
    }
    if (fn_8047D868(stream, &numTextures, 4) == NULL) {
        return NULL;
    }
    /* The texture slots through a pointer that walks from the font itself (retail's `mr` of the
     * font and stores at 20 from it), declared ahead of the counter: GC 1.3.2 then gives the
     * pointer r29 and the counter r30, which `font->texture[i]` swaps. */
    slot = (RwTexture **)font;
    for (i = 0; i < numTextures; i++) {
        if (fn_80480D4C(stream, name, 32) != 32) {
            return NULL;
        }
        if ((slot[0x14 / sizeof(RwTexture *)] = fn_8048D130(name, NULL)) == NULL) {
            return NULL;
        }
        slot++;
    }
    glyph = glyphs;
    for (i = 0; i < font->glyphCount; i++) {
        glyph->texture = font->texture[glyph->textureIndex];
        if (glyph->texture->raster == NULL) {
            return NULL;
        }
        glyph++;
    }
    font->unk13C = 0;
    font->unk140 = 0;
    font->show = fn_80470C54;
    return font;
}

/* Reads the paths of an outline font's glyphs from `stream`: each glyph's width, and its path
 * when the stream holds one (marked by 5, in a path chunk). */
static inline Rt2dFont *FontStreamReadOutline(Rt2dFont *font, RwStream *stream) {
    Rt2dFontGlyph *glyph = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
    s32 i;

    for (i = 0; i < font->glyphCount; i++) {
        s32 value;
        Rt2dPath *path = NULL;

        if (fn_8047D868(stream, &value, 4) == NULL) {
            return NULL;
        }
        if (fn_8047D784(stream, &glyph->width, 4) == NULL) {
            return NULL;
        }
        if (fn_8047D868(stream, &value, 4) == NULL) {
            return NULL;
        }
        if (value == 5) {
            if (fn_8047CF50(stream, 0x1A1, NULL, NULL) == 0) {
                return NULL;
            }
            path = fn_80476C4C(stream);
            if (fn_8047D868(stream, &value, 4) == NULL) {
                return NULL;
            }
        }
        if (fn_8047D868(stream, &value, 4) == NULL) {
            return NULL;
        }
        glyph->path = path;
        glyph++;
    }
    font->show = (Rt2dFontShowFunc)fn_80470AC4;
    return font;
}

/* Rt2dFontStreamRead: a font from `stream` (an outline font's paths, or a bitmap font's glyphs
 * and textures, read with the toolkit's texture dictionary current). */
Rt2dFont *fn_80472C14(RwStream *stream) {
    Rt2dFont *font = FontCreate();
    RwUInt32 version;

    if (font == NULL) {
        return NULL;
    }
    if (fn_8047D868(stream, (s32 *)&version, 4) == NULL) {
        return NULL;
    }
    if ((RwInt32)(version >> 24) < 1) {
        return NULL;
    }
    if (fn_8047D868(stream, &font->isOutline, 4) == NULL) {
        return NULL;
    }
    if (fn_8047D784(stream, &font->height, 4) == NULL) {
        return NULL;
    }
    if (fn_8047D784(stream, &font->baseline, 4) == NULL) {
        return NULL;
    }
    if (fn_8047D784(stream, &font->intergap, 4) == NULL) {
        return NULL;
    }
    if (fn_8047D868(stream, (s32 *)&font->flag, 4) == NULL) {
        return NULL;
    }
    if (fn_8047D868(stream, &font->wideBase, 4) == NULL) {
        return NULL;
    }
    if (fn_8047D868(stream, &font->glyphCount, 4) == NULL) {
        return NULL;
    }
    if (fn_8047D868(stream, &font->wideCount, 4) == NULL) {
        return NULL;
    }
    if (font->wideCount > 0) {
        font->wideMap = (s16 *)RwMalloc(font->wideCount * 2, 0x30190);
        memset(font->wideMap, 0, font->wideCount * 2);
        if (font->wideMap == NULL) {
            fn_804736CC(font);
            return NULL;
        }
        if (fn_8047D684(stream, font->wideMap, font->wideCount * 2) == NULL) {
            return NULL;
        }
    }
    if (fn_8047D684(stream, font->map, 0x100) == NULL) {
        return NULL;
    }
    fn_8047DEA0(font->glyphs, font->glyphCount, 0x30190);
    memset(fn_8047DFAC(font->glyphs), 0, font->glyphCount * sizeof(Rt2dFontGlyph));
    if (font->isOutline) {
        if (FontStreamReadOutline(font, stream) == NULL) {
            fn_804736CC(font);
            font = NULL;
        }
    } else {
        RwTexDictionary *current = fn_8048D0D8();

        fn_8048D0C4(lbl_805E1950.currentTexDict);
        if (fn_80472A60(font, stream) == NULL) {
            fn_804736CC(font);
            font = NULL;
        }
        fn_8048D0C4(current);
    }
    return font;
}

/* The parameters of the fonts' and the font list's free lists, and their storage. */
static RwInt32 fontFreeListBlockSize = 8;
static RwInt32 fontFreeListPreallocBlocks = 1;
static RwInt32 fontDictFreeListBlockSize = 16;
static RwInt32 fontDictFreeListPreallocBlocks = 1;
static RwFreeList fontFreeList;
static RwFreeList fontDictFreeList;
static RwInt32 fontModuleOpen;

/* Closes the fonts: every font read, the texture dictionary, the free lists and the buffers. */
void fn_80473118(void) {
    Rt2dFontDictNode *node = lbl_805E1950.fontDict;

    while (node != NULL) {
        Rt2dFontDictNode *next;

        RwFree(node->name);
        fn_804736CC(node->font);
        next = node->next;
        RwFreeListFree(lbl_805E1950.dictFreeList, node);
        node = next;
    }
    lbl_805E1950.fontDict = NULL;
    if (lbl_805E1950.texDict != NULL) {
        fn_8048CB38(lbl_805E1950.texDict);
    }
    lbl_805E1950.texDict = NULL;
    lbl_805E1950.currentTexDict = NULL;
    fn_8047FCDC(lbl_805E1950.dictFreeList);
    lbl_805E1950.dictFreeList = NULL;
    fn_8047FCDC(lbl_805E1950.fontFreeList);
    lbl_805E1950.fontFreeList = NULL;
    if (lbl_805E1950.glyphCodes != NULL) {
        RwFree(lbl_805E1950.glyphCodes);
    }
    lbl_805E1950.glyphCodes = NULL;
    if (lbl_805E1950.fontPath != NULL) {
        RwFree(lbl_805E1950.fontPath);
    }
    lbl_805E1950.fontPath = NULL;
    lbl_805E1950.fontPathSize = 0;
    fontModuleOpen = 0;
}

/* Opens the fonts: their free lists, the path buffer (set to "fonts\\"), the glyph quads'
 * index table and the texture dictionary. Returns 0 when out of memory. */
s32 fn_80473260(void) {
    u16 base;
    s32 i;
    u16 (*quads)[6];

    lbl_805E1950.fontFreeList = fn_8047FC04(0x144, fontFreeListBlockSize, 4,
                                            fontFreeListPreallocBlocks, &fontFreeList, 0x40199);
    if (lbl_805E1950.fontFreeList == NULL) {
        return 0;
    }
    lbl_805E1950.dictFreeList = fn_8047FC04(sizeof(Rt2dFontDictNode), fontDictFreeListBlockSize, 4,
                                            fontDictFreeListPreallocBlocks, &fontDictFreeList,
                                            0x40190);
    if (lbl_805E1950.dictFreeList == NULL) {
        return 0;
    }
    lbl_805E1950.fontPath = (RwChar *)RwMalloc(0x51, 0x1040190);
    if (lbl_805E1950.fontPath == NULL) {
        return 0;
    }
    lbl_805E1950.fontPathSize = 0x51;
    fn_80473460("fonts\\");
    quads = lbl_805E1950.quadIndices;
    base = 0;
    for (i = 0; i < 16; i++) {
        u16 idx = base;
        quads[i][0] = base;
        quads[i][1] = idx + 2;
        quads[i][2] = idx + 3;
        quads[i][3] = base;
        quads[i][4] = idx + 3;
        quads[i][5] = idx + 1;
        base += 4;
    }
    lbl_805E1950.fontDict = NULL;
    lbl_805E1950.currentTexDict = lbl_805E1950.texDict = fn_8048CA64();
    lbl_805E1950.glyphCodes = NULL;
    lbl_805E1950.numGlyphCodes = 0;
    fn_80473528(fn_804737E4);
    fontModuleOpen = 1;
    return 1;
}

/* Rt2dFontSetPath: the directories fonts are read from (copied into the toolkit's buffer). */
const RwChar *fn_80473460(const RwChar *path) {
    if (path != NULL) {
        u32 size = rwstrlen(path) + 1;

        if (size > lbl_805E1950.fontPathSize) {
            RwChar *buffer = (RwChar *)RwRealloc(lbl_805E1950.fontPath, size, 0x1040190);
            if (buffer == NULL) {
                return NULL;
            }
            lbl_805E1950.fontPath = buffer;
            lbl_805E1950.fontPathSize = size;
        }
        rwstrcpy(lbl_805E1950.fontPath, path);
        return path;
    }
    return NULL;
}

/* Sets the function that reads a font (fn_80473CE0 calls it). */
u32 fn_80473528(Rt2dFont *(*callback)(const RwChar *name)) {
    lbl_805E1950.fontRead = callback;
    return 1;
}

/* Rt2dFontGetHeight: the font's height in the current 2D space (the length of the device's
 * y step). */
f32 fn_8047353C(Rt2dFont *font) {
    RwV2d origin;
    RwV2d xstep;
    RwV2d ystep;

    fn_80473FD0(&origin, &xstep, &ystep);
    return font->height * fn_804823F0(&xstep);
}

/* Rt2dFontGetStringWidth: the width of `string` in the font, scaled by `height`. */
f32 fn_80473584(Rt2dFont *font, const u8 *string, f32 height) {
    f32 width = 0.0f;
    Rt2dFontGlyph *glyphs = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
    const u8 *p;
    s32 step;
    s32 wide;
    s32 next;
    s32 shiftHigh;
    s32 shiftLow;
    u8 mask;
    s32 c;
    s32 glyph;

    if (font->flag & 2) {
        step = 2;
        mask = 0xFF;
        next = 1;
        shiftHigh = 8;
        shiftLow = 0;
    } else {
        step = 1;
        mask = 0;
        next = 0;
        shiftHigh = 0;
        shiftLow = 0;
    }

    c = (string[0] << shiftHigh) | ((mask & string[next]) << shiftLow);
    p = string;
    while (c > 0) {
        if (c >= 0x80) {
            wide = c - font->wideBase;
            if (wide >= 0 && wide < font->wideCount) {
                glyph = font->wideMap[wide];
            } else {
                glyph = -1;
            }
        } else {
            glyph = font->map[c];
        }
        p += step;
        if (glyph >= 0) {
            {
                Rt2dFontGlyph *g = &glyphs[glyph];
                width += g->width + font->intergap;
            }
        }
        c = (p[0] << shiftHigh) | ((mask & p[next]) << shiftLow);
    }
    return width * height;
}

/* Rt2dFontDestroy: its glyph paths, its glyph list, the wide map and the textures. */
s32 fn_804736CC(Rt2dFont *font) {
    if (font != 0) {
        u32 i;

        if (font->glyphs != 0) {
            Rt2dFontGlyph *glyph = (Rt2dFontGlyph *)fn_8047DFAC(font->glyphs);
            for (i = 0; i < font->glyphCount; i++) {
                if (glyph[i].path != 0) {
                    fn_80475E2C(glyph[i].path);
                    glyph[i].path = 0;
                }
            }
            fn_8047DFC8(font->glyphs);
        }
        font->glyphs = 0;
        if (font->wideMap != 0) {
            RwFree(font->wideMap);
        }
        font->wideMap = 0;
        for (i = 0; i < 4; i++) {
            if (font->texture[i] != 0) {
                fn_8048CD8C(font->texture[i]);
            }
            font->texture[i] = 0;
        }
        RwFreeListFree(lbl_805E1950.fontFreeList, font);
        return 1;
    }
    return 0;
}


/* Opens a metrics file for reading. Kept as an inline of its own: its result's copy is a
 * neighbour of the path cursor in the colouring, which retail's registers need (wave 56). */
static inline void *FontOpenFile(const RwChar *path) {
    return fn_8047A178(path, "r");
}

/* The search along the font path for name.met: the path is filled one directory at a time and
 * the first file that opens is returned. An inline function of its own (wave 52): retail starts
 * the loop with `li r4,0; lwz p; mr r28,r4`, the file's zero a copy of the counter's, which
 * GC 1.3.2 gives only for a loop expanded from an inline function whose counter is its own local
 * (probes/RenderWare_Rt2dFont_W52R4.py; every order of its locals and of their set-up, and the
 * cursor, counter or file as parameters instead, give the same code, W52R4b.py). Wave 56: the
 * registers need the cursor numbered below the other locals (declared first) and one more
 * neighbour for it, the open call's result copy through FontOpenFile (colsim; probes/
 * RenderWare_Rt2dFont_W56R4.py fm_op1: either change alone leaves 39-51 rows). */
static inline void *FontFindMetrics(const RwChar *name, RwChar *path) {
    const RwChar *p;
    s32 c;
    void *file;
    s32 i;

    i = 0;
    file = 0;
    p = lbl_805E1950.fontPath;
    do {
        c = *(const u8 *)p;
        if (c == ';' || (RwChar)c == 0) {
            path[i] = 0;
            lbl_805F15B4->stringFuncs.rwstrcat(path, name);
            lbl_805F15B4->stringFuncs.rwstrcat(path, ".met");
            file = FontOpenFile(path);
            i = 0;
        } else {
            path[i] = c;
            i++;
        }
        p++;
    } while ((RwChar)c != 0 && file == 0);
    return file;
}

/* The default font reader (fn_80473CE0 calls it): looks for name.met along the font path and
 * hands the file to the reader of its metrics format.
 * NonMatching (99.2%, 39 rows): retail's instructions since wave 52, with other saved registers:
 * retail keeps the file in r28, the path cursor in r27 (the globals' base register, which it
 * replaces), the path in r26 and the name in r25; ours r28, r25, r27, r26. The colouring is
 * stuck (the font and the globals' base are pushed on cost); colsim finds no single change, its
 * closest (the character's node with two neighbours more) still swaps the character and the
 * cursor. shapesearch (decl, hoist, split, pragma, depth 2) on this function and on the helper
 * leaves the code unchanged. */
Rt2dFont *fn_804737E4(const RwChar *name) {
    Rt2dFont *font = FontCreate();
    RwChar line[0x100];
    RwChar buffer[0x80];
    void *file;
    s32 i;
    Rt2dFont *result;
    RwChar *path;
    s32 length;

    if (font == 0) {
        return 0;
    }
    length = rwstrlen(lbl_805E1950.fontPath);
    i = rwstrlen(name) + 5;
    path = (RwChar *)RwMalloc(length + i, 0x10190);
    if (path != 0) {
        file = FontFindMetrics(name, path);

        result = 0;
        if (file != 0) {
            fn_8047A518(line, sizeof(line), file);
            if (lbl_805F15B4->stringFuncs.rwstrcmp(line, "METRICS1\n") == 0) {
                result = fn_8047149C(font, buffer, file, line);
            } else if (lbl_805F15B4->stringFuncs.rwstrcmp(line, "METRICS2\n") == 0) {
                result = fn_80471A54(font, buffer, file, line);
            } else if (lbl_805F15B4->stringFuncs.rwstrcmp(line, "METRICS3\n") == 0) {
                result = fn_804724AC(font, buffer, file, line);
            }
            fn_8047A388(file);
        }
        RwFree(path);
        if (result != font) {
            fn_804736CC(font);
            font = 0;
        }
    } else {
        fn_804736CC(font);
        font = 0;
    }
    return font;
}

/* Rt2dFontRead: reads a font through the toolkit's reader. */
Rt2dFont *fn_80473CE0(const RwChar *name) {
    return lbl_805E1950.fontRead(name);
}

/* Rt2dFontShow: shows a string through the font's own show function. */
Rt2dFont *fn_80473D10(Rt2dFont *font, const RwChar *string, f32 height, RwV2d *anchor,
                      Rt2dBrush *brush) {
    return font->show(font, string, height, anchor, brush);
}

/* Lists the characters the font has a glyph for; returns their count. */
s32 fn_80473D38(Rt2dFont *font, s32 *chars) {
    s32 i;
    s32 count = 0;

    for (i = 0; i < 128; i++) {
        if (font->map[i] >= 0) {
            chars[count] = i;
            count++;
        }
    }
    for (i = 0; (u32)i < (u32)font->wideCount; i++) {
        if (font->wideMap[i] >= 0) {
            chars[count] = i + font->wideBase;
            count++;
        }
    }
    return count;
}

/* Rt2dFontTexDictionarySet: the texture dictionary fonts read their textures from. */
RwTexDictionary *fn_80473E8C(RwTexDictionary *dict) {
    lbl_805E1950.currentTexDict = dict;
    return dict;
}
