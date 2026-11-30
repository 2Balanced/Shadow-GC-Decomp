/* CRI Sofdec SFD: the transfer module with error code group 0x05 (0xFF0005xx).
 *
 * 0x803F1768-0x803F1890 (.rodata 0x80518650-0x80518688: the module's entry table, referenced from
 * MWSFD's transfer lists). A field reader that no table names comes first, then the module's entries in
 * table order (deferred inlining emits them in reverse); the entry table follows. Most entries do nothing; two report 0xFF000501 and three pass on to the stream-joint
 * buffer code (CRI/sfd_sj.c) with the handle's buffer at +0x1F44.
 */
#include <CRI/c6.h>

s32 fn_803EF2B0(void *hn, void *buf, s32 flag);
s32 fn_803EF790(void *hn, void *buf, s32 a, s32 b);
s32 fn_803EFA14(void *hn, void *buf, s32 a);

typedef struct SfdM05Hn {
    u8 pad0[0x1F44];
    void *buf;          /* 0x1F44 */
    u8 pad1[0x1F7C - 0x1F48];
    struct {
        u8 pad[0x20];
        s32 val;
    } *info;            /* 0x1F7C */
} SfdM05Hn;

s32 fn_803F1884(SfdM05Hn *hn) {
    return hn->info->val;
}

s32 fn_803F187C(void) {
    return 0;
}

s32 fn_803F1874(void) {
    return 0;
}

s32 fn_803F1848(SfdM05Hn *hn) {
    fn_803EF2B0(hn, hn->buf, 1);
    return 0;
}

s32 fn_803F1840(void) {
    return 0;
}

s32 fn_803F1838(void) {
    return 0;
}

s32 fn_803F1830(void) {
    return 0;
}

s32 fn_803F1828(void) {
    return 0;
}

s32 fn_803F1820(void) {
    return 0;
}

s32 fn_803F1818(void) {
    return 0;
}

s32 fn_803F17F0(SfdM05Hn *hn, s32 a) {
    return fn_803EFA14(hn, hn->buf, a);
}

s32 fn_803F17C0(SfdM05Hn *hn, s32 a, s32 b) {
    return fn_803EF790(hn, hn->buf, a, b);
}

s32 fn_803F1798(void *hn) {
    return fn_803F1478(hn, 0xFF000501);
}

s32 fn_803F1770(void *hn) {
    return fn_803F1478(hn, 0xFF000501);
}

s32 fn_803F1768(void) {
    return 0;
}

const SfdTrnIf lbl_80518650 = {
    {
        fn_803F187C, fn_803F1874, fn_803F1848, fn_803F1840, fn_803F1838, fn_803F1830, fn_803F1828,
        fn_803F1820, fn_803F1818, fn_803F17F0, fn_803F17C0, fn_803F1798, fn_803F1770, fn_803F1768,
    },
};
