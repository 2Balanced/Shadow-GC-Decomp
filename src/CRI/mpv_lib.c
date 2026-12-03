/* CRI MPV: the library and its handles, 0x803D9E30..0x803DA83C (range c4, wave 45).
 * MPV_Init (fn_803DA4D8, the "CRI MPV/GC Ver.1.958" banner) lays out the handles and the
 * library's state (lbl_805C8E50: a clipping table, the defaults of the handle parameters, the
 * handle array); the handle check fn_803D9E30 is expanded into the functions after it here and
 * called out of line from every other file; fn_803DA2D8 takes a free handle and fn_803DA0A4 sets
 * it up, calling the small setters of mpv_dec.c (fn_803D9D04, fn_803D9D18) out of line, so those
 * belong to another file.  .rodata: the banner, the default parameters (a no-op callback,
 * fn_803D9FD4, among them), a 'ZZZZ' guard word and the version "1.958" passed to fn_803D6FC0.
 * .bss: the library's state.
 * Built with cflags_cri_mpv.  Status: NonMatching.  fn_803D9FD8, fn_803DA2D8, fn_803DA39C and
 * MPV_Init invalidate (dcbi) and lock (dcbz_l) cache lines in compiler-made loops: GC/2.7 has no
 * intrinsic for either (__dcbi compiles to a call), so they are asm statements on register
 * variables, which the compiler still unrolls as retail does; MPV_Init reads HID2 with an asm
 * statement that stores it to its local (mfspr r0 / stw r0), which is also what keeps r0 out of
 * the rest of the function as in retail.  fn_803DA0A4 needs opt_common_subs off.  11 of 11 match
 * (wave 51: MPV_Init's pooled bases by the .rodata stand-in MpvLibRodataOrder).  The
 * banner pointer is a global of its own after the library state (lbl_805C92C0: retail stores it
 * through the .bss base directly, the state's fields through the state's address).  The .bss is
 * laid out in declaration order by a stand-in the linker drops (MpvLibBssOrder). */
#include "CRI/c4.h"

void fn_803E0CF0(MpvHandle *h);
void fn_803E0CF4(MpvHandle *h);

s32 lbl_805C8E50;
u8 lbl_805C8E54[0x400];
u8 *lbl_805C9254;
MpvHandle *lbl_805C9258;
s32 lbl_805C925C[2];
MpvLibSub lbl_805C9264;
const char *lbl_805C92C0;
s32 lbl_805C92C4;

void fn_803D9FD4(void);

/* The banner (and its append line), the handles' default parameters with a guard word behind
 * them, and the sizes and byte-order word of the library: one pooled block of .rodata. */
const char lbl_805183C0[] = "\nCRI MPV/GC Ver.1.958 Build:Feb 28 2005 19:36:10\n\0Append: MW2407 GC20Apr2004Patch2\n";
const s32 lbl_80518414[17] = {
    0, 1, 1, 0, 0, 0, 3, 0x7FFFFFFF, (s32)fn_803D9FD4, 0, 0, 0, 0, 0, 0, 0, 0x5A5A5A5A,
};
const u32 lbl_80518458[3] = { 0x5C, 0x13A4, 0x1C60 };
const u32 lbl_80518464 = 0x01020304;

/* Stand-in, not in the game: an uncalled function that the linker drops.  It reaches three
 * .rodata objects ahead of the .bss stand-in below, so the unit pools .rodata first and MPV_Init's
 * two pooled bases come out as retail has them (.rodata in r31, .bss in r30: the section a unit
 * pools first gets the higher register, research-notes wave 50, agent C3). */
void MpvLibRodataOrder(s32 *out) {
    out[0] = (s32)lbl_805183C0;
    out[1] = lbl_80518414[0];
    out[2] = lbl_80518458[0];
}

/* Stand-in, not in the game: an uncalled function that the linker drops.  GC/2.7 lays the
 * file's .bss out in the order of first use, and retail has it in declaration order although
 * MPV_Init stores the banner pointer first; this reference ahead of everything keeps it so. */
void MpvLibBssOrder(void) {
    lbl_805C8E50 = 0;
    lbl_805C8E54[0] = 0;
    lbl_805C9254 = NULL;
    lbl_805C9258 = NULL;
    lbl_805C925C[0] = 0;
    lbl_805C9264.nHandles = 0;
    lbl_805C92C0 = NULL;
    lbl_805C92C4 = 0;
}

/* Checks a handle (and remembers it): 0 when it is in use, -1 otherwise. */
s32 fn_803D9E30(MpvHandle *h) {
    lbl_805C9258 = h;
    if (h == NULL) {
        return -1;
    }
    if (h->state != 2) {
        return -1;
    }
    return 0;
}

