/* CRI MPV: the VLC table builders, 0x803DB4D8..0x803DE34C (range c4, wave 45).
 * Each builder fills one or two of the VLC decoding tables of mpv_vlc.c (macroblock address
 * increment, macroblock type, motion vector, coded block pattern, DC size and DCT coefficient
 * codes), mostly with entries of (code length << 8 | value) or wider packed words, as runs of
 * equal entries; fn_803DCE6C and fn_803DC638 fill one table between them (the first returns where
 * it stopped and the second goes on from there).  fn_803DE34C (mpv_vlc.c) calls them out of line
 * although it would expand the small ones (fn_803DD55C), so the builders are a file of their own;
 * fn_803DB4D8, which resets a 16-byte state from a constant (.rodata, the file's only data), is
 * the first function of the file.
 * Built with cflags_cri_mpv.  Status: Matching (wave 52).  fn_803DD610, fn_803DD9CC and
 * fn_803DDD90 (wave 49) are loops over the value as fn_803DD3F0's; fn_803DDD90 needs its value in
 * an s16 c for every group (written inline in some groups, the unrolled sections take other
 * registers), fn_803DD610/fn_803DD9CC the value written inline.  fn_803DD014 (wave 52,
 * probes/CRI_mpv_vlctbl_w52c1*.py) has each group in a block of its own with its own i, j and c
 * (as a macro would give): with one i for the whole function GC/2.7 materialised each unrolled
 * value once, where retail loads it twice (li for the entry, li again for its negation) in every
 * group (8 instructions short for three waves); with block-local counters every instruction and
 * register is retail's.  `#pragma opt_lifetimes off` also gives retail's 247 instructions (not its
 * registers), which is how the variable's webs were found to be the cause. */
#include "CRI/c4.h"

extern u8 lbl_805C92C8[];
extern u8 lbl_805C94C8[];
extern u8 lbl_805C98C8[];
extern u8 lbl_805C9CC8[];
extern u8 lbl_805C9D48[];
extern u8 lbl_805C9DC8[];
extern u8 lbl_805CA1C8[];
extern u8 lbl_805CA208[];
extern u8 lbl_805CA308[];
extern u8 lbl_805CA388[];
extern u8 lbl_805CA3C8[];
extern u8 lbl_805CA408[];
extern u8 lbl_805CA508[];
extern u8 lbl_805CA548[];
extern u8 lbl_805CA648[];
extern u8 lbl_805CA6C8[];

typedef struct MpvMcState {
    s32 unk00;
    s32 unk04;
    s32 unk08;
    s32 unk0C;
} MpvMcState;

const MpvMcState lbl_80518470 = {0, 0, 0, 0};

/* Resets a state to zeros. */
void fn_803DB4D8(MpvMcState *state) {
    *state = lbl_80518470;
}

void fn_803DB504(void) {
    s32 i;
    u32 *p;

    p = (u32 *)lbl_805C92C8;
    for (i = 0; i < 4; i++) {
        *p++ = 0x0;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x64040;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x80202;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x80109;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x80400;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x80108;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x70107;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x70106;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x70201;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x70105;
    }
    *p++ = 0x9010D;
    *p++ = 0x90600;
    *p++ = 0x9010C;
    *p++ = 0x9010B;
    *p++ = 0x90203;
    *p++ = 0x90301;
    *p++ = 0x90500;
    *p++ = 0x9010A;
    for (i = 0; i < 8; i++) {
        *p++ = 0x60300;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x60104;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x60103;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x50200;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x50102;
    }
    for (i = 0; i < 32; i++) {
        *p++ = 0x40101;
    }
}

void fn_803DB7CC(void) {
    s32 i;
    s8 *p;

    p = (s8 *)lbl_805C94C8;
    for (i = 0; i < 256; i++) {
        *p++ = 0x2;
    }
    for (i = 0; i < 256; i++) {
        *p++ = 0x12;
    }
    for (i = 0; i < 256; i++) {
        *p++ = 0x22;
    }
    for (i = 0; i < 128; i++) {
        *p++ = 0x33;
    }
    for (i = 0; i < 64; i++) {
        *p++ = 0x44;
    }
    for (i = 0; i < 32; i++) {
        *p++ = 0x55;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x66;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x77;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x88;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x99;
    }
    *p++ = -0x56;
    *p++ = -0x46;
}

