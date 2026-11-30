/* CRI MPV: the decode calls, 0x803D7A90..0x803D8570 (range c4, wave 45).
 * The handle functions that Sofdec calls to decode a picture and read the sequence's
 * parameters, each opening with the handle check (fn_803D9E30, out of line: it is defined in
 * mpv_lib.c) and reporting a failed check with its own code (0xFF03020A..0xFF03020F); and the
 * header readers they use.  Starts at fn_803D7A90 because the error setter fn_803D7940
 * (mpv_err.c) is called out of line from here on although it is expanded into the function after
 * it; where the file ends is less certain (fn_803D8570 starts the user-data parser of mpv_dec.c,
 * which has the next .rodata; nothing here has data of its own).
 * Built with cflags_cri_mpv.  Status: Matching. */
#include "CRI/c4.h"

char *fn_803D7038(char *p, s32 len, u32 mask);
u32 fn_803D7224(u8 *p);
void fn_803CAEE4(SjChunk *ck, s32 len, SjChunk *a, SjChunk *b);
void fn_803D7EC4(MpvHandle *h, SjObj *sj);
void fn_803D65DC(void *p);
void fn_803D65C8(MpvHandle *h);
void fn_804026B4(void *lock);
void fn_80402680(void *lock);
void fn_803DF9A8(void);
void fn_803D30CC(void);
s32 fn_803E0CE0(MpvHandle *h, SjObj *sj, MpvFrame *frame);
void fn_803DF9D4(MpvHandle *h);
void fn_803D590C(MpvHandle *h);
void fn_803D58EC(MpvHandle *h);
void fn_803D58E8(MpvHandle *h);
s32 fn_803D8144(MpvHandle *h, SjObj *sj);
void fn_803DF9D0(MpvHandle *h);
s32 fn_803D841C(SjObj *sj);
s32 fn_803D80D8(SjObj *sj, s32 lane, s32 len);

/* Skips to the next picture: passes over start codes until a picture, sequence or group
 * header (class 0xCC) is next; 0xFF030305 when the stream ends first. */
s32 fn_803D7A90(MpvHn hn, SjObj *sj) {
    MpvHandle *h = (MpvHandle *)hn;
    s32 err;
    s32 type;

    if (fn_803D9E30(h) != 0) {
        return fn_803D7940(NULL, MPV_ERR(0x20A));
    }
    err = MPV_ERR(0x305);
    do {
        type = fn_803D841C(sj);
        if (type == 0) {
            break;
        }
        if (type & 0xCC) {
            err = 0;
            break;
        }
    } while (fn_803D80D8(sj, 1, 4) == 4);
    return fn_803D7940(h, err);
}

/* Decodes a picture from the stream into the frame described by frame. */
s32 fn_803D7B38(MpvHn hn, SjObj *sj, MpvFrame *frame) {
    MpvHandle *h = (MpvHandle *)hn;
    s32 count0;
    s32 count1;
    s32 ret;
    u32 lock[8];

    if (fn_803D9E30(h) != 0) {
        return fn_803D7940(NULL, MPV_ERR(0x209));
    }
    fn_804026B4(lock);
    fn_803DF9A8();
    fn_803D30CC();
    if (h->mode == 2) {
        return fn_803E0CE0(h, sj, frame);
    }
    count0 = h->count0;
    count1 = h->count1;
    h->frame = *frame;
    fn_803DF9D4(h);
    fn_803D590C(h);
    fn_803D58EC(h);
    fn_803D58E8(h);
    ret = fn_803D8144(h, sj);
    fn_803DF9D0(h);
    *frame->info = h->picInfo;
    frame->used0 = h->count0 - count0;
    frame->used1 = h->count1 - count1;
    fn_80402680(lock);
    return ret;
}

/* Called when the library is initialised; nothing to do. */
void fn_803D7CA8(void) {
}

s32 fn_803D7CAC(MpvHn hn, s32 *a, s32 *b) {
    MpvHandle *h = (MpvHandle *)hn;

    if (fn_803D9E30(h) != 0) {
        return fn_803D7940(NULL, MPV_ERR(0x20E));
    }
    *a = h->unk2B4;
    *b = h->unk2B8;
    return 0;
}

/* Returns the VBV buffer size in bytes, a rate value, and the time to fill the buffer
 * (-1 for a variable bit rate). */
s32 fn_803D7D20(MpvHn hn, s32 *vbv, s32 *rate, s32 *delay) {
    MpvHandle *h = (MpvHandle *)hn;

    if (fn_803D9E30(h) != 0) {
        return fn_803D7940(NULL, MPV_ERR(0x20F));
    }
    *vbv = h->vbvSize << 11;
    *rate = h->unk2BC;
    if (h->bitRate == 0x3FFFF) {
        *delay = -1;
    } else {
        *delay = h->unk2BC * h->bitRate / 1800;
    }
    return 0;
}

