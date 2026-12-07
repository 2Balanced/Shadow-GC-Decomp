/* CRI SUD/GC Ver.0.05 (Sofdec user data: finds the "<SUDPS_>" header in a stream's user data),
 * 0x803CF7C4..0x803CF97C, .rodata 0x80517DA8..0x80517DF8, .bss 0x805C3DE8..0x805C3DF0.
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_adx (functions in definition order). Retail's .rodata runs the other
 * way from its .text (the banner of the init, which comes last, is first, then the strings of the
 * functions before it, from the last to the first); no compiler setting reproduces that with
 * string literals, so the strings are named constants defined in retail's order. */
#include "CRI/c3.h"

// lbl_80517DA8: sud build
static const char lbl_80517DA8[] = "\nCRI SUD/GC Ver.0.05 Build:Feb 28 2005 19:36:35\n";
// lbl_80517DDC: sud flag d
static const char lbl_80517DDC[] = "D";
// lbl_80517DE0: sud flag c
static const char lbl_80517DE0[] = "C";
// lbl_80517DE4: sud tag start
static const char lbl_80517DE4[] = "<";
// lbl_80517DE8: sud tag
static const char lbl_80517DE8[] = "<SUDPS_>";

// lbl_805C3DE8: sud init count
static int lbl_805C3DE8;
// lbl_805C3DEC: sud version
static const char *lbl_805C3DEC;

/* Searches `len` bytes for the "<SUDPS_>" tag; returns the last one found and its header size. */
void fn_803CF7C4(char *buf, int len, char **header, int *size) {
    int i;
    char *p = buf;
    *header = 0;
    *size = 0;
    if (buf == 0 || len <= 0) {
        return;
    }
    for (i = 0; i < len; p++, i++) {
        if (memcmp(p, lbl_80517DE4, 1) == 0 && memcmp(p, lbl_80517DE8, 8) == 0) {
            *header = p;
            *size = (*header == 0) ? 0 : 0x23;
        }
    }
}

/* Whether the header's flag byte at +0x13 is 'C'. */
int fn_803CF88C(char *header, int size) {
    if (header == 0 || size < 0) {
        return 0;
    }
    return strncmp(header + 0x13, lbl_80517DE0, 1) == 0;
}

/* Whether the header's flag byte at +0x12 is 'D'. */
int fn_803CF8DC(char *header, int size) {
    if (header == 0 || size < 0) {
        return 0;
    }
    return strncmp(header + 0x12, lbl_80517DDC, 1) == 0;
}

/* Finish. */
void fn_803CF92C(void) {
    if (lbl_805C3DE8 <= 0) {
        return;
    }
    lbl_805C3DE8--;
}

/* Init: counts the users and publishes the module banner. */
void fn_803CF94C(void) {
    if (lbl_805C3DE8 >= 1) {
        return;
    }
    lbl_805C3DEC = lbl_80517DA8;
    lbl_805C3DE8++;
}
