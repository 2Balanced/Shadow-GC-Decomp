/* CRI MPV: picture decoding, 0x803D8570..0x803D9E30 (range c4, wave 45).
 * The sequence, group, picture and user-data headers (fn_803D8F08, fn_803D8D4C, fn_803D88B4,
 * fn_803D86FC with the "IDCPREC"/"STCCODE" user-data parser fn_803D8570), the decode of one
 * picture (fn_803D9580, and fn_803D94D0 for a picture in memory), the handle's user-data and
 * callback setters, and the table of macroblock decoders (lbl_805C8D60, filled by fn_803D9D34)
 * that the picture header selects from.  Its start is where the .rodata after mpv_ver.c begins
 * (the picture header's table of slice decoders, then the user-data keywords); its end is the
 * handle check fn_803D9E30, which mpv_lib.c expands into the functions after it.
 * .bss: the decoder table.
 * Built with cflags_cri_mpv.  Status: Matching (wave 52; the 4-byte .rodata gap is the padding
 * to mpv_lib.c's 8-aligned .rodata).  Wave 47: fn_803D8570 matches with the keyword pointer
 * written (data + 4) + i; fn_803D88B4 with params[4] read into a local (set) next to sel and
 * opt_common_subs off for the function; in fn_803D9580 the extension case (0x10) matches with the
 * chunk's data in a local (d) declared after ptr and bits, and ptr declared ahead of bits.
 * Wave 52 (tools/alloctrace.py, probes/CRI_mpv_dec_w52c1*.py): fn_803D9580's user-data case needs
 * its bit position and pointer coloured after the loop-top search's p and before its type (r29 and
 * r26).  That case is an inline function (MpvUserData) and the loop-top search is one inline level
 * deeper (SearchStartCodeTop), so it is expanded later and its locals are numbered below the
 * case's; its two chunks then live in the caller's frame (tck/trest, declared last, trest first)
 * to keep retail's stack layout.  fn_803D94D0 is defined ahead of fn_803D9580 as retail orders
 * them, and the helpers are static inline so that no out-of-line copy is emitted.
 * fn_803D86FC needs opt_propagation off (size is a copy of i that retail keeps).
 * The decoder table's five arrays are laid out in address order by a stand-in that the linker
 * drops (MpvDecTableOrder). */
#include "CRI/c4.h"

int fn_803AC8DC(const char *a, const char *b, unsigned long n);
int atoi(const char *s);
s32 fn_803D7224(u8 *p);
void fn_803E51A0(void);
void fn_803E93D0(void);
void fn_803E0D08(void);
SjObj *fn_803C97D4(u8 *data, s32 len);
s32 fn_803D9580(MpvHn hn, SjObj *sj);
void *memset(void *dst, int c, unsigned long n);
void *memcpy(void *dst, const void *src, unsigned long n);
void fn_803DEC08(void);
void fn_803DE58C(void);
void fn_803DF8FC(void);
void fn_803DF6CC(void);
void fn_803DF618(void);
void fn_803DF540(void);
void fn_803D548C(void);
void fn_803D6BC8(void);
void fn_803D65F4(void);
void fn_803D5DF0(void);
void fn_803D5A20(void);
void fn_803D53D8(void);
void fn_80402208(void *dst, const void *src, s32 words);
void fn_804022CC(void *dst, u32 value, s32 words);
char *fn_803D7038(char *p, s32 len, u32 mask);
s32 fn_803E0CE8(MpvHandle *h, SjObj *sj);
void fn_803CAEE4(SjChunk *ck, s32 len, SjChunk *a, SjChunk *b);

/* The macroblock decoders, by picture type and macroblock kind (one pooled block of .bss,
 * lbl_805C8D60). */
void *lbl_805C8D60[2][5];
void *lbl_805C8D88[2][5];
void *lbl_805C8DB0[2][5];
void *lbl_805C8DD8[2][2][5];
void *lbl_805C8E28[2][5];

/* The slice decoders of each picture type (I, P, B, D). */
void *const lbl_80518398[5] = {
    NULL, fn_803D6BC8, fn_803D65F4, fn_803D5DF0, fn_803D5A20,
};

/* Reads the user data of a sequence: "IDCPREC" selects the IDCT's precision, "STCCODE" gives
 * three numbers; returns -1 when the first of them is 8. */
