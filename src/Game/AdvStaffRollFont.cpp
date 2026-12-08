/* The staff roll's font (class name inferred; see Game/AdvStaffRoll.h): draws the lines of a page
 * character by character from the font texture of staffroll/StaffRoll.txd, with %C colour and %S
 * size escapes, and the logo for lines of type 2. The file name and all names are inferred.
 * Definitions are in reverse address order (deferred inlining emits functions last-defined
 * first). */
#include "Game/AdvStaffRoll.h"
#include <dolphin/types.h>
#include "size_assert.h"

/* The game state (struct name unknown; see Game/AdvMemoryCheck.cpp). */
struct UnkGameState_8057D6A0 {
    /* 0x000 */ u8 field_0x0[0x40];
    /* 0x040 */ s32 m_region; /* 0 Japan (meaning inferred; see Game/AdvLogo.cpp) */
    /* 0x044 */ u8 field_0x44[0x150 - 0x44];
};
SIZE_ASSERT(UnkGameState_8057D6A0, 0x150);

extern UnkGameState_8057D6A0 lbl_8057D6A0;

extern "C" {
/* RwTexDictionaryFindNamedTexture (name inferred from its use). */
RwTexture *fn_8048CFFC(RwTexDictionary *dict, const char *name);
}

using namespace AdvReal::StaffRoll;

/* The text colour before any escape. */
// lbl_805FA218: white
static const RwRGBA lbl_805FA218 = {255, 255, 255, 255};

UnkFont_803424B0::UnkFont_803424B0(Context *context, RwTexDictionary *textures) {
    File *file = context->m_file;
    m_baseScale = file->m_scale;
    m_scale = m_baseScale;
    m_spacing = file->m_spacing;
    m_glyphs = file->m_glyphs;
    m_glyphCount = file->m_glyphCount;
    m_textures = textures;
    m_texelU = 0.0f;
    m_texelV = 0.0f;
    for (int i = 0; i < 4; i++) {
        m_vertices[i].z = 0.1f;
        m_vertices[i].emissiveColor = lbl_805FA218;
    }
    m_offsetY = 0;
    m_offsetX = 0;
}

UnkFont_803424B0::~UnkFont_803424B0() {}

void UnkFont_803424B0::fn_80342DB8(s32 x, s32 y) {
    m_offsetX = x;
    m_offsetY = y;
}

void UnkFont_803424B0::fn_80342D7C(const RwRGBA &color) {
    for (int i = 0; i < 4; i++) {
        m_vertices[i].emissiveColor = color;
    }
}

// fn_80342CDC: bind texture
void UnkFont_803424B0::fn_80342CDC() {
    RwTexture *texture = fn_8048CFFC(m_textures, "font");
    if (texture != 0) {
        RwRaster *raster = texture->raster;
        m_texelU = 1.0f / raster->width;
        m_texelV = 1.0f / raster->height;
        lbl_805F15B4->fpRenderStateSet(rwRENDERSTATETEXTURERASTER, raster);
    }
}

// fn_80342B94: draw line
void UnkFont_803424B0::fn_80342B94(const Line *line) {
    m_scale = m_baseScale;
    s32 x = line->m_x + m_offsetX;
    if (line->m_type != 2) {
        const char *text = line->m_text;
        s32 spacing = m_spacing;
        float scale = m_scale;
        const Glyph *space = GetGlyph(' ');
        s32 y = line->m_y + m_offsetY;
        s32 spaceWidth = spacing + (s32)(scale * space->m_width);
        while (*text != 0) {
            if (*text == ' ') {
                x += spaceWidth;
            } else if (*text == '%' && *++text != '%') {
                text = fn_803424B0(text);
                continue;
            } else {
                fn_80342960(&x, y, *text);
                x += m_spacing;
            }
            text++;
        }
    } else {
        fn_80342794(x, line->m_y + m_offsetY, line->m_text);
    }
}

