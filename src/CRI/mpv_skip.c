/* CRI MPV: picture and slice scanning, 0x803D72D4..0x803D7940 (range c4, wave 45).
 * fn_803D72D4 and fn_803D7654 (called by Sofdec's demultiplexer, fn_803F4D04) check the slice
 * header behind a first-slice start code and walk its first macroblock address increment with the
 * VLC table in .data (lbl_80569028), then search on for the next picture, sequence or group start
 * code (fn_803D7038, class mask 0xCC).  The start of the file is where the start-code search
 * (mpv_sc.c) ends; its end is the error setter fn_803D7940, which the next file (mpv_err.c)
 * expands into fn_803D79C8.  The cut between this file and mpv_sc.c is the least certain of the
 * range: nothing of mpv_sc.c is small enough to have been expanded here, so the two could also be
 * one file.  .data: the VLC table.
 * Built with cflags_cri_mpv.  Status: Matching.  Both functions are written (wave 46) with the
 * bit reader of mpv_api.c as macros; in fn_803D7654 the macroblock type peek is a switch on an
 * int, the variable-length read's else branch adds to bits before shifting.  fn_803D72D4 (wave 47,
 * traced with tools/alloctrace.py): the first 5-bit peek of the slice is a variable of its own
 * (code), declared below cur and nxt, and cur is declared ahead of nxt, so cur is coloured first
 * (r6), nxt next (r7) and the peek after them (r8); with the peek in v it was a back-end
 * temporary coloured ahead of cur, which took r6 and pushed cur to r8. */
#include "CRI/c4.h"

char *fn_803D7038(char *p, s32 len, u32 mask);
u32 fn_803D7224(u8 *p);

/* The macroblock address increment code of each increment (1..33): the code in the high byte,
 * its length in the low one. */
s16 lbl_80569028[36] = {
    0x0000, 0x0101, 0x0303, 0x0203, 0x0304, 0x0204, 0x0305, 0x0205, 0x0707, 0x0607, 0x0B08,
    0x0A08, 0x0908, 0x0808, 0x0708, 0x0608, 0x170A, 0x160A, 0x150A, 0x140A, 0x130A, 0x120A,
    0x230B, 0x220B, 0x210B, 0x200B, 0x1F0B, 0x1E0B, 0x1D0B, 0x1C0B, 0x1B0B, 0x1A0B, 0x190B,
    0x180B, 0x0F0B, 0x080B,
};

/* The bit reader of the slice code (as in mpv_api.c's fn_803D7EC4): cur holds the next bits
 * left-aligned, bits of them already used up, nxt the word after it, ptr the word after that. */
#define BS_OPEN(p)                                                                              \
    ptr = (u32 *)((u32)(p) & ~3);                                                               \
    bits = ((u32)(p) - (u32)ptr) << 3;                                                          \
    w0 = ptr[0];                                                                                \
    w1 = ptr[1];                                                                                \
    w0 <<= bits;                                                                                \
    if (bits != 0) {                                                                            \
        cur = w1 << bits;                                                                       \
        top = w0 | (w1 >> (32 - bits));                                                         \
    } else {                                                                                    \
        top = w0;                                                                               \
        cur = w1;                                                                               \
    }                                                                                           \
    nxt = ptr[2];                                                                               \
    ptr += 3

#define BS_GET(v, n)                                                                            \
    if (bits >= 32 - (n)) {                                                                     \
        bits -= 32 - (n);                                                                       \
        if (bits != 0) {                                                                        \
            cur |= nxt >> ((n) - bits);                                                         \
            v = cur >> (32 - (n));                                                              \
            cur = nxt << bits;                                                                  \
        } else {                                                                                \
            v = cur >> (32 - (n));                                                              \
            cur = nxt;                                                                          \
        }                                                                                       \
        nxt = *ptr++;                                                                           \
    } else {                                                                                    \
        v = cur >> (32 - (n));                                                                  \
        bits += (n);                                                                            \
        cur <<= (n);                                                                            \
    }

#define BS_DROP(n)                                                                              \
    if (bits >= 32 - (n)) {                                                                     \
        bits -= 32 - (n);                                                                       \
        cur = nxt;                                                                              \
        if (bits != 0) {                                                                        \
            cur <<= bits;                                                                       \
        }                                                                                       \
        nxt = *ptr++;                                                                           \
    } else {                                                                                    \
        cur <<= (n);                                                                            \
        bits += (n);                                                                            \
    }

#define BS_GET1(v)                                                                            \
    v = cur >> 31;                                                                              \
    if (bits == 31) {                                                                           \
        cur = nxt;                                                                              \
        nxt = *ptr++;                                                                           \
        bits = 0;                                                                               \
    } else {                                                                                    \
        cur <<= 1;                                                                              \
        bits++;                                                                                 \
    }