s32 fn_803D8570(MpvHandle *h, u8 *data, s32 len) {
    s32 ret;
    char *p;
    s32 i;

    ret = 0;
    for (i = 0; i < len - 4; i++) {
        p = (char *)(data + 4) + i;
        if (fn_803AC8DC(p, "IDCPREC", 7) == 0) {
            if (atoi(p + 0x10) == 0) {
                h->idctPrec = 0;
            } else {
                h->idctPrec = 3;
            }
        }
        if (fn_803AC8DC(p, "STCCODE", 7) == 0) {
            h->stcCode[0] = atoi(p + 0x10);
            h->stcCode[1] = atoi(p + 0x18);
            h->stcCode[2] = atoi(p + 0x20);
        }
        if (fn_803D7224((u8 *)p) != 0) {
            break;
        }
    }
    if (h->idctPrec == 0) {
        h->idctFunc = fn_803E51A0;
        h->unk1348 = lbl_805CA8F0;
        h->unk134C = lbl_805CA8EC;
    } else {
        h->idctFunc = fn_803E93D0;
        h->unk1348 = lbl_805CA8E8;
        h->unk134C = lbl_805CA8E4;
    }
    if (h->stcCode[0] == 8) {
        ret = -1;
    } else {
        if (h->idctPrec == 0) {
            h->idctFunc = fn_803E51A0;
        } else {
            h->idctFunc = fn_803E93D0;
        }
        h->unk133C = fn_803E0D08;
    }
    return ret;
}

/* Reads a user-data block: the bytes up to the next start code (-1 when none follows within
 * len), the sequence's own keywords (kind 1), a copy into the stream joint of the kind's callback
 * slot and the slot's callback, and for kind 3 a copy into the user-data buffer.  size is a copy of i that propagation would merge away
 * (retail keeps both: opt_propagation off). */
#pragma opt_propagation off
s32 fn_803D86FC(MpvHandle *h, u8 *data, s32 len) {
    SjObj *sj;
    s32 end;
    s32 ret;
    s32 i;
    s32 kind = h->unk1354;
    void (*func)(void *, s32);
    SjChunk ck;
    SjChunk ck2;
    s32 n;
    s32 size;

    ret = 0;
    end = 0;
    for (i = 4; i < len - 3; i++) {
        if (fn_803D7224(data + i) != 0) {
            break;
        }
    }
    if (i == len - 3) {
        end = -1;
    }
    size = i;
    if (kind == 1) {
        ret = fn_803D8570(h, data, i);
    }
    sj = (SjObj *)h->cb[kind].func;
    if (sj != NULL) {
        sj->vtbl->get(sj, 0, size, &ck);
        memcpy(ck.data, data, ck.len);
        sj->vtbl->unget(sj, 1, &ck);
        if (ck.len < size) {
            sj->vtbl->get(sj, 0, size - ck.len, &ck2);
            memcpy(ck2.data, data + ck.len, ck2.len);
            sj->vtbl->unget(sj, 1, &ck2);
        }
        func = (void (*)(void *, s32))h->cb[kind].obj;
        if (func != NULL) {
            func(h->cb[kind].data, kind);
        }
    }
    if (kind == 3 && h->usrFunc != NULL) {
        n = (s32)h->usrObj;
        if (size < n) {
            n = size;
        }
        h->usrData = (void *)n;
        memcpy(h->usrFunc, data, (s32)h->usrData);
    }
    if (ret != 0) {
        return ret;
    }
    return end;
}
#pragma opt_propagation reset

/* The bit reader (as in mpv_api.c's fn_803D7EC4 and mpv_skip.c): cur holds the next bits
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

/* Stand-in, not in the game: an uncalled function that the linker drops.  GC/2.7 lays the
 * decoder tables out in the order of their first use, and retail has them in address order
 * although fn_803D88B4 reads the last one first; this reference ahead of it keeps them so. */
void *MpvDecTableOrder(s32 i) {
    return (u8 *)lbl_805C8D60[0][i] + (u32)lbl_805C8D88[0][i] + (u32)lbl_805C8DB0[0][i] +
           (u32)lbl_805C8DD8[0][0][i] + (u32)lbl_805C8E28[0][i];
}

