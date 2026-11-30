/* CRI ADX: error reporting (ADXERR), 0x803BCB40-0x803BD190 (rodata 0x80514F80-0x80514F88, bss
 * 0x805A7F00-0x805A8028). The callback the application registers, its object, a work string and
 * the message buffer every ADX module's "E0xxxxxxx ..." messages are assembled in. The number
 * formatter is expanded twice in fn_803BCB40 (automatic inlining); its digit loop writes into the
 * caller's buffer and the reversed copy reads the work string, as retail does, and the second
 * length is computed from sizeof of a pointer (4), also as retail does. */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern u32 strlen(const char *s);
extern char *strncat(char *dst, const char *src, u32 n);
extern char *fn_803ACABC(char *dst, const char *src, u32 n); /* strncpy */
extern void fn_803CBB34(const char *fmt, ...);

void (*lbl_805A7F00)(void *obj, char *msg) = NULL;
void *lbl_805A7F04 = NULL;
char lbl_805A7F08[0x20];
char lbl_805A7F28[0x100];

static void adxerr_itoa(s32 n, char *s, s32 len) {
    s32 i;
    s32 l;

    for (i = 0; i < 32; i++) {
        s[i] = n % 10;
        n /= 10;
        if (n == 0) {
            s[i] = '\0';
            break;
        }
    }
    l = strlen(lbl_805A7F08);
    l = (l < len - 1) ? l : len - 1;
    for (i = 0; i < l; i++) {
        s[i] = lbl_805A7F08[l - 1 - i];
    }
    s[i] = '\0';
}

void fn_803BCB40(s32 n1, s32 n2, char *buf, s32 len) {
    adxerr_itoa(n1, buf, len);
    strncat(buf, " ", len - strlen(buf) - 1);
    adxerr_itoa(n2, buf + strlen(buf), sizeof(buf) - strlen(buf));
}

void fn_803BD01C(char *msg1, char *msg2) {
    fn_803ACABC(lbl_805A7F28, msg1, 0xFF);
    strncat(lbl_805A7F28, msg2, 0xFF);
    if (lbl_805A7F00 != NULL) {
        lbl_805A7F00(lbl_805A7F04, lbl_805A7F28);
    }
    fn_803CBB34(lbl_805A7F28);
}

void fn_803BD09C(char *msg) {
    fn_803ACABC(lbl_805A7F28, msg, 0xFF);
    if (lbl_805A7F00 != NULL) {
        lbl_805A7F00(lbl_805A7F04, lbl_805A7F28);
    }
    fn_803CBB34(lbl_805A7F28);
}

void fn_803BD100(void) {
    memset(lbl_805A7F28, 0, sizeof(lbl_805A7F28));
    lbl_805A7F00 = NULL;
    lbl_805A7F04 = NULL;
}

void fn_803BD148(void) {
    memset(lbl_805A7F28, 0, sizeof(lbl_805A7F28));
    lbl_805A7F00 = NULL;
    lbl_805A7F04 = NULL;
}

