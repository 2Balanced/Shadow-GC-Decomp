/* CRI MPV: MPEG start-code search, 0x803D7038..0x803D72D4 (range c4, wave 45).
 * fn_803D7038 scans forwards and fn_803D7124 backwards for a start code (00 00 01 xx) whose
 * class (fn_803D7224) is in a mask; Sofdec's demultiplexer calls all three.  fn_803D72D4 in the
 * next file calls fn_803D7224 out of line although automatic inlining would expand it, so the
 * file ends here.  No data.
 * Built with cflags_cri_mpv.  Status: Matching. */
#include "CRI/c4.h"

u32 fn_803D7224(u8 *p);

/* Returns the first start code at or after p, within len bytes, whose class is in mask. */
char *fn_803D7038(char *p, s32 len, u32 mask) {
    char c;
    char *end = p + len;
    s32 state = 0;

    while (p < end) {
        c = *p++;
        switch (state) {
        case 0:
            if (c == 0) {
                state = 1;
            }
            break;
        case 1:
            if (c == 0) {
                state = 2;
            } else {
                state = 0;
            }
            break;
        case 2:
            if (c == 1) {
                state = 3;
            } else if (c != 0) {
                state = 0;
            }
            break;
        case 3:
            if (mask & fn_803D7224((u8 *)p - 4)) {
                return p - 4;
            }
            state = 0;
            break;
        }
    }
    return NULL;
}

/* Returns the last start code before p, within len bytes, whose class is in mask. */
char *fn_803D7124(char *p, s32 len, u32 mask) {
    char c;
    char *start = p - len;
    s32 state = 0;

    while (start < p) {
        c = *--p;
        switch (state) {
        case 0:
            state = 1;
            break;
        case 1:
            if (c == 1) {
                state = 2;
            }
            break;
        case 2:
            if (c == 0) {
                state = 3;
            } else if (c != 1) {
                state = 1;
            }
            break;
        case 3:
            if (c == 0) {
                if (mask & fn_803D7224((u8 *)p)) {
                    return p;
                }
                state = 0;
            } else if (c != 1) {
                state = 1;
            } else {
                state = 2;
            }
            break;
        }
    }
    return NULL;
}

/* Classifies the start code at p: 4 picture, 3 first slice, 1 other slice, 0x20 user data,
 * 0x40 sequence header, 0x10 extension, 0x80 sequence end, 8 group of pictures, 0 other. */
u32 fn_803D7224(u8 *p) {
    s32 code;
    u32 type;

    code = (p[0] << 8) | p[1];
    code <<= 8;
    code |= p[2];
    code <<= 8;
    code |= p[3];
    if (code == 0x100) {
        type = 4;
    } else if (code == 0x101) {
        type = 3;
    } else if (code > 0x101 && code <= 0x1AF) {
        type = 1;
    } else if (code == 0x1B2) {
        type = 0x20;
    } else if (code == 0x1B3) {
        type = 0x40;
    } else if (code == 0x1B5) {
        type = 0x10;
    } else if (code == 0x1B7) {
        type = 0x80;
    } else if (code == 0x1B8) {
        type = 8;
    } else {
        type = 0;
    }
    return type;
}