/* Reads a picture header: the temporal reference, the picture type and the VBV delay, the
 * motion-vector ranges of P and B pictures, then selects the slice and macroblock decoders of
 * the picture type and skips the extra information. */
#pragma opt_common_subs off
s32 fn_803D88B4(MpvHandle *h, SjObj *sj) {
    u32 nxt;
    s32 bits;
    u32 cur;
    u32 *ptr;
    u32 top;
    u32 w0;
    u32 w1;
    s32 type;
    s32 sel;
    s32 set;
    u32 v;
    u32 rsize;
    MpvMotion *mv;
    SjChunk rest;

    h->unk1354 = 3;
    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
    BS_OPEN(h->ck.data);
    BS_GET(h->picInfo.unk0C[2], 10);
    BS_GET(v, 3);
    h->picInfo.unk0C[3] = v;
    BS_GET(h->unk2BC, 16);
    type = h->picInfo.unk0C[3];
    if (type == 1 || type == 2) {
        h->unk1398++;
        h->unk139C = 0;
        h->picInfo.unk68 = h->unk1398 << 16;
    } else {
        h->unk139C++;
        h->picInfo.unk68 = ((h->unk1398 - 1) << 16) | h->unk139C;
    }
    if (type == 2 || type == 3) {
        mv = (MpvMotion *)h->unk2F0;
        BS_GET1(mv->fullPel);
        BS_GET(rsize, 3);
        mv->rsize = --rsize;
        mv->shift = 27 - rsize;
        mv->f = 1 << rsize;
    }
    if (type == 3) {
        mv = (MpvMotion *)h->unk314;
        BS_GET1(mv->fullPel);
        BS_GET(rsize, 3);
        mv->rsize = --rsize;
        mv->shift = 27 - rsize;
        mv->f = 1 << rsize;
    }
    sel = h->params[6] != 3;
    set = h->params[4];
    h->unk2C8 = fn_803D548C;
    h->unk2CC = fn_803D53D8;
    h->sliceFunc = lbl_80518398[type];
    h->unk2C4 = lbl_805C8E28[sel][type];
    h->unk2D0 = lbl_805C8DD8[set][sel][type];
    h->unk2D8 = lbl_805C8D88[sel][type];
    h->unk2DC = lbl_805C8DB0[sel][type];
    h->unk2E0 = lbl_805C8D60[sel][type];
    h->skipFunc = h->unk2DC;
    for (;;) {
        if ((cur >> 31) == 0) {
            bits++;
            if (bits >= 32) {
                bits -= 32;
                ptr++;
            }
            break;
        }
        bits += 9;
        if (bits >= 32) {
            bits -= 32;
            cur = nxt << bits;
            nxt = *ptr++;
        } else {
            cur <<= 9;
        }
        if (h->ck.len <= (s32)((u8 *)(ptr - 2) + ((bits + 7) >> 3) - h->ck.data)) {
            return -3;
        }
    }
    fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits + 7) >> 3) - h->ck.data, &h->ck, &rest);
    sj->vtbl->unget(sj, 0, &h->ck);
    sj->vtbl->put(sj, 1, &rest);
    return 0;
}
#pragma opt_common_subs reset

/* Reads a group-of-pictures header: the time code, the closed and broken-link flags. */
s32 fn_803D8D4C(MpvHandle *h, SjObj *sj) {
    u32 nxt;
    s32 bits;
    u32 cur;
    u32 *ptr;
    u32 top;
    u32 w0;
    u32 w1;
    u32 tc;
    SjChunk rest;

    h->unk1354 = 2;
    h->picInfo.unk0C[9]++;
    h->unk1398 = 0;
    h->unk139C = 0;
    h->picInfo.unk68 = 0;
    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
    BS_OPEN(h->ck.data);
    BS_GET(tc, 25);
    h->picInfo.unk0C[8] = tc & 0x3F;
    h->picInfo.unk0C[7] = (tc >> 6) & 0x3F;
    h->picInfo.unk0C[6] = (tc >> 13) & 0x3F;
    h->picInfo.unk0C[5] = (tc >> 19) & 0x1F;
    h->picInfo.unk0C[4] = tc >> 24;
    BS_GET1(h->unk2B4);
    BS_GET1(h->unk2B8);
    fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits + 7) >> 3) - h->ck.data, &h->ck, &rest);
    sj->vtbl->unget(sj, 0, &h->ck);
    sj->vtbl->put(sj, 1, &rest);
    return 0;
}