void fn_803DBC38(void) {
    s32 i;
    s8 *p;

    p = (s8 *)lbl_805C98C8;
    for (i = 0; i < 256; i++) {
        *p++ = 0x12;
    }
    for (i = 0; i < 256; i++) {
        *p++ = 0x22;
    }
    for (i = 0; i < 128; i++) {
        *p++ = 0x3;
    }
    for (i = 0; i < 128; i++) {
        *p++ = 0x33;
    }
    for (i = 0; i < 128; i++) {
        *p++ = 0x43;
    }
    for (i = 0; i < 64; i++) {
        *p++ = 0x54;
    }
    for (i = 0; i < 32; i++) {
        *p++ = 0x65;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x76;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x87;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x98;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xA9;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xB9;
    }
}

void fn_803DC140(void) {
    s32 i;
    s8 *p;

    p = (s8 *)lbl_805C9CC8;
    for (i = 0; i < 32; i++) {
        *p++ = 0x2;
    }
    for (i = 0; i < 32; i++) {
        *p++ = 0x12;
    }
    for (i = 0; i < 32; i++) {
        *p++ = 0x22;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x33;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x44;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x55;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x66;
    }
    *p++ = 0x77;
    *p++ = -0x78;
}

void fn_803DC3B4(void) {
    s32 i;
    s8 *p;

    p = (s8 *)lbl_805C9D48;
    for (i = 0; i < 32; i++) {
        *p++ = 0x12;
    }
    for (i = 0; i < 32; i++) {
        *p++ = 0x22;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x3;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x33;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x43;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x54;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x65;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x76;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x87;
    }
}

s16 *fn_803DC638(s16 *p) {
    s32 i;

    for (i = 0; i < 4; i++) {
        *p++ = 0xA207;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x9207;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x8A07;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x8607;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x6107;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x5107;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x4907;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x4507;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0xFF06;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0xC306;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x2406;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x1806;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0xBE05;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x8205;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x7D05;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x4105;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x3805;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x3405;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x2C05;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x1C05;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x2805;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x1405;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0x3005;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0xC05;
    }
    for (i = 0; i < 32; i++) {
        *p++ = 0x2004;
    }
    for (i = 0; i < 32; i++) {
        *p++ = 0x1004;
    }
    for (i = 0; i < 32; i++) {
        *p++ = 0x804;
    }
    for (i = 0; i < 32; i++) {
        *p++ = 0x404;
    }
    for (i = 0; i < 64; i++) {
        *p++ = 0x3C03;
    }
    return p;
}

s16 *fn_803DCE6C(s16 *p) {
    s32 i;

    for (i = 0; i < 2; i++) {
        *p++ = 0x0;
    }
    *p++ = -0x18F7;
    *p++ = -0x24F7;
    *p++ = -0x4F7;
    *p++ = -0x8F7;
    *p++ = -0x10F7;
    *p++ = -0x20F7;
    for (i = 0; i < 2; i++) {
        *p++ = 0xBA08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xB608;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xAE08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x9E08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x7908;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x7508;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x6D08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x5D08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xA608;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x9A08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x6508;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x5908;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xEB08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xD708;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xF308;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xCF08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xAA08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x9608;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xB208;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x8E08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x6908;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x5508;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x7108;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x4D08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xE308;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xD308;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xCB08;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0xC708;
    }
    return p;
}

/* Motion codes: 0x7F for the prefixes that are no code, then (length << 8) | the value as a
 * byte, the value and its negative, for |value| 16 down to 4 and 3 down to 0 in two tables. */