// fn_80342960: draw glyph
void UnkFont_803424B0::fn_80342960(s32 *x, s32 y, u8 c) {
    const Glyph *glyph = GetGlyph(c);
    if (glyph != 0) {
        s32 right = *x + (s32)(glyph->m_width * m_scale);
        s32 top = y - (s32)(glyph->m_height * m_scale);
        float u0 = glyph->m_u * m_texelU;
        float v0 = glyph->m_v * m_texelV;
        float u1 = m_texelU * (glyph->m_u + glyph->m_width);
        float v1 = m_texelV * (glyph->m_v + glyph->m_height);
        m_vertices[0].x = *x;
        m_vertices[0].y = top;
        m_vertices[0].u = u0;
        m_vertices[0].v = v0;
        m_vertices[1].x = *x;
        m_vertices[1].y = y;
        m_vertices[1].u = u0;
        m_vertices[1].v = v1;
        m_vertices[2].x = right;
        m_vertices[2].y = top;
        m_vertices[2].u = u1;
        m_vertices[2].v = v0;
        m_vertices[3].x = right;
        m_vertices[3].y = y;
        m_vertices[3].u = u1;
        m_vertices[3].v = v1;
        lbl_805F15B4->fpIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_vertices, 4);
        *x = right;
    }
}

// fn_80342794: draw logo
void UnkFont_803424B0::fn_80342794(s32 x, s32 y, const char *text) {
    const char *name;
    switch (lbl_8057D6A0.m_region) {
    case 0:
        name = "segalogo_j";
        break;
    default:
        name = "segalogo_e";
        break;
    }
    RwTexture *texture = fn_8048CFFC(m_textures, name);
    if (texture != 0) {
        RwRaster *raster = texture->raster;
        float left = x;
        float right = x + raster->width;
        float top = y;
        float bottom = y + raster->height;
        void *previous;
        lbl_805F15B4->fpRenderStateGet(rwRENDERSTATETEXTURERASTER, &previous);
        m_vertices[0].x = left;
        m_vertices[0].y = top;
        m_vertices[0].u = 0.0f;
        m_vertices[0].v = 0.0f;
        m_vertices[1].x = left;
        m_vertices[1].y = bottom;
        m_vertices[1].u = 0.0f;
        m_vertices[1].v = 1.0f;
        m_vertices[2].x = right;
        m_vertices[2].y = top;
        m_vertices[2].u = 1.0f;
        m_vertices[2].v = 0.0f;
        m_vertices[3].x = right;
        m_vertices[3].y = bottom;
        m_vertices[3].u = 1.0f;
        m_vertices[3].v = 1.0f;
        lbl_805F15B4->fpRenderStateSet(rwRENDERSTATETEXTURERASTER, raster);
        lbl_805F15B4->fpIm2DRenderPrimitive(rwPRIMTYPETRISTRIP, m_vertices, 4);
        lbl_805F15B4->fpRenderStateSet(rwRENDERSTATETEXTURERASTER, previous);
    }
}

/* A two-digit hexadecimal value (name inferred). Retail reads the second character for both
 * digits and shifts the first by 8, so only that character counts. */
static inline u8 ParseHex(const char *text) {
    s32 digits[2] = {0, 0};
    for (int i = 0; i < 2; i++) {
        if (text[1] >= '0' && text[1] <= '9') {
            digits[i] = text[1] - '0';
        } else if (text[1] >= 'a' && text[1] <= 'f') {
            digits[i] = text[1] - 'a' + 10;
        } else if (text[1] >= 'A' && text[1] <= 'F') {
            digits[i] = text[1] - 'A' + 10;
        }
    }
    return digits[0] << 8 | digits[1];
}