/* The zigzag scan order and the default intra quantiser matrix (in another file's .bss). */
extern s8 lbl_805C8CE8[64];
extern u8 lbl_805C8CA8[64];

/* Reads a sequence header: the picture size, aspect ratio, frame rate, bit rate and VBV size,
 * and the quantiser matrices (the defaults when the stream has none). */
s32 fn_803D8F08(MpvHandle *h, SjObj *sj) {
    u32 nxt;
    s32 bits;
    u32 cur;
    u32 *ptr;
    u32 top;
    u32 w0;
    u32 w1;
    u32 v;
    s32 i;
    SjChunk rest;

    h->unk1354 = 1;
    h->picInfo.unk0C[10]++;
    h->unk1398 = 0;
    h->unk139C = 0;
    h->picInfo.unk68 = 0;
    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
    BS_OPEN(h->ck.data);
    BS_GET(h->picInfo.width, 12);
    BS_GET(h->picInfo.height, 12);
    BS_GET(h->aspect, 4);
    BS_GET(v, 4);
    h->picInfo.unk0C[1] = v;
    BS_GET(h->bitRate, 18);
    BS_SKIP(1);
    BS_GET(h->vbvSize, 10);
    BS_GET1(h->unk2B0);
    BS_GET1(v);
    if (v != 0) {
        for (i = 0; i < 64; i++) {
            BS_GET(v, 8);
            h->qIntra[lbl_805C8CE8[i]] = v;
        }
    } else {
        fn_80402208(h->qIntra, lbl_805C8CA8, 16);
    }
    BS_GET1(v);
    if (v != 0) {
        for (i = 0; i < 64; i++) {
            BS_GET(v, 8);
            h->qNonIntra[lbl_805C8CE8[i]] = v;
        }
    } else {
        fn_804022CC(h->qNonIntra, 0x10101010, 16);
    }
    h->picInfo.mbWidth = (h->picInfo.width + 15) >> 4;
    h->picInfo.unk0C[0] = (h->picInfo.height + 15) >> 4;
    h->mbCount = h->picInfo.unk0C[0] * h->picInfo.mbWidth - 1;
    h->picInfo.unk48 = h->bitRate;
    h->picInfo.unk4C = h->vbvSize;
    h->picInfo.unk59 = h->aspect;
    h->picInfo.unk5A = h->unk2B0;
    fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits + 7) >> 3) - h->ck.data, &h->ck, &rest);
    sj->vtbl->unget(sj, 0, &h->ck);
    sj->vtbl->put(sj, 1, &rest);
    return 0;
}

/* Decodes a picture held in memory; *used receives the number of bytes consumed. */
s32 fn_803D94D0(MpvHn hn, SjChunk *ck, s32 *used) {
    s32 ret;
    SjObj *sj;

    sj = fn_803C97D4(ck->data, ck->len);
    if (sj == NULL) {
        return -1;
    }
    ret = fn_803D9580(hn, sj);
    *used = ck->len - sj->vtbl->count(sj, 1);
    sj->vtbl->destroy(sj);
    return ret;
}

/* The start-code search of mpv_api.c's fn_803D841C (the same code; expanded here): passes over
 * the stream up to the next start code and returns its class, or 0 at the end of the data. */
static inline s32 SearchStartCode(SjObj *sj) {
    SjChunk ck;
    SjChunk rest;
    char *p;
    s32 type;

    for (;;) {
        sj->vtbl->get(sj, 1, 0x7FFFFFFF, &ck);
        if (ck.len < 4) {
            sj->vtbl->put(sj, 1, &ck);
            type = 0;
            goto end;
        }
        p = fn_803D7038((char *)ck.data, ck.len, 0xFFFFFFFF);
        if (p != NULL) {
            break;
        }
        fn_803CAEE4(&ck, ck.len - 3, &ck, &rest);
        sj->vtbl->unget(sj, 0, &ck);
        sj->vtbl->put(sj, 1, &rest);
    }
    type = fn_803D7224((u8 *)p);
    fn_803CAEE4(&ck, p - (char *)ck.data, &ck, &rest);
    sj->vtbl->unget(sj, 0, &ck);
    sj->vtbl->put(sj, 1, &rest);
end:
    return type;
}