/* Returns the bit rate (in units of 400 bit/s). */
s32 fn_803D7DE8(MpvHn hn, s32 *rate) {
    MpvHandle *h = (MpvHandle *)hn;

    if (fn_803D9E30(h) != 0) {
        return fn_803D7940(NULL, MPV_ERR(0x20D));
    }
    *rate = h->bitRate;
    return 0;
}

/* Copies out the picture information. */
s32 fn_803D7E48(MpvHn hn, MpvPicInfo *info) {
    MpvHandle *h = (MpvHandle *)hn;

    if (fn_803D9E30(h) != 0) {
        return fn_803D7940(NULL, MPV_ERR(0x20C));
    }
    *info = h->picInfo;
    return 0;
}

/* Reads a slice header: the slice's row (from the start code), the quantiser scale and any
 * extra information bytes, then hands the rest of the slice to the slice decoder.  The bit reader
 * keeps 32 bits left-aligned in cur, the next word in nxt and the number of bits of cur already
 * used in bits; ptr is two words past the stream position. */
void fn_803D7EC4(MpvHandle *h, SjObj *sj) {
    u32 cur;
    u32 nxt;
    s32 bits;
    u32 *ptr;
    u32 top;
    u32 w0;
    u32 w1;
    s32 row;
    SjChunk rest;

    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
    ptr = (u32 *)((u32)h->ck.data & ~3);
    bits = ((u32)h->ck.data - (u32)ptr) << 3;
    w0 = ptr[0];
    w1 = ptr[1];
    w0 <<= bits;
    if (bits != 0) {
        cur = w1 << bits;
        top = w0 | (w1 >> (32 - bits));
    } else {
        top = w0;
        cur = w1;
    }
    nxt = ptr[2];
    ptr += 3;
    row = (top & 0xFF) - 1;
    h->mbNext = row * h->picInfo.mbWidth - 1;
    h->mbRow = row;
    h->mbCol = -1;
    if (bits >= 27) {
        bits -= 27;
        if (bits != 0) {
            cur |= nxt >> (5 - bits);
            h->quantScale = cur >> 27;
            cur = nxt << bits;
        } else {
            h->quantScale = cur >> 27;
            cur = nxt;
        }
        nxt = *ptr++;
    } else {
        h->quantScale = cur >> 27;
        cur <<= 5;
        bits += 5;
    }
    fn_803D65DC(h->unk2F0);
    fn_803D65DC(h->unk314);
    fn_803D65C8(h);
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
            return;
        }
    }
    h->bitPos = bits & 7;
    fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits - h->bitPos + 7) >> 3) - h->ck.data, &h->ck, &rest);
    sj->vtbl->unget(sj, 0, &h->ck);
    sj->vtbl->put(sj, 1, &rest);
    h->sliceFunc(h, sj);
}

/* Moves len bytes of the stream from one lane to the other; returns the length moved. */
s32 fn_803D80D8(SjObj *sj, s32 lane, s32 len) {
    SjChunk ck;
    s32 other = (lane == 0) ? 1 : 0;

    sj->vtbl->get(sj, lane, len, &ck);
    sj->vtbl->unget(sj, other, &ck);
    return ck.len;
}

/* The start-code search behind fn_803D841C, expanded into fn_803D8144 as well. */
static s32 SearchStartCode(SjObj *sj) {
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

/* Decodes the slices of a picture (fn_803D7EC4 each) until its last macroblock or the next
 * picture's start code.  The start-code search and fn_803D80D8 are expanded here; the class mask
 * of the skip loop is a variable (all classes), which keeps the masking test retail has. */
s32 fn_803D8144(MpvHandle *h, SjObj *sj) {
    s32 err;
    s32 cb;
    u32 mask = 0xFFFFFFFF;
    s32 type;
    SjChunk ck;

    h->unk1344 = h->params[7];
    h->unk13A0 = 0;
    do {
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
            type = SearchStartCode(sj);
            if (type == 0) {
                break;
            }
            if (type & mask) {
                err = 0;
                break;
            }
        } while (fn_803D80D8(sj, 1, 4) == 4);
    done:
        if (err != 0) {
            return fn_803D7940(h, err);
        }
        sj->vtbl->get(sj, 1, 0x7FFFFFFF, &ck);
        sj->vtbl->put(sj, 1, &ck);
        if (ck.len < 4) {
            break;
        }
        if ((fn_803D7224(ck.data) & 1) == 0) {
            break;
        }
        fn_803D7EC4(h, sj);
    } while (h->mbNext < h->mbCount);
    if (h->mbNext != h->mbCount) {
        h->count0++;
    }
    if (h->unk13A0 != 0) {
        h->count0 += h->unk13A0;
    }
    return 0;
}

/* Passes over the stream up to the next start code and returns its class (fn_803D7224), or 0
 * when fewer than four bytes are left.  The bytes before the start code move to lane 0.  The
 * same code as SearchStartCode, written out: a call of the inline function costs an instruction. */
s32 fn_803D841C(SjObj *sj) {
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