/* NonMatching (85%): retail reloads text[1] in every pass of ParseHex's loop; GC/2.7 hoists the
 * load out of the loop for every shape tried (a local char, a pointer or reference parameter, the
 * digits as a struct member, through a pointer or volatile), and keeps p in r4 instead of r5.
 * Wave 42 (probes/Game_AdvStaffRollFont_W42*.py, 23 more): the hoist is not the loop-invariant
 * pass: `#pragma opt_loop_invariants off` (and -opt noloop/noloopinvariants, opt_pointer_analysis,
 * opt_partial, opt_strength_reduction, opt_lifetimes, opt_dead_assignments, opt_unroll_loops off)
 * leaves the code byte for byte; only -O2 keeps the load in the loop, without the counted loop.
 * A volatile read of the character (54 rows of 98) reloads it but promotes it once where retail
 * promotes it again in each test; a char local in or out of the loop, a non-const or non-static
 * helper, an int return and the digits through a pointer are worse. Wave 43: the
 * common-subexpression, loop-invariant, lifetime, pointer-analysis and propagation pragmas around
 * ParseEscape, alone, in pairs and in threes, keep the hoist (98 rows or more;
 * probes/Game_AdvStaffRollFont_W43.py). Linked as Matching, the DOL differs only inside it.
 * Wave 47 (probes/Game_AdvStaffRollFont_W47.py): the volatile read (one load per pass, 54 rows)
 * as a char, const char or s8 local, under opt_propagation, opt_lifetimes or opt_dead_assignments
 * off stays at 54; with opt_common_subs off it is 149. */
/* Wave 49 (agent g3, probes/Game_AdvStaffRollFont_W49g3.py): not a register residue. The index
 * written (i & 0) + 1, i * 0 + 1, i - i + 1 and (text + i)[1 - i] is folded and hoisted the same
 * (98 rows). The load leaves the loop before scheduling, so tools/schedtrace.py does not bear on it:
 * the scheduler only orders instructions inside one block. */
/* Wave 51 (agent M8, probes/Game_AdvStaffRollFont_W51M8.py): the digit stored through a pointer
 * that might alias the text (&digits[i], digits + i, a moving pointer, a char-pointer cast) does
 * not keep the load in the loop (153 to 258 rows); optimization_level 3, opt_unroll_loops,
 * opt_vectorize_loops, optimize_for_size, opt_dead_code and opt_strength_reduction around
 * ParseEscape or ParseHex leave the 98 rows; optimization_level 2 keeps the load in the loop but
 * gives up the counted loop (118 rows). */
/* Wave 52 (agent G4, probes/Game_AdvStaffRollFont_W52G4.py): ParseHex writing to its parameter
 * (`text = text`, `text += 0`, a cast, at the top, in the loop or in its step) or reading through a
 * copy made in the loop leaves the hoist and the 98 rows. */
/* Wave 53 (agent G3, probes/Game_AdvStaffRollFont_W53G3.py): the hoisted value is the first
 * test's lbz + extsb (the block that runs every pass; the later tests re-extend in the loop). A
 * while loop and a u32 counter keep it (98 rows); do-while and goto loops lose the counted loop
 * (226), the range tests through an inline InRange(c, lo, hi) change the code (160). */
/* Wave 55 (agent G2, probes/Game_AdvStaffRollFont_W55G2.py): flipped to Matching in a worktree,
 * main.dol differs only inside this function (the section size gaps -1/-3 are absorbed). The hoist
 * is GC/2.7's loop-invariant motion and it ignores almost every store: a store in the loop to a
 * global, through an unknown global pointer (s32 or char), through an int- or char-cast address of
 * digits, or a volatile digits array leave the load hoisted; only a store through text itself
 * (`text[3] = 0`) keeps it in the loop. An unknown trip count (global bound, the bound as a
 * parameter or local, i started from digits[0]) still hoists; s8/s16/u8 counters lose the counted
 * loop and still hoist; ParseHex defined after the caller, a reference or const-reference text
 * parameter, a char-reference parameter, non-const text, digits as an out parameter and
 * opt_pointer_analysis on/off do not change it. `switch (p[-1])` gives 97 rows (retail's
 * prologue order needs p formed before the switch load). */