/* Reads parameter idx of a handle, or the library's default without one. */
s32 fn_803D9E60(MpvHn hn, s32 idx, s32 *value) {
    MpvHandle *h = (MpvHandle *)hn;
    s32 *params;

    if (h == NULL) {
        params = lbl_805C9264.params;
    } else {
        if (fn_803D9E30(h) != 0) {
            return fn_803D7940(NULL, MPV_ERR(0x210));
        }
        params = h->params;
    }
    *value = params[idx];
    return 0;
}

/* Sets parameter idx of a handle, or without one the default and every handle's value.
 * Parameter 8 is a callback; clearing it installs the no-op fn_803D9FD4. */
s32 fn_803D9EF0(MpvHn hn, s32 idx, s32 value) {
    MpvHandle *h = (MpvHandle *)hn;
    s32 *params;
    MpvHandle *p;
    s32 i;
    s32 n;

    if (idx == 8 && value == 0) {
        value = (s32)fn_803D9FD4;
    }
    if (h == NULL) {
        n = lbl_805C9264.nHandles;
        p = lbl_805C9264.handles;
        for (i = 0; i < n; i++) {
            if (p->state == 2) {
                p->params[idx] = value;
            }
            p++;
        }
        params = lbl_805C9264.params;
    } else {
        if (fn_803D9E30(h) != 0) {
            return fn_803D7940(NULL, MPV_ERR(0x202));
        }
        params = h->params;
    }
    params[idx] = value;
    fn_803E0CF0(h);
    return 0;
}

/* The default of callback parameter 8. */
void fn_803D9FD4(void) {
}

/* Starts a handle: its decoder state (fn_803E0CF4), and when the handles' cache lines are
 * locked (HID2 bit 28 at MPV_Init) invalidates the handle's lines: dcbi is an instruction C
 * cannot express and GC/2.7 has no intrinsic for it (__dcbi compiles to a call), so it is an asm
 * statement on register variables inside the compiler's loop. */
s32 fn_803D9FD8(MpvHn hn) {
    register MpvHandle *h = (MpvHandle *)hn;
    register s32 i;

    if (fn_803D9E30(h) != 0) {
        return fn_803D7940(NULL, MPV_ERR(0x201));
    }
    fn_803E0CF4(h);
    if (lbl_805C9264.hid2 & 0x10000000) {
        for (i = 0; i < sizeof(MpvHandle); i += 32) {
            asm {
                dcbi h, i
            }
        }
    }
    h->state = 1;
    return 0;
}

void fn_803DA090(MpvHandle *h, s32 *a, s32 *b) {
    *a = *(s32 *)((u8 *)h + 0x90);
    *b = *(s32 *)((u8 *)h + 0x94);
}

void fn_803D30A8(void);
void fn_803D3084(void);
void fn_80402208(void *dst, const void *src, s32 words);
void fn_803D7A54(MpvErrFn *err);
void fn_803D594C(MpvHandle *h);
void fn_803D332C(MpvSub078 *sub);
void fn_803E51A0(void);
void fn_803E0D08(void);
void fn_803D9D18(MpvHandle *h, s32 idx, void *func, void *obj, void *data);
void fn_803D9D04(MpvHandle *h, void *func, void *obj);
void *fn_803E0CF8(void);
void fn_803DA3F0(MpvPicInfo *info);

/* Sets a handle up: the VLC tables, its buffers in the work area and inside itself, the
 * default parameters, the decoder state and the callbacks; it is then in use. */
