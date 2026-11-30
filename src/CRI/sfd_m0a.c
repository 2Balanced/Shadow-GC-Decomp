/* CRI Sofdec SFD: the transfer module with error code group 0x0A (0xFF000Axx), transfer slot 6.
 *
 * 0x803EEB60-0x803EF03C (.rodata 0x805185C0-0x805185F8: the module's entry table, referenced from
 * MWSFD's transfer lists). Three library calls that pass on to the callbacks the handle keeps at
 * +0x2114 (0xFF0001A3/0xFF0001A4 report a bad handle), then the entries in table order (deferred
 * inlining emits the file in reverse). Four entries report 0xFF000A01, four forward a request
 * (3, 5..8) to fn_803FDD44, one points the callback pointer at the handle's own set at +0x34FC.
 */
#include <CRI/c6.h>

typedef struct SfdM0aCb {
    u8 pad0[0x0C];
    void (*fnC)(void *hn, s32 a);           /* 0x0C */
    s32 (*fn10)(void *hn);                  /* 0x10 */
    void (*fn14)(void *hn, s32 a);          /* 0x14 */
} SfdM0aCb;

#define M0A_CB(hn) (*(SfdM0aCb **)((u8 *)(hn) + 0x2114))
#define M0A_X211C(hn) (*(s32 *)((u8 *)(hn) + 0x211C))

s32 fn_803F1378(void *hn);
s32 fn_803FC0D8(void *hn, s32 trn);
s32 fn_803FDD44(void *hn, s32 a, s32 b, s32 c, s32 d);
s32 fn_803FDD24(void *hn, s32 a);
s32 fn_803FDD34(void *hn, s32 a, s32 b);
s32 fn_803FDD04(void *hn, s32 a);
s32 fn_803FDD14(void *hn, s32 a, s32 b);
s32 fn_803EF2A0(void *hn, s32 a);
s32 fn_803EF280(void *hn, s32 a);

void fn_803EEFBC(void *hn, s32 a) {
    if (fn_803F1378(hn) != 0) {
        fn_803F1478(NULL, 0xFF0001A3);
        return;
    }
    if (fn_803FC0D8(hn, 6) != 0) {
        M0A_CB(hn)->fnC(hn, a);
    }
}

s32 fn_803EEF40(void *hn) {
    if (fn_803F1378(hn) != 0) {
        fn_803F1478(NULL, 0xFF0001A4);
        return 0;
    }
    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    return M0A_CB(hn)->fn10(hn);
}

void fn_803EEEDC(void *hn, s32 a) {
    if (fn_803FC0D8(hn, 6) != 0 && M0A_CB(hn)->fn14 != NULL) {
        M0A_CB(hn)->fn14(hn, a);
    }
}

s32 fn_803EEED4(void) {
    return 0;
}

s32 fn_803EEECC(void) {
    return 0;
}

s32 fn_803EEE18(void *hn) {
    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    if (fn_803FDD24(hn, 7) != 1 && fn_803EF2A0(hn, M0A_X211C(hn)) == 1) {
        fn_803FDD34(hn, 7, 1);
    }
    if (fn_803FDD04(hn, 7) != 1 && fn_803EF280(hn, M0A_X211C(hn)) == 1) {
        fn_803FDD14(hn, 7, 1);
    }
    return 0;
}

s32 fn_803EEDCC(void *hn) {
    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    M0A_CB(hn) = (SfdM0aCb *)((u8 *)hn + 0x34FC);
    return 0;
}

s32 fn_803EEDC4(void) {
    return 0;
}

s32 fn_803EED58(void *hn) {
    s32 err;
    s32 ret;
    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    err = fn_803FDD44(hn, 3, 5, 0, 0);
    ret = 0;
    if (err != 0) {
        ret = err;
    }
    return ret;
}

s32 fn_803EECEC(void *hn) {
    s32 err;
    s32 ret;
    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    err = fn_803FDD44(hn, 3, 6, 0, 0);
    ret = 0;
    if (err != 0) {
        ret = err;
    }
    return ret;
}

s32 fn_803EEC80(void *hn) {
    s32 err;
    s32 ret;
    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    err = fn_803FDD44(hn, 3, 7, 0, 0);
    ret = 0;
    if (err != 0) {
        ret = err;
    }
    return ret;
}

s32 fn_803EEC08(void *hn, s32 a) {
    s32 err;
    s32 ret;
    if (fn_803FC0D8(hn, 6) == 0) {
        return 0;
    }
    err = fn_803FDD44(hn, 3, 8, a, 0);
    ret = 0;
    if (err != 0) {
        ret = err;
    }
    return ret;
}

s32 fn_803EEBE0(void *hn) {
    return fn_803F1478(hn, 0xFF000A01);
}

s32 fn_803EEBB8(void *hn) {
    return fn_803F1478(hn, 0xFF000A01);
}

s32 fn_803EEB90(void *hn) {
    return fn_803F1478(hn, 0xFF000A01);
}

s32 fn_803EEB68(void *hn) {
    return fn_803F1478(hn, 0xFF000A01);
}

s32 fn_803EEB60(void) {
    return 0;
}

const SfdTrnIf lbl_805185C0 = {
    {
        fn_803EEED4, fn_803EEECC, fn_803EEE18, fn_803EEDCC, fn_803EEDC4, fn_803EED58, fn_803EECEC,
        fn_803EEC80, fn_803EEC08, fn_803EEBE0, fn_803EEBB8, fn_803EEB90, fn_803EEB68, fn_803EEB60,
    },
};