/* mpv_api.c's fn_803D80D8 (moves len bytes from one lane to the other), expanded here. */
static inline s32 MoveBytes(SjObj *sj, s32 lane, s32 len) {
    SjChunk ck;
    s32 other = (lane == 0) ? 1 : 0;

    sj->vtbl->get(sj, lane, len, &ck);
    sj->vtbl->unget(sj, other, &ck);
    return ck.len;
}

/* The kind of stream, found from the first sequence header the first time: 2 when the start
 * code after it is of class 0x10, else 1. */
static inline s32 StreamMode(MpvHandle *h, char *data, s32 len) {
    char *p;
    s32 type;

    if (h->mode != 0) {
        return h->mode;
    }
    p = fn_803D7038(data, len, 0x40);
    if (p == NULL) {
        return h->mode;
    }
    p += 4;
    p = fn_803D7038(p, len - (p - data), 0xFFFFFFFF);
    if (p == NULL) {
        return h->mode;
    }
    type = fn_803D7224((u8 *)p);
    if (type & 0x10) {
        h->mode = 2;
    } else if (type != 0) {
        h->mode = 1;
    }
    return h->mode;
}

/* The user-data case of fn_803D9580: hands the user data to fn_803D86FC and passes over it
 * (an inline function: its bit position and pointer are then coloured as retail has them). */
static inline void MpvUserData(MpvHandle *h, SjObj *sj, SjChunk *rest2) {
    u32 cur;
    u32 nxt;
    s32 bits;
    u32 *ptr;
    u32 top;
    u32 w0;
    u32 w1;

    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
    BS_OPEN(h->ck.data);
    fn_803D86FC(h, h->ck.data, h->ck.len);
    fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits + 7) >> 3) - h->ck.data, &h->ck, rest2);
    sj->vtbl->unget(sj, 0, &h->ck);
    sj->vtbl->put(sj, 1, rest2);
    SearchStartCode(sj);
}

/* SearchStartCode with the chunks in the caller's frame (where retail has them). */
static inline s32 SearchStartCodeIn(SjObj *sj, SjChunk *ck, SjChunk *rest) {
    char *p;
    s32 type;

    for (;;) {
        sj->vtbl->get(sj, 1, 0x7FFFFFFF, ck);
        if (ck->len < 4) {
            sj->vtbl->put(sj, 1, ck);
            type = 0;
            goto end;
        }
        p = fn_803D7038((char *)ck->data, ck->len, 0xFFFFFFFF);
        if (p != NULL) {
            break;
        }
        fn_803CAEE4(ck, ck->len - 3, ck, rest);
        sj->vtbl->unget(sj, 0, ck);
        sj->vtbl->put(sj, 1, rest);
    }
    type = fn_803D7224((u8 *)p);
    fn_803CAEE4(ck, p - (char *)ck->data, ck, rest);
    sj->vtbl->unget(sj, 0, ck);
    sj->vtbl->put(sj, 1, rest);
end:
    return type;
}

/* The loop-top search, one inline level deeper: expanded after MpvUserData, so its locals are
 * numbered below that expansion's (retail's registers in the user-data case). */
static inline s32 SearchStartCodeTop(SjObj *sj, SjChunk *ck, SjChunk *rest) {
    return SearchStartCodeIn(sj, ck, rest);
}

/* Decodes the next picture of the stream: reads the headers before it (sequence, group,
 * picture, user data) until its first slice, which the slice decoders take from there. */