#pragma opt_common_subs off
MpvHandle *fn_803DA0A4(MpvHandle *h) {
    s32 i;
    MpvSub078 *sub;
    u8 *wb = lbl_805C9264.workBody;

    h->vlc[0] = lbl_805CA8C8;
    h->vlc[1] = (u8 *)lbl_805CA8CC - 0x10;
    h->vlc[2] = (u8 *)lbl_805CA8D0 - 0x20;
    h->vlc[3] = (u8 *)lbl_805CA8D4 - 0x20;
    h->vlc[4] = lbl_805CA8D8;
    h->vlc[5] = lbl_805CA8DC;
    h->vlc[6] = lbl_805CA8E0;
    h->work[3] = wb + 0x1260;
    h->work[4] = wb + 0x1280;
    h->work[0] = wb + 0x1120;
    h->work[1] = wb + 0x1100;
    h->work[2] = wb + 0x1160;
    h->clip = lbl_805C9254;
    h->blk.clip = h->clip;
    h->blk.work = (u8 *)h + 0x3A0;
    h->blk.coef0 = (s16 *)((u8 *)h + 0xD20);
    h->blk.coef1 = h->blk.coef0 + 0xC0;
    h->unk36C[0] = (u8 *)h + 0x4A0;
    h->unk36C[1] = (u8 *)h + 0x520;
    h->unk36C[2] = (u8 *)h + 0x5A0;
    h->unk36C[3] = (u8 *)h + 0x620;
    h->unk36C[4] = (u8 *)h + 0x3A0;
    h->unk36C[5] = (u8 *)h + 0x420;
    h->unk2E4 = fn_803D30A8;
    h->unk2E8 = fn_803D3084;
    h->unk18C = 0;
    fn_80402208(h->params, lbl_805C9264.params, 16);
    fn_803D7A54(&h->errFunc);
    fn_803D594C(h);
    sub = &h->sub078;
    fn_803D332C(sub);
    sub->unk48 = (u8 *)h + 0xD20;
    sub->unk2C = (u8 *)h + 0x6A0;
    sub->unk30 = h->unk36C;
    fn_803DA3F0(&h->picInfo);
    h->unk1320 = 0;
    h->unk1324 = 0;
    h->unk1348 = lbl_805CA8F0;
    h->unk134C = lbl_805CA8EC;
    h->mode = 0;
    h->stcCode[0] = 0;
    h->stcCode[1] = 0;
    h->stcCode[2] = 0;
    h->idctPrec = 0;
    h->idctFunc = fn_803E51A0;
    h->unk133C = fn_803E0D08;
    h->unk1344 = h->params[7];
    for (i = 0; i < 4; i++) {
        fn_803D9D18(h, i, NULL, NULL, NULL);
    }
    fn_803D9D04(h, NULL, NULL);
    h->state = 2;
    return h;
}
#pragma opt_common_subs reset

/* The first free handle (state 1), or NULL. */
static MpvHandle *FindFreeHandle(void) {
    s32 i;
    MpvHandle *h = lbl_805C9264.handles;

    for (i = 0; i < lbl_805C9264.nHandles; i++) {
        if (h->state == 1) {
            return h;
        }
        h++;
    }
    return NULL;
}

/* Takes a free handle: when the handles' cache lines are locked it invalidates them and
 * allocates them in the locked cache (dcbi, dcbz_l: asm statements, see fn_803D9FD8). */
MpvHn fn_803DA2D8(void) {
    MpvHandle *h = FindFreeHandle();

    if (h == NULL) {
        return NULL;
    }
    if (lbl_805C9264.hid2 & 0x10000000) {
        register MpvHandle *p = h;
        register s32 i;

        for (i = 0; i < sizeof(MpvHandle); i += 32) {
            asm {
                dcbi p, i
                dcbz_l p, i
            }
        }
    }
    h = fn_803DA0A4(h);
    h->unk1350 = fn_803E0CF8();
    return h;
}

void fn_803DFA68(void);
void fn_803E0D00(void);

/* Finishes the library's decoder state and invalidates the work area's cache lines. */
void fn_803DA39C(void) {
    register s32 i;
    register u8 *p;

    fn_803DFA68();
    fn_803E0D00();
    p = lbl_805C9264.workBody;
    if (lbl_805C9264.hid2 & 0x10000000) {
        for (i = 0; i < 0x1C60; i += 32) {
            asm {
                dcbi p, i
            }
        }
    }
}

void *memset(void *dst, int c, unsigned long n);

/* Resets the picture information.  The memset clears only the size of a pointer. */
void fn_803DA3F0(MpvPicInfo *info) {
    memset(info, 0, sizeof(info));
    info->width = 0;
    info->height = 0;
    info->mbWidth = 0;
    info->unk0C[0] = 0;
    info->unk0C[1] = 0;
    info->unk0C[2] = 0;
    info->unk0C[3] = 0;
    info->unk0C[4] = 0;
    info->unk0C[5] = 0;
    info->unk0C[6] = 0;
    info->unk0C[7] = 0;
    info->unk0C[8] = 0;
    info->unk0C[9] = 0;
    info->unk0C[10] = 0;
    info->unk38 = 3;
    info->unk3C = 1;
    info->unk40 = 1;
    info->unk44 = 1;
    info->unk48 = 0;
    info->unk4C = 0;
    info->unk50 = -1;
    info->unk52 = -1;
    info->unk54 = 0;
    info->unk55 = -1;
    info->unk56 = -1;
    info->unk57 = -1;
    info->unk58 = 0;
    info->unk59 = 1;
    info->unk5A = 0;
    info->unk5B = 0;
    info->unk5C = 0;
    info->unk5D = 255;
    info->unk5E = -1;
    info->unk5F = -1;
    info->unk60 = -1;
    info->unk61 = 0;
    info->unk62 = 255;
    info->unk63 = 255;
    info->unk64 = 255;
    info->unk68 = 0;
}

