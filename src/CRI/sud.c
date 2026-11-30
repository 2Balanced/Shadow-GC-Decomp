/* CRI SUD/GC Ver.0.05 (Sofdec user data: finds the "<SUDPS_>" header in a stream's user data),
 * 0x803CF7C4..0x803CF97C, .rodata 0x80517DA8..0x80517DF8, .bss 0x805C3DE8..0x805C3DF0.
 *
 * Written from the retail code; no string names these functions, so they keep their fn_ names.
 * C, built with cflags_cri_adx (functions in definition order). Retail's .rodata runs the other
 * way from its .text (the banner of the init, which comes last, is first, then the strings of the
 * functions before it, from the last to the first); no compiler setting reproduces that with
 * string literals, so the strings are named constants defined in retail's order. */
#include "CRI/c3.h"

static const char sud_build[] = "\nCRI SUD/GC Ver.0.05 Build:Feb 28 2005 19:36:35\n";
static const char sud_flag_d[] = "D";
static const char sud_flag_c[] = "C";
static const char sud_tag_start[] = "<";
static const char sud_tag[] = "<SUDPS_>";

static int sud_init_count;
static const char *sud_version;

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
        if (memcmp(p, sud_tag_start, 1) == 0 && memcmp(p, sud_tag, 8) == 0) {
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
    return strncmp(header + 0x13, sud_flag_c, 1) == 0;
}

/* Whether the header's flag byte at +0x12 is 'D'. */
int fn_803CF8DC(char *header, int size) {
    if (header == 0 || size < 0) {
        return 0;
    }
    return strncmp(header + 0x12, sud_flag_d, 1) == 0;
}

/* Finish. */
void fn_803CF92C(void) {
    if (sud_init_count <= 0) {
        return;
    }
    sud_init_count--;
}

/* Init: counts the users and publishes the module banner. */
void fn_803CF94C(void) {
    if (sud_init_count >= 1) {
        return;
    }
    sud_version = sud_build;
    sud_init_count++;
}
