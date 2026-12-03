/* CRI MPV (Sofdec video decoder, "CRI MPV/GC Ver.1.958 Build:Feb 28 2005 19:36:10"): the DCT
 * coefficient decoders of one 8x8 block, 0x803E0D08..0x803ED5D8 (agent c5, wave 45).
 *
 * Extent, from the binary:
 *  - .text 0x803E0D08..0x803ED5D8: three decoders of about 17 KB each, which the MPV core stores
 *    as function pointers in its handle (0x803D8650..0x803D86E0: +0x133C always gets
 *    fn_803E0D08, +0x1338 gets fn_803E51A0 or fn_803E93D0 depending on +0x1334).  The next file
 *    starts at 0x803ED5D8 (its functions are listed in the .rodata table at 0x80518560).
 *  - .rodata 0x80518548..0x80518560: one constant pool shared by the three (0.0 for the block
 *    clear, the int-to-float bias 0x4330000080000000 and 0.125f for the DC term, padded to 8),
 *    so the three are one file.  The 16 bytes before it belong to CRI/mpv_optstub.c.
 *  - .data 0x805690B0..0x80569CB0: the three 256-entry jump tables of the switches.
 *  - no .bss or small data.
 *
 * What they do: each decodes the run/level codes of one block from the bit reader in the first
 * argument (MPEG-1 DCT coefficient table: one switch case per 8-bit look-ahead, every short code
 * that fits in those 8 bits decoded in the case itself, the long codes through the tables in the
 * reader), dequantises them with the block's quantiser matrix and scale and writes them, scaled
 * by a per-position factor, as floats in scan order.  They return the last position, negated
 * when the block has more than one coefficient.  fn_803E0D08 is the non-intra decoder (it
 * clears the block first and decodes the special first code "1s"); fn_803E51A0 and fn_803E93D0
 * are intra decoders that differ only in the DC term.
 *
 * The switch cases are generated from the MPEG-1 table (build tool kept out of the tree); the
 * macros below are the case bodies.  Built with cflags_cri_mpv (C, -O4,p, no small data).
 * Functions keep their fn_ names: no string in the binary names them.
 *
 * Status (wave 50): Matching, 3/3.  fn_803E0D08's last two rows (retail issues the multiply
 * (2 * level + 1) * qscale before the reload of the position in the first coefficient's
 * dequantisation) closed by masking the level, (level & 0x7FFFFFFF) << 1: the dead clrlwi the
 * allocator deletes makes GC/2.7 schedule that block again after allocation (see the comment
 * there).  About 25 spellings tried in wave 45 (statement order, chained stores, casts, field
 * types, operand order, pragmas, declaration orders, GC 1.3.2-2.7, -O4,s) had left it as it was.
 * Source levers found here: the shifted look-ahead must be the same variable (w <<= 1; a copy
 * lets GC/2.7 fold the shift into later masks), and in the table-9 case the shift sits inside
 * the index expression; the DC predictor is read and written through blk->dcpred (a local
 * pointer takes a saved register of its own); the initial current word is a variable of its
 * own (c0) in the intra decoders. */
#include <dolphin/types.h>
#include "CRI/c5.h"

#define MPV_SKIP(n)                                     \
    bits += (n);                                        \
    if (bits >= 32) {                                   \
        bits -= 32;                                     \
        cur = next << bits;                             \
        next = *ptr++;                                  \
    } else {                                            \
        cur <<= (n);                                    \
    }

#define MPV_PEEK()                                      \
    w = cur;                                            \
    if (bits != 0) {                                    \
        w |= next >> (32 - bits);                       \
    }