s32 fn_803DE578(void);
s32 fn_803D6FC0(const char *version, u32 size, s32 align);
void fn_804022CC(void *dst, u32 value, s32 words);
void fn_803D7A70(void);
void fn_803D9D34(void);
void fn_803D7CA8(void);
void fn_803DE34C(u8 *a, u8 *b);
void fn_803D50D4(u8 *wb);
void fn_803DFA6C(void);
void fn_803D59D8(void);
void fn_803D3458(void);
void fn_803D3354(u8 *p);
void fn_803E0D04(void);

/* The checks MPV_Init makes before it touches anything: the layout of the handle, the decoder's
 * own check (fn_803DE578), the guard behind the default parameters, the version, the byte
 * order. */
static s32 MpvCheckEnv(void) {
    u32 align = 0x3A0;
    u32 size = sizeof(MpvHandle);

    if (align & 31) {
        return fn_803D7940(NULL, MPV_ERR(0xFF06));
    }
    if (fn_803DE578() != 0) {
        return fn_803D7940(NULL, MPV_ERR(0xFF03));
    }
    if (size > 0x2000) {
        return fn_803D7940(NULL, MPV_ERR(0xFF01));
    }
    if (lbl_80518414[16] != 0x5A5A5A5A) {
        return fn_803D7940(NULL, MPV_ERR(0xFF02));
    }
    if (fn_803D6FC0("1.958", 0x13A4, 0x80) != 0) {
        return fn_803D7940(NULL, MPV_ERR(0xFF07));
    }
    if (*(const u8 *)&lbl_80518464 != 1) {
        for (;;) {
            ((void (*)(void))-1)();
        }
    }
    return 0;
}

/* MPV_Init: n handles in the work area at work (aligned to 32 bytes here). */
s32 fn_803DA4D8(u32 n, u8 *buf) {
    s32 cnt;
    MpvHandle *h;
    u8 *clip;
    u8 *work;
    u8 *hb;
    register s32 i;
    register u8 *wb;
    u32 hid2;
    s32 err;

    lbl_805C92C0 = lbl_805183C0;
    err = MpvCheckEnv();
    if (err != 0) {
        if (err == MPV_ERR(0xFF05)) {
            return err;
        }
        for (;;) {
        }
    }
    asm { /* HID2 (SPR 920; the assembler's own HID2 name is another register) */
        mfspr r0, 920
        stw r0, hid2
    }
    if (lbl_805C8E50 == 0) {
        hid2 &= ~0x10000000;
    }
    lbl_805C9264.hid2 = hid2;
    hb = (u8 *)(((u32)buf + 31) & ~31);
    fn_804022CC(hb, 0, ((n << 13) + 0x2000) >> 2);
    work = hb + n * sizeof(MpvHandle);
    wb = work + 0x3A0;
    if (lbl_805C9264.hid2 & 0x10000000) {
        for (i = 0; i < 0x1C60; i += 32) {
            asm {
                dcbi wb, i
                dcbz_l wb, i
            }
        }
    }
    fn_80402208(lbl_805C9264.params, lbl_80518414, 16);
    lbl_805C9264.work = work;
    lbl_805C9264.workBody = wb;
    lbl_805C9264.nHandles = n;
    lbl_805C9264.handles = (MpvHandle *)hb;
    fn_803D7A70();
    fn_803D9D34();
    fn_803D7CA8();
    fn_803DE34C(wb + 0x12B0, wb);
    fn_803D50D4(wb);
    fn_803DFA6C();
    fn_803D59D8();
    clip = lbl_805C8E54;
    for (i = 0; i < 0x180; i++) {
        *clip++ = 0;
    }
    for (i = 0; i < 256; i++) {
        *clip++ = i;
    }
    for (i = 0; i < 0x180; i++) {
        *clip++ = 255;
    }
    lbl_805C9254 = lbl_805C8E54 + 0x180;
    if (wb + 0x1860 != NULL) {
        fn_80402208(wb + 0x1860, lbl_805C8E54, 0x100);
        lbl_805C9254 = wb + 0x19E0;
    }
    cnt = lbl_805C9264.nHandles;
    h = lbl_805C9264.handles;
    for (i = 0; i < cnt; i++) {
        h->state = 1;
        h++;
    }
    fn_803D3458();
    fn_803D3354(wb + 0x1160);
    fn_803E0D04();
    return 0;
}