void fn_803DD014(void) {
    s16 *p;

    p = (s16 *)lbl_805CA208;
    {
        s32 j;
        for (j = 0; j < 24; j++) {
            *p++ = 0x7F;
        }
    }
    {
        s32 i;
        s32 j;
        s16 c;
        for (i = 16; i > 10; i--) {
            c = (11 << 8) | (i & 0xFF);
            for (j = 0; j < 1; j++) {
                *p++ = c;
            }
            c = (11 << 8) | (-i & 0xFF);
            for (j = 0; j < 1; j++) {
                *p++ = c;
            }
        }
    }
    {
        s32 i;
        s32 j;
        s16 c;
        for (i = 10; i > 7; i--) {
            c = (10 << 8) | (i & 0xFF);
            for (j = 0; j < 2; j++) {
                *p++ = c;
            }
            c = (10 << 8) | (-i & 0xFF);
            for (j = 0; j < 2; j++) {
                *p++ = c;
            }
        }
    }
    {
        s32 i;
        s32 j;
        s16 c;
        for (i = 7; i > 4; i--) {
            c = (8 << 8) | (i & 0xFF);
            for (j = 0; j < 8; j++) {
                *p++ = c;
            }
            c = (8 << 8) | (-i & 0xFF);
            for (j = 0; j < 8; j++) {
                *p++ = c;
            }
        }
    }
    {
        s32 i;
        s32 j;
        s16 c;
        for (i = 4; i > 3; i--) {
            c = (7 << 8) | (i & 0xFF);
            for (j = 0; j < 16; j++) {
                *p++ = c;
            }
            c = (7 << 8) | (-i & 0xFF);
            for (j = 0; j < 16; j++) {
                *p++ = c;
            }
        }
    }
    p = (s16 *)lbl_805CA1C8;
    *p++ = 0x7F;
    *p++ = 0x7F;
    {
        s32 i;
        s32 j;
        s16 c;
        for (i = 3; i > 2; i--) {
            c = (5 << 8) | (i & 0xFF);
            for (j = 0; j < 1; j++) {
                *p++ = c;
            }
            c = (5 << 8) | (-i & 0xFF);
            for (j = 0; j < 1; j++) {
                *p++ = c;
            }
        }
    }
    {
        s32 i;
        s32 j;
        s16 c;
        for (i = 2; i > 1; i--) {
            c = (4 << 8) | (i & 0xFF);
            for (j = 0; j < 2; j++) {
                *p++ = c;
            }
            c = (4 << 8) | (-i & 0xFF);
            for (j = 0; j < 2; j++) {
                *p++ = c;
            }
        }
    }
    {
        s32 i;
        s32 j;
        s16 c;
        for (i = 1; i > 0; i--) {
            c = (3 << 8) | (i & 0xFF);
            for (j = 0; j < 4; j++) {
                *p++ = c;
            }
            c = (3 << 8) | (-i & 0xFF);
            for (j = 0; j < 4; j++) {
                *p++ = c;
            }
        }
    }
    {
        s32 i;
        s32 j;
        s16 c;
        for (i = 0; i > -1; i--) {
            c = (1 << 8) | (i & 0xFF);
            for (j = 0; j < 16; j++) {
                *p++ = c;
            }
        }
    }
}

void fn_803DD3F0(void) {
    s32 i;
    s16 *p;

    p = (s16 *)lbl_805CA308;
    *p++ = 0x1F00;
    *p++ = 0x1106;
    *p++ = 0x1606;
    *p++ = 0x1A06;
    for (i = 0; i < 2; i++) {
        *p++ = 0x1E05;
    }
    for (i = 0; i < 2; i++) {
        *p++ = 0x105;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0x804;
    }
    for (i = 0; i < 4; i++) {
        *p++ = 0xA04;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x403;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x603;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0xC02;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0xE02;
    }
}

void fn_803DD55C(void) {
    s32 i;
    s16 *p;

    p = (s16 *)lbl_805CA388;
    *p++ = 0x1106;
    *p++ = 0x1205;
    *p++ = 0x1A05;
    *p++ = 0x105;
    for (i = 0; i < 4; i++) {
        *p++ = 0x803;
    }
    for (i = 0; i < 8; i++) {
        *p++ = 0x202;
    }
    for (i = 0; i < 16; i++) {
        *p++ = 0xA01;
    }
}