/* Wave 56 (agent G2, probes/Game_AdvStaffRollFont_W56G2.py): the hoist treats a load through a
 * parameter pointer as killed only by a store through that pointer. A call in the loop leaves
 * text[1] hoisted (236-237 rows), but the same byte read from a global array stays in the loop
 * after a call (236) and is hoisted without one (121); read through a global pointer, the pointer
 * and the byte are both hoisted (154). The store through text kept at the loop's top,
 * `((char *)text)[1] = text[1];`, gives retail's loop body but 140 rows: it also stops the
 * optimizer sharing the {0, 0} initialiser of digits (the copy at 8(r1)) between the three
 * expansions, and the prologue order stays wrong. Pragmas not tried before (mwcceppc's option
 * names): opt_pointer_analysis_mode addr/ansi/type (with opt_pointer_analysis on too),
 * opt_strength_reduction_strict, ppc_unroll_speculative, opt_unroll_count 1: 98 rows; peephole
 * off 112, scheduling off 117; opt_common_subs off or global_optimizer off for the whole file 173.
 * A compiler build whose loop-invariant motion counts the indexed store digits[i] (or any store)
 * as a possible write to *text would keep the load in the loop as retail does; treated as a
 * compiler-version blocker. */
/* Wave 57 (agent G2, probes/Game_AdvStaffRollFont_W57G2.py): the whole unit under every GC
 * compiler: only 2.5, 2.6 and 2.7 match the other eight functions (1.3: this one 67 rows, four
 * others wrong; 1.3.2: 84; 2.0: 86 with fn_80342D7C 16 rows), so GC/2.7 stands. Kept hoisted (98
 * rows): ParseHex on a char * (cast at the calls, p non-const too), a pointer array, digits'
 * address taken outside the loop (a pointer or reference read after it, *digits, (void)&digits);
 * a struct holding the pointer 100, a const s8 * 116, a const u8 * read cast to s8 87.
 * optimization_level 3 with any one opt_* pragma off: 98 (opt_common_subs off 173). */
/* Wave 58 (agent G2, probes/Game_AdvStaffRollFont_W58G2.py; schedtrace): with
 * `#pragma scheduling off` around this function (117 rows) the first 0x28 bytes match retail, so
 * the entry block is a scheduling difference on top of the hoist. GC/2.7's scheduler gives
 * retail's `stwu; addi r5,r4,1; lbz r0,0(r4)` only when the switch's load has a memory edge from
 * the stwu (a load through text treated as one that may alias the stack) and p is kept off r4: a
 * leaf function's code starts in block 2, which pass 0 schedules, so the load is urgent and moves
 * first. Together with the load ParseHex's loop keeps, this points to loads through text being
 * worst-case aliased in the original build; no source form found. switch (p[-1]) 97; the switch
 * at the top with p advanced afterwards 140; do-while(0), a label, a goto or for(;;) around it,
 * a volatile read of *text, the pointer through integer casts, ParseHex as a cursor advancing p
 * (by reference or pointer), scheduling twice: 98; scheduling once 120. */
// fn_803424B0: parse escape
const char *UnkFont_803424B0::fn_803424B0(const char *text) {
    const char *p = text + 1;
    switch (*text) {
    case 'C': {
        u8 alpha = m_vertices[0].emissiveColor.alpha;
        u8 red = ParseHex(p);
        u8 green = ParseHex(p + 2);
        u8 blue = ParseHex(p + 4);
        p += 7;
        for (int i = 0; i < 4; i++) {
            m_vertices[i].emissiveColor.red = red;
            m_vertices[i].emissiveColor.green = green;
            m_vertices[i].emissiveColor.blue = blue;
            m_vertices[i].emissiveColor.alpha = alpha;
        }
        break;
    }
    case 'S':
        if (*p == '+' || *p == '-') {
            float sign;
            if (*p == '+') {
                sign = 1.0f;
            } else {
                sign = -1.0f;
            }
            if (p[1] >= '0' && p[1] <= '9') {
                m_scale = m_baseScale * (0.1f * (sign * (p[1] - '0')) + 1.0f);
            }
            p += 2;
        }
        break;
    }
    return p;
}