#define BS_PEEK(v, n)                                                                           \
    v = cur >> (32 - (n));                                                                      \
    if (bits > 32 - (n)) {                                                                      \
        v |= nxt >> (64 - (n) - bits);                                                          \
    }

#define BS_SKIP(n)                                                                              \
    bits += (n);                                                                                \
    if (bits >= 32) {                                                                           \
        bits -= 32;                                                                             \
        cur = nxt << bits;                                                                      \
        nxt = *ptr++;                                                                           \
    } else {                                                                                    \
        cur <<= (n);                                                                            \
    }

/* Checks that p (len bytes) starts with a first slice whose first macroblock is at address mba,
 * and that the next picture, sequence or group start code follows within the buffer. */
s32 fn_803D72D4(char *p, s32 len, s32 mba) {
    s32 elen;
    u32 cur;
    u32 nxt;
    u32 top;
    s32 n;
    u32 e;
    u32 code;
    u32 w0;
    u32 w1;
    u32 v;
    s32 bits;
    u32 *ptr;
    char *q;
    char *s;
    s32 off;
    u32 type;

    BS_OPEN(p);
    if (top != 0x101) {
        return 0;
    }
    BS_DROP(5);
    BS_GET1(v);
    if (v != 0) {
        return 0;
    }
    BS_GET1(v);
    if (v == 0) {
        return 0;
    }
    BS_PEEK(code, 5);
    if (code != 7) {
        return 0;
    }
    BS_SKIP(5);
    n = mba - 1;
    do {
        BS_PEEK(v, 11);
        if (v != 8) {
            break;
        }
        BS_SKIP(11);
        n -= 33;
    } while (n > 33);
    if (n <= 0 || n > 33) {
        return 0;
    }
    e = lbl_80569028[n];
    elen = e & 0xFF;
    BS_GET(v, elen);
    if (v != e >> 8) {
        return 0;
    }
    BS_PEEK(v, 5);
    if (v != 7) {
        return 0;
    }
    BS_SKIP(5);
    q = (char *)(ptr - 2) + ((bits + 7) >> 3);
    off = q - p;
    if (off > len) {
        return 0;
    }
    for (;;) {
        s = fn_803D7038(q, len - off, 0xCC);
        if (s == NULL) {
            return 0;
        }
        type = fn_803D7224((u8 *)s);
        if (type & 4) {
            if ((((s[5] & 3) << 1) | ((s[6] >> 7) & 1)) != 3) {
                return 0;
            }
            q = s + 1;
            off = q - p;
        } else if (type & 0x40) {
            q = s + 1;
            off = q - p;
        } else if (type & 0x80) {
            if (s + 4 - p > len) {
                return 0;
            }
            break;
        } else if (type & 8) {
            if (s[7] & 0x40) {
                if (s + 7 - p > len) {
                    return 0;
                }
                break;
            }
            return 0;
        } else {
            return 0;
        }
    }
    return 1;
}

/* The same check for a slice of a predicted picture, whose first macroblock type follows. */
s32 fn_803D7654(char *p, s32 len, s32 mba) {
    u32 cur;
    s32 elen;
    u32 nxt;
    u32 top;
    s32 n;
    u32 e;
    u32 w0;
    s32 mbt;
    u32 w1;
    u32 v;
    s32 bits;
    u32 *ptr;

    BS_OPEN(p);
    if (top != 0x101) {
        return 0;
    }
    BS_DROP(5);
    BS_GET1(v);
    if (v != 0) {
        return 0;
    }
    BS_GET1(v);
    if (v == 0) {
        return 0;
    }
    BS_PEEK(mbt, 6);
    switch (mbt) {
    case 22:
    case 23:
        BS_SKIP(5);
        break;
    case 11:
        BS_SKIP(6);
        break;
    default:
        return 0;
    }
    n = mba - 1;
    do {
        BS_PEEK(v, 11);
        if (v != 8) {
            break;
        }
        BS_SKIP(11);
        n -= 33;
    } while (n > 33);
    if (n <= 0 || n > 33) {
        return 0;
    }
    e = lbl_80569028[n];
    elen = e & 0xFF;
    BS_GET(v, elen);
    if (v != e >> 8) {
        return 0;
    }
    BS_PEEK(mbt, 6);
    switch (mbt) {
    case 22:
    case 23:
        BS_SKIP(5);
        break;
    case 11:
        BS_SKIP(6);
        break;
    default:
        return 0;
    }
    return (char *)(ptr - 2) + ((bits + 7) >> 3) - p <= len;
}