/* A pair of coefficient tables (lbl_805CA408, lbl_805CA3C8): 0x240 for the prefixes that are no
 * code, then (value << 4) | flags | code length in runs of equal entries, by descending value. */
void fn_803DD610(void) {
    s32 i;
    s32 j;
    s16 *p;

    p = (s16 *)lbl_805CA408;
    for (j = 0; j < 8; j++) {
        *p++ = 0x240;
    }
    *p++ = 0x23B;
    for (j = 0; j < 6; j++) {
        *p++ = 0x240;
    }
    *p++ = 0x22B;
    for (j = 0; j < 8; j++) {
        *p++ = 0x240;
    }
    for (i = 0x21; i > 0x15; i--) {
        *p++ = (i << 4) | 0xB;
    }
    for (i = 0x15; i > 0xF; i--) {
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0xA;
        }
    }
    for (i = 0xF; i > 0x9; i--) {
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x8;
        }
        *p++ = (i << 4) | 0x900B;
        *p++ = (i << 4) | 0x980B;
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0xB00A;
        }
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0xB80A;
        }
    }
    for (i = 9; i > 7; i--) {
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x7;
        }
        *p++ = (i << 4) | 0xA00B;
        *p++ = (i << 4) | 0xA80B;
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x900A;
        }
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x980A;
        }
        for (j = 0; j < 4; j++) {
            *p++ = (i << 4) | 0xB009;
        }
        for (j = 0; j < 4; j++) {
            *p++ = (i << 4) | 0xB809;
        }
    }
    p = (s16 *)lbl_805CA3C8;
    for (j = 0; j < 2; j++) {
        *p++ = 0x240;
    }
    for (i = 7; i > 5; i--) {
        *p++ = (i << 4) | 0x5;
    }
    for (i = 5; i > 3; i--) {
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x4;
        }
    }
    for (i = 3; i > 1; i--) {
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x3;
        }
        *p++ = (i << 4) | 0xB005;
        *p++ = (i << 4) | 0xB805;
    }
    for (i = 1; i > 0; i--) {
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x1;
        }
        *p++ = (i << 4) | 0xA005;
        *p++ = (i << 4) | 0xA805;
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x9004;
        }
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x9804;
        }
        for (j = 0; j < 4; j++) {
            *p++ = (i << 4) | 0xB003;
        }
        for (j = 0; j < 4; j++) {
            *p++ = (i << 4) | 0xB803;
        }
    }
}

/* The same for a second pair of tables (lbl_805CA548, lbl_805CA508), with other flags. */
void fn_803DD9CC(void) {
    s32 i;
    s32 j;
    s16 *p;

    p = (s16 *)lbl_805CA548;
    for (j = 0; j < 8; j++) {
        *p++ = 0x240;
    }
    *p++ = 0x23B;
    for (j = 0; j < 6; j++) {
        *p++ = 0x240;
    }
    *p++ = 0x22B;
    for (j = 0; j < 8; j++) {
        *p++ = 0x240;
    }
    for (i = 0x21; i > 0x15; i--) {
        *p++ = (i << 4) | 0xB;
    }
    for (i = 0x15; i > 0xF; i--) {
        *p++ = (i << 4) | 0xA;
        *p++ = (i << 4) | 0xA80B;
    }
    for (i = 0xF; i > 0x9; i--) {
        *p++ = (i << 4) | 0x8;
        *p++ = (i << 4) | 0xA00B;
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x880A;
        }
        for (j = 0; j < 4; j++) {
            *p++ = (i << 4) | 0xA809;
        }
    }
    for (i = 9; i > 7; i--) {
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x7;
        }
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0xA00A;
        }
        for (j = 0; j < 4; j++) {
            *p++ = (i << 4) | 0x8809;
        }
        for (j = 0; j < 8; j++) {
            *p++ = (i << 4) | 0xA808;
        }
    }
    p = (s16 *)lbl_805CA508;
    for (j = 0; j < 2; j++) {
        *p++ = 0x240;
    }
    for (i = 7; i > 5; i--) {
        *p++ = (i << 4) | 0x5;
    }
    for (i = 5; i > 3; i--) {
        *p++ = (i << 4) | 0x4;
        *p++ = (i << 4) | 0xA805;
    }
    for (i = 3; i > 1; i--) {
        *p++ = (i << 4) | 0x3;
        *p++ = (i << 4) | 0x8805;
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0xA804;
        }
    }
    for (i = 1; i > 0; i--) {
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0x1;
        }
        for (j = 0; j < 2; j++) {
            *p++ = (i << 4) | 0xA004;
        }
        for (j = 0; j < 4; j++) {
            *p++ = (i << 4) | 0x8803;
        }
        for (j = 0; j < 8; j++) {
            *p++ = (i << 4) | 0xA802;
        }
    }
}

