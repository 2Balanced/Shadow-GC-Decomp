/* CRI MPV: the library and its handles, 0x803D9E30..0x803DA83C (range c4, wave 45).
 * MPV_Init (fn_803DA4D8, the "CRI MPV/GC Ver.1.958" banner) lays out the handles and the
 * library's state (lbl_805C8E50: a clipping table, the defaults of the handle parameters, the
 * handle array); the handle check fn_803D9E30 is expanded into the functions after it here and
 * called out of line from every other file; fn_803DA2D8 takes a free handle and fn_803DA0A4 sets
 * it up, calling the small setters of mpv_dec.c (fn_803D9D04, fn_803D9D18) out of line, so those
 * belong to another file.  .rodata: the banner, the default parameters (a no-op callback,
 * fn_803D9FD4, among them), a 'ZZZZ' guard word and the version "1.958" passed to fn_803D6FC0.
 * .bss: the library's state.
 * Built with cflags_cri_mpv.  Status: NonMatching.  Not written: fn_803D9FD8, fn_803DA2D8,
 * fn_803DA39C and fn_803DA4D8 invalidate (dcbi) and lock (dcbz_l) the handles' cache lines in
 * compiler-made loops, instructions C cannot express (an asm statement for them is outside the
 * CRI rule); fn_803DA0A4 is not written yet. */
#include "CRI/c4.h"

void fn_803E0CF0(MpvHandle *h);

s32 lbl_805C8E50;
u8 lbl_805C8E54[0x400];
u8 *lbl_805C9254;
MpvHandle *lbl_805C9258;
s32 lbl_805C925C[2];
MpvLibSub lbl_805C9264;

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

void fn_803D9FD4(void);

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

void fn_803DA090(MpvHandle *h, s32 *a, s32 *b) {
    *a = *(s32 *)((u8 *)h + 0x90);
    *b = *(s32 *)((u8 *)h + 0x94);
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