s32 fn_803D9580(MpvHn hn, SjObj *sj) {
    SjChunk ck;
    SjChunk ck2;
    SjChunk rest;
    SjChunk rest2;
    SjChunk trest;
    SjChunk tck;
    char *data;
    s32 len;
    s32 type;
    s32 err;
    s32 ret;
    s32 cb;
    MpvHandle *h = (MpvHandle *)hn;
    u32 mask = 0xFFFFFFFF;

    if (fn_803D9E30(h) != 0) {
        return fn_803D7940(NULL, MPV_ERR(0x20C));
    }
    h->usrData = NULL;
    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &ck);
    sj->vtbl->put(sj, 1, &ck);
    data = (char *)ck.data;
    len = ck.len;
    if (StreamMode(h, data, len) == 2) {
        return fn_803E0CE8(h, sj);
    }
    for (;;) {
        cb = h->params[1];
        if (h->unk1320 != 0) {
            h->unk1320 = 0;
            h->unk1324++;
            h->count0++;
            if (cb == 0) {
                err = -2;
                goto done;
            }
            h->count1++;
        }
        if (cb == 0) { err = -2; } else { err = -3; }
        do {
            type = SearchStartCodeTop(sj, &tck, &trest);
            if (type == 0) {
                break;
            }
            if (type & mask) {
                err = 0;
                break;
            }
        } while (MoveBytes(sj, 1, 4) == 4);
    done:
        ret = err;
        if (err != 0) {
            return fn_803D7940(h, err);
        }
        sj->vtbl->get(sj, 1, 0x7FFFFFFF, &ck2);
        sj->vtbl->put(sj, 1, &ck2);
        if (ck2.len < 4) {
            type = 0;
        } else {
            type = fn_803D7224(ck2.data);
        }
        if (type == 0 || (type & 3)) {
            break;
        }
        if (type & 0x80) {
            ret = -2;
            break;
        }
        switch (type) {
        case 0x40:
            fn_803D8F08(h, sj);
            break;
        case 0x08:
            fn_803D8D4C(h, sj);
            break;
        case 0x04:
            fn_803D88B4(h, sj);
            break;
        case 0x10: {
            u32 cur;
            u32 nxt;
            u32 *ptr;
            s32 bits;
            u8 *d;
            u32 top;
            u32 w0;
            u32 w1;

            sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
            d = h->ck.data;
            BS_OPEN(d);
            fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits + 7) >> 3) - d, &h->ck, &rest);
            sj->vtbl->unget(sj, 0, &h->ck);
            sj->vtbl->put(sj, 1, &rest);
            SearchStartCode(sj);
            break;
        }
        case 0x20:
            MpvUserData(h, sj, &rest2);
            break;
        }
    }
    return ret;
}

/* Returns the user-data callback and its data. */
void fn_803D9CE0(MpvHandle *h, void **func, void **data) {
    if (func != NULL) {
        *func = h->usrFunc;
    }
    if (data != NULL) {
        *data = h->usrData;
    }
}

/* Sets the user-data callback. */
void fn_803D9D04(MpvHandle *h, void *func, void *obj) {
    h->usrFunc = func;
    h->usrObj = obj;
    h->usrData = NULL;
}

/* Sets callback slot idx. */
void fn_803D9D18(MpvHandle *h, s32 idx, void *func, void *obj, void *data) {
    MpvCallback *cb = &h->cb[idx];

    cb->func = func;
    cb->obj = obj;
    cb->data = data;
}

/* Fills the table of macroblock decoders. */
void fn_803D9D34(void) {
    memset(lbl_805C8E28, 0, sizeof(lbl_805C8E28));
    memset(lbl_805C8DD8, 0, sizeof(lbl_805C8DD8));
    memset(lbl_805C8DB0, 0, sizeof(lbl_805C8DB0));
    memset(lbl_805C8D88, 0, sizeof(lbl_805C8D88));
    memset(lbl_805C8D60, 0, sizeof(lbl_805C8D60));
    lbl_805C8E28[0][1] = fn_803DEC08;
    lbl_805C8E28[0][2] = fn_803DEC08;
    lbl_805C8E28[0][3] = fn_803DE58C;
    lbl_805C8DD8[0][0][1] = fn_803DF8FC;
    lbl_805C8DD8[0][0][2] = fn_803DF8FC;
    lbl_805C8DD8[0][0][3] = fn_803DF8FC;
    lbl_805C8DD8[0][0][4] = fn_803DF8FC;
    lbl_805C8DD8[1][0][1] = fn_803DF8FC;
    lbl_805C8DD8[1][0][2] = fn_803DF8FC;
    lbl_805C8DD8[1][0][3] = fn_803DF8FC;
    lbl_805C8DD8[1][0][4] = fn_803DF8FC;
    lbl_805C8DB0[0][2] = fn_803DF6CC;
    lbl_805C8DB0[0][3] = fn_803DF6CC;
    lbl_805C8D88[0][3] = fn_803DF618;
    lbl_805C8D60[0][3] = fn_803DF540;
}