#define MPV_COEF_P(run, level, neg)                                    \
    scan += (run) + 1;                                                 \
    blk->pos = *scan;                                                  \
    v = ((2 * (level) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;  \
    v = (v - 1) | 1;                                                   \
    if (neg) {                                                         \
        v = -v;                                                        \
    }                                                                  \
    blk->out[blk->pos] = (float)v * ctx->scale[blk->pos];

#define MPV_COEF_I(run, level, neg)                                \
    scan += (run) + 1;                                             \
    blk->pos = *scan;                                              \
    v = ((2 * (level)) * blk->qscale * blk->qmat[blk->pos]) >> 4;  \
    v = (v - 1) | 1;                                               \
    if (neg) {                                                     \
        v = -v;                                                    \
    }                                                              \
    blk->out[blk->pos] = (float)v * ctx->scale[blk->pos];

#define MPV_DEQUANT_P()                                                      \
    v = (((blk->level << 1) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;  \
    v = (v - 1) | 1;                                                         \
    if (blk->sign) {                                                         \
        v = -v;                                                              \
    }                                                                        \
    blk->out[blk->pos] = (float)v * ctx->scale[blk->pos];

#define MPV_DEQUANT_I()                                                \
    v = ((blk->level << 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;  \
    v = (v - 1) | 1;                                                   \
    if (blk->sign) {                                                   \
        v = -v;                                                        \
    }                                                                  \
    blk->out[blk->pos] = (float)v * ctx->scale[blk->pos];

#define MPV_COEF_VAR(q)                                 \
    scan = (s8 *)(blk->run + (u32)scan);                \
    blk->pos = *++scan;                                 \
    MPV_DEQUANT_##q()

#define MPV_ESCAPE(w)                                   \
    lvl = (u16)((w) >> 11) >> 2;                        \
    blk->run = (s8)((u32)lvl >> 8);                     \
    lvl = (s8)lvl;                                      \
    blk->len = 20;                                      \
    if ((lvl & 0x7F) == 0) {                            \
        lvl = (lvl << 1) | (u8)((w) >> 5);              \
        blk->len += 8;                                  \
    }                                                   \
    if (lvl < 0) {                                      \
        blk->sign = 1;                                  \
        lvl = -lvl;                                     \
    } else {                                            \
        blk->sign = 0;                                  \
    }                                                   \
    blk->level = lvl;

#define MPV_TAB9(w, b)                                  \
    e = ctx->vlc9[(b) / 2];                             \
    blk->run = e & 0xFF;                                \
    if (blk->run != 0x40) {                             \
        blk->len = e >> 16;                             \
        blk->level = (s8)(e >> 8);                      \
        blk->sign = ((w) >> (33 - blk->len)) & 1;       \
    } else {                                            \
        MPV_ESCAPE(w)                                   \
    }

#define MPV_LONGTAIL()                                  \
    blk->run = e & 0xFF;                                \
    blk->level = (s8)(e >> 8);                          \
    blk->sign = w & 1;

#define MPV_E11() blk->len = 11; w >>= 22; e = ctx->vlc11[w >> 1];
#define MPV_E13() blk->len = 13; w >>= 20; e = ctx->vlc13[w >> 1];
#define MPV_E14() blk->len = 14; w >>= 19; e = ctx->vlc14[w >> 1];
#define MPV_E15() blk->len = 15; w = (w << 9) >> 27; e = ctx->vlc15[w >> 1];
#define MPV_E16() blk->len = 16; w = (w << 10) >> 27; e = ctx->vlc16[w >> 1];
#define MPV_E17() blk->len = 17; w = (w << 11) >> 27; e = ctx->vlc17[w >> 1];

#define MPV_LONG0(w, q)                                 \
    w <<= 1;                                            \
    if (w >> 24) {                                      \
        MPV_E14()                                       \
    } else if ((s32)(w << 8) < 0) {                     \
        MPV_E15()                                       \
    } else if ((s32)(w << 9) < 0) {                     \
        MPV_E16()                                       \
    } else {                                            \
        MPV_E17()                                       \
    }                                                   \
    MPV_LONGTAIL()                                      \
    MPV_SKIP(blk->len)                                  \
    MPV_COEF_VAR(q)

#define MPV_LONG1(w, q)                                 \
    w <<= 1;                                            \
    MPV_E13()                                           \
    MPV_LONGTAIL()                                      \
    MPV_SKIP(blk->len)                                  \
    MPV_COEF_VAR(q)

#define MPV_LONG2(w, q)                                 \
    w <<= 1;                                            \
    MPV_E11()                                           \
    MPV_LONGTAIL()                                      \
    MPV_SKIP(blk->len)                                  \
    MPV_COEF_VAR(q)

#define MPV_LONGESC(w, q)                               \
    w <<= 1;                                            \
    MPV_ESCAPE(w)                                       \
    MPV_COEF_VAR(q)                                     \
    MPV_SKIP(blk->len)

#define MPV_LONGTAB9(w, q)                              \
    MPV_TAB9(w, (w <<= 1) >> 24)                        \
    MPV_SKIP(blk->len)                                  \
    MPV_COEF_VAR(q)

s32 fn_803E0D08(MpvCoefCtx *ctx, MpvCoefBlk *blk) {
    double *clr;
    u32 w;
    s8 *scan;
    u32 cur;
    u32 next;
    s32 bits;
    u32 *ptr;
    u32 e;
    s32 lvl;
    s32 v;

    clr = (double *)blk->out;
    clr[0] = 0.0; clr[1] = 0.0; clr[2] = 0.0; clr[3] = 0.0;
    clr[4] = 0.0; clr[5] = 0.0; clr[6] = 0.0; clr[7] = 0.0;
    clr[8] = 0.0; clr[9] = 0.0; clr[10] = 0.0; clr[11] = 0.0;
    clr[12] = 0.0; clr[13] = 0.0; clr[14] = 0.0; clr[15] = 0.0;
    clr[16] = 0.0; clr[17] = 0.0; clr[18] = 0.0; clr[19] = 0.0;
    clr[20] = 0.0; clr[21] = 0.0; clr[22] = 0.0; clr[23] = 0.0;
    clr[24] = 0.0; clr[25] = 0.0; clr[26] = 0.0; clr[27] = 0.0;
    clr[28] = 0.0; clr[29] = 0.0; clr[30] = 0.0; clr[31] = 0.0;

    bits = ctx->bits;
    cur = ctx->cur;
    next = ctx->next;
    ptr = ctx->ptr;

    MPV_PEEK()
    if ((s32)w < 0) {
        blk->sign = (w >> 30) & 1;
        blk->level = 1;
        blk->run = 0;
        blk->len = 2;
    } else {
        w <<= 1;
        switch (w >> 24) {
        default:
            MPV_TAB9(w, w >> 24)
            goto first;
        case 4: case 5: case 6: case 7:
            MPV_E11()
            break;
        case 2: case 3:
            MPV_E13()
            break;
        case 1:
            MPV_E14()
            break;
        case 0:
            if ((s32)(w << 8) < 0) {
                MPV_E15()
            } else if ((s32)(w << 9) < 0) {
                MPV_E16()
            } else {
                MPV_E17()
            }
            break;
        }
        MPV_LONGTAIL()
    }
first:
    MPV_SKIP(blk->len)
    scan = ctx->scan + blk->run;
    blk->pos = blk->first = *scan;
    /* The mask changes nothing (the shift drops bit 31 anyway), but GC/2.7 folds the clrlwi into
     * the shift and the register allocator then deletes the dead clrlwi, so this block is
     * scheduled a second time, after allocation.  That pass sees the sign test and the lbzx share
     * r0, so the lbzx still waits on the compare when the multiply and the reload of blk->pos are
     * both urgent, and the multiply goes first on height, as in retail (wave 50, schedtrace). */
    v = ((((blk->level & 0x7FFFFFFF) << 1) + 1) * blk->qscale * blk->qmat[blk->pos]) >> 4;
    v = (v - 1) | 1;
    if (blk->sign) {
        v = -v;
    }
    blk->out[blk->pos] = (float)v * ctx->scale[blk->pos];

    for (;;) {
        MPV_PEEK()
        switch (w >> 24) {
        case 0xFF: case 0xFD: case 0xFC:
            MPV_COEF_P(0, 1, 1)
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(6)
            continue;
        case 0xFB: case 0xF9: case 0xF8:
            MPV_COEF_P(0, 1, 1)
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(6)
            continue;
        case 0xEF: case 0xEE:
            MPV_COEF_P(0, 1, 1)
            MPV_COEF_P(1, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0xED: case 0xEC:
            MPV_COEF_P(0, 1, 1)
            MPV_COEF_P(1, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0xEB:
            MPV_COEF_P(0, 1, 1)
            MPV_COEF_P(2, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0xEA:
            MPV_COEF_P(0, 1, 1)
            MPV_COEF_P(2, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0xE9:
            MPV_COEF_P(0, 1, 1)
            MPV_COEF_P(0, 2, 1)
            MPV_SKIP(8)
            continue;
        case 0xE8:
            MPV_COEF_P(0, 1, 1)
            MPV_COEF_P(0, 2, 0)
            MPV_SKIP(8)
            continue;
        case 0xE7: case 0xE6: case 0xE5: case 0xE4: case 0xE3: case 0xE2: case 0xE1: case 0xE0:
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(3)
            continue;
        case 0xDF: case 0xDD: case 0xDC:
            MPV_COEF_P(0, 1, 0)
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(6)
            continue;
        case 0xDB: case 0xD9: case 0xD8:
            MPV_COEF_P(0, 1, 0)
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(6)
            continue;
        case 0xCF: case 0xCE:
            MPV_COEF_P(0, 1, 0)
            MPV_COEF_P(1, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0xCD: case 0xCC:
            MPV_COEF_P(0, 1, 0)
            MPV_COEF_P(1, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0xCB:
            MPV_COEF_P(0, 1, 0)
            MPV_COEF_P(2, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0xCA:
            MPV_COEF_P(0, 1, 0)
            MPV_COEF_P(2, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0xC9:
            MPV_COEF_P(0, 1, 0)
            MPV_COEF_P(0, 2, 1)
            MPV_SKIP(8)
            continue;
        case 0xC8:
            MPV_COEF_P(0, 1, 0)
            MPV_COEF_P(0, 2, 0)
            MPV_SKIP(8)
            continue;
        case 0xC7: case 0xC6: case 0xC5: case 0xC4: case 0xC3: case 0xC2: case 0xC1: case 0xC0:
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(3)
            continue;
        case 0x7F: case 0x7E:
            MPV_COEF_P(1, 1, 1)
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0x7D: case 0x7C:
            MPV_COEF_P(1, 1, 1)
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0x77:
            MPV_COEF_P(1, 1, 1)
            MPV_COEF_P(1, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x76:
            MPV_COEF_P(1, 1, 1)
            MPV_COEF_P(1, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x75: case 0x74: case 0x73: case 0x72: case 0x71: case 0x70:
            MPV_COEF_P(1, 1, 1)
            MPV_SKIP(4)
            continue;
        case 0x6F: case 0x6E:
            MPV_COEF_P(1, 1, 0)
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0x6D: case 0x6C:
            MPV_COEF_P(1, 1, 0)
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0x67:
            MPV_COEF_P(1, 1, 0)
            MPV_COEF_P(1, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x66:
            MPV_COEF_P(1, 1, 0)
            MPV_COEF_P(1, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x65: case 0x64: case 0x63: case 0x62: case 0x61: case 0x60:
            MPV_COEF_P(1, 1, 0)
            MPV_SKIP(4)
            continue;
        case 0x5F:
            MPV_COEF_P(2, 1, 1)
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x5E:
            MPV_COEF_P(2, 1, 1)
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x5B: case 0x5A: case 0x59: case 0x58:
            MPV_COEF_P(2, 1, 1)
            MPV_SKIP(5)
            continue;
        case 0x57:
            MPV_COEF_P(2, 1, 0)
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x56:
            MPV_COEF_P(2, 1, 0)
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x53: case 0x52: case 0x51: case 0x50:
            MPV_COEF_P(2, 1, 0)
            MPV_SKIP(5)
            continue;
        case 0x4F:
            MPV_COEF_P(0, 2, 1)
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x4E:
            MPV_COEF_P(0, 2, 1)
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x4B: case 0x4A: case 0x49: case 0x48:
            MPV_COEF_P(0, 2, 1)
            MPV_SKIP(5)
            continue;
        case 0x47:
            MPV_COEF_P(0, 2, 0)
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x46:
            MPV_COEF_P(0, 2, 0)
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x43: case 0x42: case 0x41: case 0x40:
            MPV_COEF_P(0, 2, 0)
            MPV_SKIP(5)
            continue;
        case 0x3F: case 0x3D: case 0x3C:
            MPV_COEF_P(3, 1, 1)
            MPV_SKIP(6)
            continue;
        case 0x3B: case 0x39: case 0x38:
            MPV_COEF_P(3, 1, 0)
            MPV_SKIP(6)
            continue;
        case 0x37: case 0x35: case 0x34:
            MPV_COEF_P(4, 1, 1)
            MPV_SKIP(6)
            continue;
        case 0x33: case 0x31: case 0x30:
            MPV_COEF_P(4, 1, 0)
            MPV_SKIP(6)
            continue;
        case 0x2F: case 0x2D: case 0x2C:
            MPV_COEF_P(0, 3, 1)
            MPV_SKIP(6)
            continue;
        case 0x2B: case 0x29: case 0x28:
            MPV_COEF_P(0, 3, 0)
            MPV_SKIP(6)
            continue;
        case 0x27: case 0x26: case 0x25: case 0x24: case 0x23: case 0x22: case 0x21: case 0x20:
            MPV_LONGTAB9(w, P)
            continue;
        case 0x1F: case 0x1E:
            MPV_COEF_P(5, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0x1D: case 0x1C:
            MPV_COEF_P(5, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0x1B: case 0x1A:
            MPV_COEF_P(1, 2, 1)
            MPV_SKIP(7)
            continue;
        case 0x19: case 0x18:
            MPV_COEF_P(1, 2, 0)
            MPV_SKIP(7)
            continue;
        case 0x17: case 0x16:
            MPV_COEF_P(6, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0x15: case 0x14:
            MPV_COEF_P(6, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0x13: case 0x12:
            MPV_COEF_P(7, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0x11: case 0x10:
            MPV_COEF_P(7, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0x0F:
            MPV_COEF_P(8, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x0E:
            MPV_COEF_P(8, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x0D:
            MPV_COEF_P(0, 4, 1)
            MPV_SKIP(8)
            continue;
        case 0x0C:
            MPV_COEF_P(0, 4, 0)
            MPV_SKIP(8)
            continue;
        case 0x0B:
            MPV_COEF_P(9, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x0A:
            MPV_COEF_P(9, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x09:
            MPV_COEF_P(2, 2, 1)
            MPV_SKIP(8)
            continue;
        case 0x08:
            MPV_COEF_P(2, 2, 0)
            MPV_SKIP(8)
            continue;
        case 0x07: case 0x06: case 0x05: case 0x04:
            MPV_LONGESC(w, P)
            continue;
        case 0x03: case 0x02:
            MPV_LONG2(w, P)
            continue;
        case 0x01:
            MPV_LONG1(w, P)
            continue;
        case 0x00:
            MPV_LONG0(w, P)
            continue;
        case 0xFE:
            MPV_COEF_P(0, 1, 1)
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(8)
            break;
        case 0xFA:
            MPV_COEF_P(0, 1, 1)
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(8)
            break;
        case 0xF7: case 0xF6: case 0xF5: case 0xF4: case 0xF3: case 0xF2: case 0xF1: case 0xF0:
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(5)
            break;
        case 0xDE:
            MPV_COEF_P(0, 1, 0)
            MPV_COEF_P(0, 1, 1)
            MPV_SKIP(8)
            break;
        case 0xDA:
            MPV_COEF_P(0, 1, 0)
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(8)
            break;
        case 0xD7: case 0xD6: case 0xD5: case 0xD4: case 0xD3: case 0xD2: case 0xD1: case 0xD0:
            MPV_COEF_P(0, 1, 0)
            MPV_SKIP(5)
            break;
        case 0xBF: case 0xBE: case 0xBD: case 0xBC: case 0xBB: case 0xBA: case 0xB9: case 0xB8:
        case 0xB7: case 0xB6: case 0xB5: case 0xB4: case 0xB3: case 0xB2: case 0xB1: case 0xB0:
        case 0xAF: case 0xAE: case 0xAD: case 0xAC: case 0xAB: case 0xAA: case 0xA9: case 0xA8:
        case 0xA7: case 0xA6: case 0xA5: case 0xA4: case 0xA3: case 0xA2: case 0xA1: case 0xA0:
        case 0x9F: case 0x9E: case 0x9D: case 0x9C: case 0x9B: case 0x9A: case 0x99: case 0x98:
        case 0x97: case 0x96: case 0x95: case 0x94: case 0x93: case 0x92: case 0x91: case 0x90:
        case 0x8F: case 0x8E: case 0x8D: case 0x8C: case 0x8B: case 0x8A: case 0x89: case 0x88:
        case 0x87: case 0x86: case 0x85: case 0x84: case 0x83: case 0x82: case 0x81: case 0x80:
            MPV_SKIP(2)
            break;
        case 0x7B: case 0x7A: case 0x79: case 0x78:
            MPV_COEF_P(1, 1, 1)
            MPV_SKIP(6)
            break;
        case 0x6B: case 0x6A: case 0x69: case 0x68:
            MPV_COEF_P(1, 1, 0)
            MPV_SKIP(6)
            break;
        case 0x5D: case 0x5C:
            MPV_COEF_P(2, 1, 1)
            MPV_SKIP(7)
            break;
        case 0x55: case 0x54:
            MPV_COEF_P(2, 1, 0)
            MPV_SKIP(7)
            break;
        case 0x4D: case 0x4C:
            MPV_COEF_P(0, 2, 1)
            MPV_SKIP(7)
            break;
        case 0x45: case 0x44:
            MPV_COEF_P(0, 2, 0)
            MPV_SKIP(7)
            break;
        case 0x3E:
            MPV_COEF_P(3, 1, 1)
            MPV_SKIP(8)
            break;
        case 0x3A:
            MPV_COEF_P(3, 1, 0)
            MPV_SKIP(8)
            break;
        case 0x36:
            MPV_COEF_P(4, 1, 1)
            MPV_SKIP(8)
            break;
        case 0x32:
            MPV_COEF_P(4, 1, 0)
            MPV_SKIP(8)
            break;
        case 0x2E:
            MPV_COEF_P(0, 3, 1)
            MPV_SKIP(8)
            break;
        case 0x2A:
            MPV_COEF_P(0, 3, 0)
            MPV_SKIP(8)
            break;
        }
        break;
    }

    ctx->cur = cur;
    ctx->next = next;
    ctx->bits = bits;
    ctx->ptr = ptr;
    blk->pos = (blk->pos != blk->first) ? -blk->pos : blk->pos;
    return blk->pos;
}


/* Intra block, DC from a 16-bit look-ahead whose differential is scaled by 8 (luminance and
 * chrominance share the code here; the DC size table comes with the block).  Stops after the DC
 * term when the picture type is 4 (D-pictures carry no AC coefficients). */
s32 fn_803E51A0(MpvCoefCtx *ctx, MpvCoefBlk *blk) {
    u32 cur;
    u32 next;
    s32 bits;
    u32 *ptr;
    s8 *scan;
    u32 w;
    u32 c0;
    u32 dw;
    s32 half;
    s32 len;
    s32 dc;
    u32 e;
    s32 v;
    s32 lvl;

    bits = ctx->bits;
    c0 = ctx->cur;
    next = ctx->next;
    ptr = ctx->ptr;

    dw = c0 >> 16;
    if (bits > 16) {
        dw |= next >> (48 - bits);
    }
    e = blk->dcsize[dw >> 9];
    dc = e >> 4;
    len = e & 0xF;
    if (dc != 0) {
        dw &= ctx->dcmask[len];
        len += dc;
        dw >>= 16 - len;
        half = 1 << (dc - 1);
        if ((dw & half) == 0) {
            dw += 1 - (half << 1);
        }
        dc = dw << 3;
    }
    bits += len;
    if (bits >= 32) {
        bits -= 32;
        cur = next << bits;
        next = *ptr++;
    } else {
        cur = c0 << len;
    }
    dc += *blk->dcpred;
    *blk->dcpred = dc;
    blk->out[0] = 0.125f * (float)dc;
    blk->pos = blk->first = 0;
    scan = ctx->scan;
    if (ctx->ptype != 4) {
        for (;;) {
            MPV_PEEK()
            switch (w >> 24) {
            case 0xFF: case 0xFD: case 0xFC:
                MPV_COEF_I(0, 1, 1)
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(6)
                continue;
            case 0xFB: case 0xF9: case 0xF8:
                MPV_COEF_I(0, 1, 1)
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(6)
                continue;
            case 0xEF: case 0xEE:
                MPV_COEF_I(0, 1, 1)
                MPV_COEF_I(1, 1, 1)
                MPV_SKIP(7)
                continue;
            case 0xED: case 0xEC:
                MPV_COEF_I(0, 1, 1)
                MPV_COEF_I(1, 1, 0)
                MPV_SKIP(7)
                continue;
            case 0xEB:
                MPV_COEF_I(0, 1, 1)
                MPV_COEF_I(2, 1, 1)
                MPV_SKIP(8)
                continue;
            case 0xEA:
                MPV_COEF_I(0, 1, 1)
                MPV_COEF_I(2, 1, 0)
                MPV_SKIP(8)
                continue;
            case 0xE9:
                MPV_COEF_I(0, 1, 1)
                MPV_COEF_I(0, 2, 1)
                MPV_SKIP(8)
                continue;
            case 0xE8:
                MPV_COEF_I(0, 1, 1)
                MPV_COEF_I(0, 2, 0)
                MPV_SKIP(8)
                continue;
            case 0xE7: case 0xE6: case 0xE5: case 0xE4: case 0xE3: case 0xE2: case 0xE1: case 0xE0:
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(3)
                continue;
            case 0xDF: case 0xDD: case 0xDC:
                MPV_COEF_I(0, 1, 0)
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(6)
                continue;
            case 0xDB: case 0xD9: case 0xD8:
                MPV_COEF_I(0, 1, 0)
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(6)
                continue;
            case 0xCF: case 0xCE:
                MPV_COEF_I(0, 1, 0)
                MPV_COEF_I(1, 1, 1)
                MPV_SKIP(7)
                continue;
            case 0xCD: case 0xCC:
                MPV_COEF_I(0, 1, 0)
                MPV_COEF_I(1, 1, 0)
                MPV_SKIP(7)
                continue;
            case 0xCB:
                MPV_COEF_I(0, 1, 0)
                MPV_COEF_I(2, 1, 1)
                MPV_SKIP(8)
                continue;
            case 0xCA:
                MPV_COEF_I(0, 1, 0)
                MPV_COEF_I(2, 1, 0)
                MPV_SKIP(8)
                continue;
            case 0xC9:
                MPV_COEF_I(0, 1, 0)
                MPV_COEF_I(0, 2, 1)
                MPV_SKIP(8)
                continue;
            case 0xC8:
                MPV_COEF_I(0, 1, 0)
                MPV_COEF_I(0, 2, 0)
                MPV_SKIP(8)
                continue;
            case 0xC7: case 0xC6: case 0xC5: case 0xC4: case 0xC3: case 0xC2: case 0xC1: case 0xC0:
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(3)
                continue;
            case 0x7F: case 0x7E:
                MPV_COEF_I(1, 1, 1)
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(7)
                continue;
            case 0x7D: case 0x7C:
                MPV_COEF_I(1, 1, 1)
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(7)
                continue;
            case 0x77:
                MPV_COEF_I(1, 1, 1)
                MPV_COEF_I(1, 1, 1)
                MPV_SKIP(8)
                continue;
            case 0x76:
                MPV_COEF_I(1, 1, 1)
                MPV_COEF_I(1, 1, 0)
                MPV_SKIP(8)
                continue;
            case 0x75: case 0x74: case 0x73: case 0x72: case 0x71: case 0x70:
                MPV_COEF_I(1, 1, 1)
                MPV_SKIP(4)
                continue;
            case 0x6F: case 0x6E:
                MPV_COEF_I(1, 1, 0)
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(7)
                continue;
            case 0x6D: case 0x6C:
                MPV_COEF_I(1, 1, 0)
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(7)
                continue;
            case 0x67:
                MPV_COEF_I(1, 1, 0)
                MPV_COEF_I(1, 1, 1)
                MPV_SKIP(8)
                continue;
            case 0x66:
                MPV_COEF_I(1, 1, 0)
                MPV_COEF_I(1, 1, 0)
                MPV_SKIP(8)
                continue;
            case 0x65: case 0x64: case 0x63: case 0x62: case 0x61: case 0x60:
                MPV_COEF_I(1, 1, 0)
                MPV_SKIP(4)
                continue;
            case 0x5F:
                MPV_COEF_I(2, 1, 1)
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(8)
                continue;
            case 0x5E:
                MPV_COEF_I(2, 1, 1)
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(8)
                continue;
            case 0x5B: case 0x5A: case 0x59: case 0x58:
                MPV_COEF_I(2, 1, 1)
                MPV_SKIP(5)
                continue;
            case 0x57:
                MPV_COEF_I(2, 1, 0)
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(8)
                continue;
            case 0x56:
                MPV_COEF_I(2, 1, 0)
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(8)
                continue;
            case 0x53: case 0x52: case 0x51: case 0x50:
                MPV_COEF_I(2, 1, 0)
                MPV_SKIP(5)
                continue;
            case 0x4F:
                MPV_COEF_I(0, 2, 1)
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(8)
                continue;
            case 0x4E:
                MPV_COEF_I(0, 2, 1)
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(8)
                continue;
            case 0x4B: case 0x4A: case 0x49: case 0x48:
                MPV_COEF_I(0, 2, 1)
                MPV_SKIP(5)
                continue;
            case 0x47:
                MPV_COEF_I(0, 2, 0)
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(8)
                continue;
            case 0x46:
                MPV_COEF_I(0, 2, 0)
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(8)
                continue;
            case 0x43: case 0x42: case 0x41: case 0x40:
                MPV_COEF_I(0, 2, 0)
                MPV_SKIP(5)
                continue;
            case 0x3F: case 0x3D: case 0x3C:
                MPV_COEF_I(3, 1, 1)
                MPV_SKIP(6)
                continue;
            case 0x3B: case 0x39: case 0x38:
                MPV_COEF_I(3, 1, 0)
                MPV_SKIP(6)
                continue;
            case 0x37: case 0x35: case 0x34:
                MPV_COEF_I(4, 1, 1)
                MPV_SKIP(6)
                continue;
            case 0x33: case 0x31: case 0x30:
                MPV_COEF_I(4, 1, 0)
                MPV_SKIP(6)
                continue;
            case 0x2F: case 0x2D: case 0x2C:
                MPV_COEF_I(0, 3, 1)
                MPV_SKIP(6)
                continue;
            case 0x2B: case 0x29: case 0x28:
                MPV_COEF_I(0, 3, 0)
                MPV_SKIP(6)
                continue;
            case 0x27: case 0x26: case 0x25: case 0x24: case 0x23: case 0x22: case 0x21: case 0x20:
                MPV_LONGTAB9(w, I)
                continue;
            case 0x1F: case 0x1E:
                MPV_COEF_I(5, 1, 1)
                MPV_SKIP(7)
                continue;
            case 0x1D: case 0x1C:
                MPV_COEF_I(5, 1, 0)
                MPV_SKIP(7)
                continue;
            case 0x1B: case 0x1A:
                MPV_COEF_I(1, 2, 1)
                MPV_SKIP(7)
                continue;
            case 0x19: case 0x18:
                MPV_COEF_I(1, 2, 0)
                MPV_SKIP(7)
                continue;
            case 0x17: case 0x16:
                MPV_COEF_I(6, 1, 1)
                MPV_SKIP(7)
                continue;
            case 0x15: case 0x14:
                MPV_COEF_I(6, 1, 0)
                MPV_SKIP(7)
                continue;
            case 0x13: case 0x12:
                MPV_COEF_I(7, 1, 1)
                MPV_SKIP(7)
                continue;
            case 0x11: case 0x10:
                MPV_COEF_I(7, 1, 0)
                MPV_SKIP(7)
                continue;
            case 0x0F:
                MPV_COEF_I(8, 1, 1)
                MPV_SKIP(8)
                continue;
            case 0x0E:
                MPV_COEF_I(8, 1, 0)
                MPV_SKIP(8)
                continue;
            case 0x0D:
                MPV_COEF_I(0, 4, 1)
                MPV_SKIP(8)
                continue;
            case 0x0C:
                MPV_COEF_I(0, 4, 0)
                MPV_SKIP(8)
                continue;
            case 0x0B:
                MPV_COEF_I(9, 1, 1)
                MPV_SKIP(8)
                continue;
            case 0x0A:
                MPV_COEF_I(9, 1, 0)
                MPV_SKIP(8)
                continue;
            case 0x09:
                MPV_COEF_I(2, 2, 1)
                MPV_SKIP(8)
                continue;
            case 0x08:
                MPV_COEF_I(2, 2, 0)
                MPV_SKIP(8)
                continue;
            case 0x07: case 0x06: case 0x05: case 0x04:
                MPV_LONGESC(w, I)
                continue;
            case 0x03: case 0x02:
                MPV_LONG2(w, I)
                continue;
            case 0x01:
                MPV_LONG1(w, I)
                continue;
            case 0x00:
                MPV_LONG0(w, I)
                continue;
            case 0xFE:
                MPV_COEF_I(0, 1, 1)
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(8)
                break;
            case 0xFA:
                MPV_COEF_I(0, 1, 1)
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(8)
                break;
            case 0xF7: case 0xF6: case 0xF5: case 0xF4: case 0xF3: case 0xF2: case 0xF1: case 0xF0:
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(5)
                break;
            case 0xDE:
                MPV_COEF_I(0, 1, 0)
                MPV_COEF_I(0, 1, 1)
                MPV_SKIP(8)
                break;
            case 0xDA:
                MPV_COEF_I(0, 1, 0)
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(8)
                break;
            case 0xD7: case 0xD6: case 0xD5: case 0xD4: case 0xD3: case 0xD2: case 0xD1: case 0xD0:
                MPV_COEF_I(0, 1, 0)
                MPV_SKIP(5)
                break;
            case 0xBF: case 0xBE: case 0xBD: case 0xBC: case 0xBB: case 0xBA: case 0xB9: case 0xB8:
            case 0xB7: case 0xB6: case 0xB5: case 0xB4: case 0xB3: case 0xB2: case 0xB1: case 0xB0:
            case 0xAF: case 0xAE: case 0xAD: case 0xAC: case 0xAB: case 0xAA: case 0xA9: case 0xA8:
            case 0xA7: case 0xA6: case 0xA5: case 0xA4: case 0xA3: case 0xA2: case 0xA1: case 0xA0:
            case 0x9F: case 0x9E: case 0x9D: case 0x9C: case 0x9B: case 0x9A: case 0x99: case 0x98:
            case 0x97: case 0x96: case 0x95: case 0x94: case 0x93: case 0x92: case 0x91: case 0x90:
            case 0x8F: case 0x8E: case 0x8D: case 0x8C: case 0x8B: case 0x8A: case 0x89: case 0x88:
            case 0x87: case 0x86: case 0x85: case 0x84: case 0x83: case 0x82: case 0x81: case 0x80:
                MPV_SKIP(2)
                break;
            case 0x7B: case 0x7A: case 0x79: case 0x78:
                MPV_COEF_I(1, 1, 1)
                MPV_SKIP(6)
                break;
            case 0x6B: case 0x6A: case 0x69: case 0x68:
                MPV_COEF_I(1, 1, 0)
                MPV_SKIP(6)
                break;
            case 0x5D: case 0x5C:
                MPV_COEF_I(2, 1, 1)
                MPV_SKIP(7)
                break;
            case 0x55: case 0x54:
                MPV_COEF_I(2, 1, 0)
                MPV_SKIP(7)
                break;
            case 0x4D: case 0x4C:
                MPV_COEF_I(0, 2, 1)
                MPV_SKIP(7)
                break;
            case 0x45: case 0x44:
                MPV_COEF_I(0, 2, 0)
                MPV_SKIP(7)
                break;
            case 0x3E:
                MPV_COEF_I(3, 1, 1)
                MPV_SKIP(8)
                break;
            case 0x3A:
                MPV_COEF_I(3, 1, 0)
                MPV_SKIP(8)
                break;
            case 0x36:
                MPV_COEF_I(4, 1, 1)
                MPV_SKIP(8)
                break;
            case 0x32:
                MPV_COEF_I(4, 1, 0)
                MPV_SKIP(8)
                break;
            case 0x2E:
                MPV_COEF_I(0, 3, 1)
                MPV_SKIP(8)
                break;
            case 0x2A:
                MPV_COEF_I(0, 3, 0)
                MPV_SKIP(8)
                break;
            }
            break;
        }
    }

    ctx->cur = cur;
    ctx->next = next;
    ctx->bits = bits;
    ctx->ptr = ptr;
    blk->pos = (blk->pos != blk->first) ? -blk->pos : blk->pos;
    return blk->pos;
}

/* Intra block, DC from the 32-bit look-ahead with an unscaled differential. */
s32 fn_803E93D0(MpvCoefCtx *ctx, MpvCoefBlk *blk) {
    u32 c0;
    u32 w;
    u32 cur;
    u32 next;
    s32 bits;
    u32 *ptr;
    u32 e;
    s32 lvl;
    s32 v;
    s32 dc;
    s8 *scan;
    s32 len;
    u32 dw;

    bits = ctx->bits;
    c0 = ctx->cur;
    next = ctx->next;
    ptr = ctx->ptr;

    dw = c0;
    if (bits != 0) {
        dw |= next >> (32 - bits);
    }
    e = blk->dcsize[dw >> 22];
    dc = e >> 4;
    len = e & 0xF;
    if (dc != 0) {
        dw <<= len;
        len += dc;
        dw = ((s32)dw >> 1) ^ 0x80000000;
        dc = (dw >> 31) + ((s32)dw >> (31 - dc));
    }
    bits += len;
    if (bits >= 32) {
        bits -= 32;
        cur = next << bits;
        next = *ptr++;
    } else {
        cur = c0 << len;
    }
    dc += *blk->dcpred;
    *blk->dcpred = dc;
    blk->out[0] = 0.125f * (float)dc;
    blk->pos = blk->first = 0;
    scan = ctx->scan;
    for (;;) {
        MPV_PEEK()
        switch (w >> 24) {
        case 0xFF: case 0xFD: case 0xFC:
            MPV_COEF_I(0, 1, 1)
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(6)
            continue;
        case 0xFB: case 0xF9: case 0xF8:
            MPV_COEF_I(0, 1, 1)
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(6)
            continue;
        case 0xEF: case 0xEE:
            MPV_COEF_I(0, 1, 1)
            MPV_COEF_I(1, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0xED: case 0xEC:
            MPV_COEF_I(0, 1, 1)
            MPV_COEF_I(1, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0xEB:
            MPV_COEF_I(0, 1, 1)
            MPV_COEF_I(2, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0xEA:
            MPV_COEF_I(0, 1, 1)
            MPV_COEF_I(2, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0xE9:
            MPV_COEF_I(0, 1, 1)
            MPV_COEF_I(0, 2, 1)
            MPV_SKIP(8)
            continue;
        case 0xE8:
            MPV_COEF_I(0, 1, 1)
            MPV_COEF_I(0, 2, 0)
            MPV_SKIP(8)
            continue;
        case 0xE7: case 0xE6: case 0xE5: case 0xE4: case 0xE3: case 0xE2: case 0xE1: case 0xE0:
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(3)
            continue;
        case 0xDF: case 0xDD: case 0xDC:
            MPV_COEF_I(0, 1, 0)
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(6)
            continue;
        case 0xDB: case 0xD9: case 0xD8:
            MPV_COEF_I(0, 1, 0)
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(6)
            continue;
        case 0xCF: case 0xCE:
            MPV_COEF_I(0, 1, 0)
            MPV_COEF_I(1, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0xCD: case 0xCC:
            MPV_COEF_I(0, 1, 0)
            MPV_COEF_I(1, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0xCB:
            MPV_COEF_I(0, 1, 0)
            MPV_COEF_I(2, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0xCA:
            MPV_COEF_I(0, 1, 0)
            MPV_COEF_I(2, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0xC9:
            MPV_COEF_I(0, 1, 0)
            MPV_COEF_I(0, 2, 1)
            MPV_SKIP(8)
            continue;
        case 0xC8:
            MPV_COEF_I(0, 1, 0)
            MPV_COEF_I(0, 2, 0)
            MPV_SKIP(8)
            continue;
        case 0xC7: case 0xC6: case 0xC5: case 0xC4: case 0xC3: case 0xC2: case 0xC1: case 0xC0:
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(3)
            continue;
        case 0x7F: case 0x7E:
            MPV_COEF_I(1, 1, 1)
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0x7D: case 0x7C:
            MPV_COEF_I(1, 1, 1)
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0x77:
            MPV_COEF_I(1, 1, 1)
            MPV_COEF_I(1, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x76:
            MPV_COEF_I(1, 1, 1)
            MPV_COEF_I(1, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x75: case 0x74: case 0x73: case 0x72: case 0x71: case 0x70:
            MPV_COEF_I(1, 1, 1)
            MPV_SKIP(4)
            continue;
        case 0x6F: case 0x6E:
            MPV_COEF_I(1, 1, 0)
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0x6D: case 0x6C:
            MPV_COEF_I(1, 1, 0)
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0x67:
            MPV_COEF_I(1, 1, 0)
            MPV_COEF_I(1, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x66:
            MPV_COEF_I(1, 1, 0)
            MPV_COEF_I(1, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x65: case 0x64: case 0x63: case 0x62: case 0x61: case 0x60:
            MPV_COEF_I(1, 1, 0)
            MPV_SKIP(4)
            continue;
        case 0x5F:
            MPV_COEF_I(2, 1, 1)
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x5E:
            MPV_COEF_I(2, 1, 1)
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x5B: case 0x5A: case 0x59: case 0x58:
            MPV_COEF_I(2, 1, 1)
            MPV_SKIP(5)
            continue;
        case 0x57:
            MPV_COEF_I(2, 1, 0)
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x56:
            MPV_COEF_I(2, 1, 0)
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x53: case 0x52: case 0x51: case 0x50:
            MPV_COEF_I(2, 1, 0)
            MPV_SKIP(5)
            continue;
        case 0x4F:
            MPV_COEF_I(0, 2, 1)
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x4E:
            MPV_COEF_I(0, 2, 1)
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x4B: case 0x4A: case 0x49: case 0x48:
            MPV_COEF_I(0, 2, 1)
            MPV_SKIP(5)
            continue;
        case 0x47:
            MPV_COEF_I(0, 2, 0)
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x46:
            MPV_COEF_I(0, 2, 0)
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x43: case 0x42: case 0x41: case 0x40:
            MPV_COEF_I(0, 2, 0)
            MPV_SKIP(5)
            continue;
        case 0x3F: case 0x3D: case 0x3C:
            MPV_COEF_I(3, 1, 1)
            MPV_SKIP(6)
            continue;
        case 0x3B: case 0x39: case 0x38:
            MPV_COEF_I(3, 1, 0)
            MPV_SKIP(6)
            continue;
        case 0x37: case 0x35: case 0x34:
            MPV_COEF_I(4, 1, 1)
            MPV_SKIP(6)
            continue;
        case 0x33: case 0x31: case 0x30:
            MPV_COEF_I(4, 1, 0)
            MPV_SKIP(6)
            continue;
        case 0x2F: case 0x2D: case 0x2C:
            MPV_COEF_I(0, 3, 1)
            MPV_SKIP(6)
            continue;
        case 0x2B: case 0x29: case 0x28:
            MPV_COEF_I(0, 3, 0)
            MPV_SKIP(6)
            continue;
        case 0x27: case 0x26: case 0x25: case 0x24: case 0x23: case 0x22: case 0x21: case 0x20:
            MPV_LONGTAB9(w, I)
            continue;
        case 0x1F: case 0x1E:
            MPV_COEF_I(5, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0x1D: case 0x1C:
            MPV_COEF_I(5, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0x1B: case 0x1A:
            MPV_COEF_I(1, 2, 1)
            MPV_SKIP(7)
            continue;
        case 0x19: case 0x18:
            MPV_COEF_I(1, 2, 0)
            MPV_SKIP(7)
            continue;
        case 0x17: case 0x16:
            MPV_COEF_I(6, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0x15: case 0x14:
            MPV_COEF_I(6, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0x13: case 0x12:
            MPV_COEF_I(7, 1, 1)
            MPV_SKIP(7)
            continue;
        case 0x11: case 0x10:
            MPV_COEF_I(7, 1, 0)
            MPV_SKIP(7)
            continue;
        case 0x0F:
            MPV_COEF_I(8, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x0E:
            MPV_COEF_I(8, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x0D:
            MPV_COEF_I(0, 4, 1)
            MPV_SKIP(8)
            continue;
        case 0x0C:
            MPV_COEF_I(0, 4, 0)
            MPV_SKIP(8)
            continue;
        case 0x0B:
            MPV_COEF_I(9, 1, 1)
            MPV_SKIP(8)
            continue;
        case 0x0A:
            MPV_COEF_I(9, 1, 0)
            MPV_SKIP(8)
            continue;
        case 0x09:
            MPV_COEF_I(2, 2, 1)
            MPV_SKIP(8)
            continue;
        case 0x08:
            MPV_COEF_I(2, 2, 0)
            MPV_SKIP(8)
            continue;
        case 0x07: case 0x06: case 0x05: case 0x04:
            MPV_LONGESC(w, I)
            continue;
        case 0x03: case 0x02:
            MPV_LONG2(w, I)
            continue;
        case 0x01:
            MPV_LONG1(w, I)
            continue;
        case 0x00:
            MPV_LONG0(w, I)
            continue;
        case 0xFE:
            MPV_COEF_I(0, 1, 1)
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(8)
            break;
        case 0xFA:
            MPV_COEF_I(0, 1, 1)
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(8)
            break;
        case 0xF7: case 0xF6: case 0xF5: case 0xF4: case 0xF3: case 0xF2: case 0xF1: case 0xF0:
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(5)
            break;
        case 0xDE:
            MPV_COEF_I(0, 1, 0)
            MPV_COEF_I(0, 1, 1)
            MPV_SKIP(8)
            break;
        case 0xDA:
            MPV_COEF_I(0, 1, 0)
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(8)
            break;
        case 0xD7: case 0xD6: case 0xD5: case 0xD4: case 0xD3: case 0xD2: case 0xD1: case 0xD0:
            MPV_COEF_I(0, 1, 0)
            MPV_SKIP(5)
            break;
        case 0xBF: case 0xBE: case 0xBD: case 0xBC: case 0xBB: case 0xBA: case 0xB9: case 0xB8:
        case 0xB7: case 0xB6: case 0xB5: case 0xB4: case 0xB3: case 0xB2: case 0xB1: case 0xB0:
        case 0xAF: case 0xAE: case 0xAD: case 0xAC: case 0xAB: case 0xAA: case 0xA9: case 0xA8:
        case 0xA7: case 0xA6: case 0xA5: case 0xA4: case 0xA3: case 0xA2: case 0xA1: case 0xA0:
        case 0x9F: case 0x9E: case 0x9D: case 0x9C: case 0x9B: case 0x9A: case 0x99: case 0x98:
        case 0x97: case 0x96: case 0x95: case 0x94: case 0x93: case 0x92: case 0x91: case 0x90:
        case 0x8F: case 0x8E: case 0x8D: case 0x8C: case 0x8B: case 0x8A: case 0x89: case 0x88:
        case 0x87: case 0x86: case 0x85: case 0x84: case 0x83: case 0x82: case 0x81: case 0x80:
            MPV_SKIP(2)
            break;
        case 0x7B: case 0x7A: case 0x79: case 0x78:
            MPV_COEF_I(1, 1, 1)
            MPV_SKIP(6)
            break;
        case 0x6B: case 0x6A: case 0x69: case 0x68:
            MPV_COEF_I(1, 1, 0)
            MPV_SKIP(6)
            break;
        case 0x5D: case 0x5C:
            MPV_COEF_I(2, 1, 1)
            MPV_SKIP(7)
            break;
        case 0x55: case 0x54:
            MPV_COEF_I(2, 1, 0)
            MPV_SKIP(7)
            break;
        case 0x4D: case 0x4C:
            MPV_COEF_I(0, 2, 1)
            MPV_SKIP(7)
            break;
        case 0x45: case 0x44:
            MPV_COEF_I(0, 2, 0)
            MPV_SKIP(7)
            break;
        case 0x3E:
            MPV_COEF_I(3, 1, 1)
            MPV_SKIP(8)
            break;
        case 0x3A:
            MPV_COEF_I(3, 1, 0)
            MPV_SKIP(8)
            break;
        case 0x36:
            MPV_COEF_I(4, 1, 1)
            MPV_SKIP(8)
            break;
        case 0x32:
            MPV_COEF_I(4, 1, 0)
            MPV_SKIP(8)
            break;
        case 0x2E:
            MPV_COEF_I(0, 3, 1)
            MPV_SKIP(8)
            break;
        case 0x2A:
            MPV_COEF_I(0, 3, 0)
            MPV_SKIP(8)
            break;
        }
        break;
    }

    ctx->cur = cur;
    ctx->next = next;
    ctx->bits = bits;
    ctx->ptr = ptr;
    blk->pos = (blk->pos != blk->first) ? -blk->pos : blk->pos;
    return blk->pos;
}