/* A third pair (lbl_805CA6C8, lbl_805CA648), each run's entry held in an s16. */
void fn_803DDD90(void) {
    s32 i;
    s32 j;
    s16 c;
    s16 *p;

    p = (s16 *)lbl_805CA6C8;
    for (j = 0; j < 16; j++) {
        *p++ = 0x240;
    }
    for (j = 0; j < 2; j++) {
        *p++ = 0x23B;
    }
    for (j = 0; j < 12; j++) {
        *p++ = 0x240;
    }
    for (j = 0; j < 2; j++) {
        *p++ = 0x22B;
    }
    for (j = 0; j < 16; j++) {
        *p++ = 0x240;
    }
    for (i = 0x21; i > 0x15; i--) {
        c = (i << 4) | 0x440D;
        *p++ = c;
        c = (i << 4) | 0x40C;
        *p++ = c;
    }
    for (i = 0x15; i > 0xF; i--) {
        c = (i << 4) | 0x440C;
        for (j = 0; j < 2; j++) {
            *p++ = c;
        }
        c = (i << 4) | 0x40B;
        for (j = 0; j < 2; j++) {
            *p++ = c;
        }
    }
    for (i = 0xF; i > 0x9; i--) {
        c = (i << 4) | 0x440A;
        for (j = 0; j < 8; j++) {
            *p++ = c;
        }
        c = (i << 4) | 0x409;
        for (j = 0; j < 8; j++) {
            *p++ = c;
        }
    }
    for (i = 9; i > 7; i--) {
        c = (i << 4) | 0x4409;
        for (j = 0; j < 16; j++) {
            *p++ = c;
        }
        c = (i << 4) | 0x408;
        for (j = 0; j < 16; j++) {
            *p++ = c;
        }
    }
    p = (s16 *)lbl_805CA648;
    for (j = 0; j < 4; j++) {
        *p++ = 0x240;
    }
    for (i = 7; i > 5; i--) {
        c = (i << 4) | 0x4407;
        *p++ = c;
        c = (i << 4) | 0x406;
        *p++ = c;
    }
    for (i = 5; i > 3; i--) {
        c = (i << 4) | 0x4406;
        for (j = 0; j < 2; j++) {
            *p++ = c;
        }
        c = (i << 4) | 0x405;
        for (j = 0; j < 2; j++) {
            *p++ = c;
        }
    }
    for (i = 3; i > 1; i--) {
        c = (i << 4) | 0x4405;
        for (j = 0; j < 4; j++) {
            *p++ = c;
        }
        c = (i << 4) | 0x404;
        for (j = 0; j < 4; j++) {
            *p++ = c;
        }
    }
    for (i = 1; i > 0; i--) {
        c = (i << 4) | 0x4403;
        for (j = 0; j < 16; j++) {
            *p++ = c;
        }
        c = (i << 4) | 0x402;
        for (j = 0; j < 16; j++) {
            *p++ = c;
        }
    }
}
