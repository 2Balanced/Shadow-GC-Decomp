/* CRI ADX: the ADX encoder's block and header writer, 0x803BE194-0x803BF880 (rodata
 * 0x80515090-0x805150A8: its own "(c)CRI" and two double constants; data 0x80568C40-0x80568C48, the
 * second a pointer to that copyright string). Header writing (with the length from adx_dcd.c's
 * fn_803BC298), the end-of-stream writer, the block loop, the scrambled block writer, the ADPCM
 * quantizer and predictor, and the joint writer fn_803BF650. The output helpers are expanded.
 * Matching (7/7, linked in wave 57). fn_803BF188 runs the block through the
 * predictor twice with the expanded helpers adxenc_SetHist, adxenc_Predict, adxenc_GetErr and
 * adxenc_Decode: first open-loop to find the block's scale ((maxerr - 1) / 7 + 1, kept in
 * 1..lbl_80568C40) and the reciprocal 32767.0 / maxerr, then from the decoder's state, quantizing
 * each error to 4 bits and decoding it into the second predictor. Note for a flip: fn_803BED14 is
 * defined after fn_803BEF54 here, which is the reverse of retail's order.
 * Wave 52 (C3): fn_803BED14 now comes before fn_803BEF54 as in retail (no code change) and the
 * output/predictor helpers are `static inline` (plain statics were also emitted out of line);
 * function order and sizes now follow retail's. fn_803BE848: schedtrace shows the first put16
 * block scheduled once (LHA and LWZ tie, source order puts the LHA first) while the second is
 * rescheduled after allocation (its LHA becomes an extsh of pad); casts, masks and a pointer
 * local for the store left it at 4 rows.
 * Wave 54 (C3): fn_803BE848 matches with put16's destination in a pointer local kept by
 * '#pragma opt_propagation off' around fn_803BE848 (the lwz of ck.data then reaches the scheduler
 * ahead of the lha). fn_803BEF54 matches: the output byte is indexed (k from -1, out[++k] = 0,
 * out[k] |= ...), so the base keeps its own +680 and the strength-reduced pointer subtracts 1 as
 * retail does; the locals are declared err, qerr, dec, i, nib, per, out, pred (colsim: nib
 * between per and i, the out address formed before the predictor's); and nib is stepped as its own
 * statement after the store (nib++ inside the expression put the addi last). fn_803BF188: the
 * loop's pointer copy (mr r4,r9) is placed between the constant's addi and lfd in the first
 * scheduling pass because the load unit is busy that cycle (schedtrace), so the addi cannot be
 * folded; dec in place of pred->next removes that load and gives the fold but drops retail's
 * reload (5 rows); loop shapes, spellings of the conversion and the single pragmas do not move it.
 * fn_803BEA78: pred/next read once into locals and &enc->sji as a local give retail's
 * instruction count but colsim still wants n after the inline's locals and the last loop's i
 * among the late values (probes/CRI_adx_encd_w54C3*.py).
 * Wave 56 (C3): fn_803BEA78 matches (52 -> 0 rows). The reader keeps &enc->sji in a local of its
 * own (`sji = enc->sji;`, the inline taking only enc): GC/2.7 then hoists enc + 4 into a saved
 * register and walks both input loops from it, as retail does (passed as an argument it is folded
 * into the loads' displacement; a parameter the inline writes keeps it too, but numbered too low).
 * The padding loop and the per-channel encode are inlines of their own (adxenc_Pad, adxenc_EncCh),
 * and the history copy goes through adxenc_GetHist with both values as arguments, which loads
 * next->f0a and next->f08 before both stores. The free-space test is written in two steps
 * (`i = space / 18; n = i / enc->nch; if (n <= 0) break;`): n and the channel counter are then
 * later webs of their variables, numbered above the reader's loop counter, which colsim asked for
 * (n r20, the counter r25). The buffer pointers are stored ahead of the clamp. fn_803BF188: the
 * preheader of the second loop is scheduled LHA, LIS, LWZ, ADDI, LHA, MR, LFD (schedtrace: the MR
 * wins cycle 2 on opcode class while the load unit is busy), so the pointer copy takes the
 * constant's base register and the addi cannot be folded; statement orders, while/for shapes and
 * the optimizer, scheduling and optimization_level pragmas do not move it
 * (probes/CRI_adx_encd_w56C3*.py).
 * Wave 57 (C3): fn_803BF188 matches. The second pass walks its own sample pointer p (`p = src;`
 * before the loop): the copy is one more MR in the preheader, ahead of the walker's in input order,
 * so it takes cycle 2 and the lfd (height 2) wins cycle 3 from the walker's MR; the allocator then
 * gives the addi its base's register (folded into the lfd) and coalesces p with src, deleting the
 * copy, and the block is rescheduled after allocation into retail's order
 * (probes/CRI_adx_encd_w57C3.py). */
#include "CRI/c1.h"

extern u32 strlen(const char *s);
extern void *memcpy(void *dst, const void *src, u32 n);
extern void *memset(void *dst, int val, u32 n);

s32 lbl_80568C40 = 0x1000;
char *lbl_80568C44 = "(c)CRI";

s32 fn_803BF650(void *data, s32 size, s32 count, SJ sj);
s32 fn_803BF188(AdxEncObj *enc, s32 ch);
void fn_803BEF54(AdxEncObj *enc, s32 ch);
s32 fn_803BED14(AdxEncObj *enc);

s32 fn_803BE194(AdxEncObj *enc, SJ sjo) {
    s32 end;
    SjChunk ck;
    u32 d;
    u16 magic;
    u16 w;
    u16 ofs;
    u8 b;
    s32 cplen;
    s32 space;
    s32 pos;
    s32 i;

    cplen = strlen(lbl_80568C44);
    sjo->vtbl->f18(sjo, 0, 0x7FFFFFFF, &ck);
    space = ck.len;
    sjo->vtbl->f1c(sjo, 0, &ck);
    if (space < enc->f48 + 4) {
        return 0;
    }
    magic = 0x8000;
    if (fn_803BF650(&magic, 2, 1, sjo) != 1) {
        goto err;
    }
    ofs = enc->f48;
    if (fn_803BF650(&ofs, 2, 1, sjo) != 1) {
        goto err;
    }
    b = enc->f4c;
    if (fn_803BF650(&b, 1, 1, sjo) != 1) {
        goto err;
    }
    b = enc->f50;
    if (fn_803BF650(&b, 1, 1, sjo) != 1) {
        goto err;
    }
    b = enc->f54;
    if (fn_803BF650(&b, 1, 1, sjo) != 1) {
        goto err;
    }
    b = enc->nch;
    if (fn_803BF650(&b, 1, 1, sjo) != 1) {
        goto err;
    }
    d = enc->sfreq;
    if (fn_803BF650(&d, 4, 1, sjo) != 1) {
        goto err;
    }
    d = enc->f60;
    if (fn_803BF650(&d, 4, 1, sjo) != 1) {
        goto err;
    }
    w = enc->cutoff;
    if (fn_803BF650(&w, 2, 1, sjo) != 1) {
        goto err;
    }
    b = 4;
    if (fn_803BF650(&b, 1, 1, sjo) != 1) {
        goto err;
    }
    if (enc->key == 0) {
        b = 0;
    } else {
        b = 8;
    }
    if (fn_803BF650(&b, 1, 1, sjo) != 1) {
        goto err;
    }
    d = 0;
    if (fn_803BF650(&d, 4, 1, sjo) != 1) {
        goto err;
    }
    w = enc->f2c8[0];
    if (fn_803BF650(&w, 2, 1, sjo) != 1) {
        goto err;
    }
    w = enc->f2cc[0];
    if (fn_803BF650(&w, 2, 1, sjo) != 1) {
        goto err;
    }
    w = enc->f2c8[1];
    if (fn_803BF650(&w, 2, 1, sjo) != 1) {
        goto err;
    }
    w = enc->f2cc[1];
    if (fn_803BF650(&w, 2, 1, sjo) != 1) {
        goto err;
    }
    pos = 0x1C;
    if (enc->f6c > 0) {
        w = enc->blkbytes;
        if (fn_803BF650(&w, 2, 1, sjo) != 1) {
            goto err;
        }
        w = enc->f6c;
        if (fn_803BF650(&w, 2, 1, sjo) != 1) {
            goto err;
        }
        pos += 4;
        for (i = 0; i < enc->f6c; i++) {
            w = i;
            if (fn_803BF650(&w, 2, 1, sjo) != 1) {
                goto err;
            }
            w = 1;
            if (fn_803BF650(&w, 2, 1, sjo) != 1) {
                goto err;
            }
            d = enc->f70;
            if (fn_803BF650(&d, 4, 1, sjo) != 1) {
                goto err;
            }
            d = enc->f74;
            if (fn_803BF650(&d, 4, 1, sjo) != 1) {
                goto err;
            }
            d = enc->f78;
            if (fn_803BF650(&d, 4, 1, sjo) != 1) {
                goto err;
            }
            d = enc->f7c;
            if (fn_803BF650(&d, 4, 1, sjo) != 1) {
                goto err;
            }
            pos += 0x14;
        }
    }
    if (enc->ainf == 1) {
        if (enc->f6c == 0) {
            d = 0;
            if (fn_803BF650(&d, 4, 1, sjo) != 1) {
                goto err;
            }
            pos += 4;
        }
        d = 0x41494E46;
        if (fn_803BF650(&d, 4, 1, sjo) != 1) {
            goto err;
        }
        d = 0x18;
        if (fn_803BF650(&d, 4, 1, sjo) != 1) {
            goto err;
        }
        if (fn_803BF650(enc->dataid, 1, sizeof(enc->dataid), sjo) != sizeof(enc->dataid)) {
            goto err;
        }
        w = enc->defvol;
        if (fn_803BF650(&w, 2, 1, sjo) != 1) {
            goto err;
        }
        w = 0;
        if (fn_803BF650(&w, 2, 1, sjo) != 1) {
            goto err;
        }
        w = enc->defpan[0];
        if (fn_803BF650(&w, 2, 1, sjo) != 1) {
            goto err;
        }
        w = enc->defpan[1];
        if (fn_803BF650(&w, 2, 1, sjo) != 1) {
            goto err;
        }
        pos += 0x20;
    }
    if (enc->cinf == 1) {
        if (enc->f6c == 0) {
            d = 0;
            if (fn_803BF650(&d, 4, 1, sjo) != 1) {
                goto err;
            }
            pos += 4;
        }
        d = 0x43494E46;
        if (fn_803BF650(&d, 4, 1, sjo) != 1) {
            goto err;
        }
        d = enc->cinflen;
        if (fn_803BF650(&d, 4, 1, sjo) != 1) {
            goto err;
        }
        pos += 8;
        if (enc->cinflen != 0 && enc->cinfdata != NULL) {
            if (enc->cinflen != fn_803BF650(enc->cinfdata, 1, enc->cinflen, sjo)) {
                goto err;
            }
            pos += enc->cinflen;
        }
    }
    b = 0;
    end = enc->f48 - cplen;
    while (pos < end) {
        if (fn_803BF650(&b, 1, 1, sjo) != 1) {
            goto err;
        }
        pos++;
    }
    if (cplen != fn_803BF650(lbl_80568C44, 1, cplen, sjo)) {
        goto err;
    }
    pos += cplen;
    return pos + 4;
err:
    return 0;
}

/* Copies n bytes into the output joint when there is room for them. */
static inline void adxenc_put(SJ sj, void *src, s32 n) {
    SjChunk ck;

    sj->vtbl->f18(sj, 0, n, &ck);
    if (ck.len < n) {
        sj->vtbl->f1c(sj, 0, &ck);
    } else {
        memcpy(ck.data, src, n);
        sj->vtbl->f20(sj, 1, &ck);
    }
}

/* Stores one 16-bit word into the output joint when there is room for it. */
static inline void adxenc_put16(SJ sj, void *v) {
    SjChunk ck;

    sj->vtbl->f18(sj, 0, 2, &ck);
    if (ck.len < 2) {
        sj->vtbl->f1c(sj, 0, &ck);
    } else {
        s16 *d = (s16 *)ck.data;
        *d = *(s16 *)v;
        sj->vtbl->f20(sj, 1, &ck);
    }
}

#pragma opt_propagation off
s32 fn_803BE848(AdxEncObj *enc) {
    u8 b;
    s32 i;
    s32 pad;
    s32 n;
    u16 w;
    SJ sjo = enc->sjo;
    s32 pos;

    pos = enc->f2c;
    if (enc->f6c <= 0) {
        n = enc->f50;
    } else {
        n = (pos + enc->f50 + 0x7FF) / 0x800 * 0x800 - pos;
    }
    pad = n - 4;
    if (sjo->vtbl->f24(sjo, 0) < n) {
        return 0;
    }
    w = 0x8001;
    adxenc_put16(sjo, &w);
    w = pad;
    adxenc_put16(sjo, &w);
    b = 0;
    for (i = 0; i < pad; i++) {
        adxenc_put(sjo, &b, 1);
    }
    return n;
}
#pragma opt_propagation reset

/* Reads n samples of every channel into the block buffers; 0 if a channel has fewer. */
static inline s32 adxenc_read(AdxEncObj *enc, s16 **buf, s32 n) {
    SJ *sji;
    SjChunk ck;
    s32 m = 0;
    s32 i;

    sji = enc->sji;
    for (i = 0; i < enc->nch; i++) {
        m = (u32)sji[i]->vtbl->f24(sji[i], 1) / 2;
        if (m < n) {
            return 0;
        }
    }
    for (i = 0; i < enc->nch; i++) {
        for (m = 0; m < n;) {
            sji[i]->vtbl->f18(sji[i], 1, n * 2, &ck);
            memcpy(buf[i] + m, ck.data, ck.len);
            m += (s16)((u32)ck.len / 2);
            sji[i]->vtbl->f20(sji[i], 0, &ck);
        }
    }
    return m;
}

/* Copies a predictor's two previous samples out (both read before either is stored). */
static inline void adxenc_GetHist(s16 *h1, s16 *h2, s16 a, s16 b) {
    *h1 = a;
    *h2 = b;
}

/* Predicts and packs one channel's block and keeps its scale, reciprocal and history. */
static inline void adxenc_EncCh(AdxEncObj *enc, s32 ch) {
    AdxEncPred *pred;
    AdxEncPred *next;

    fn_803BF188(enc, ch);
    pred = enc->pred[ch];
    next = pred->next;
    enc->f290[ch] = pred->scale;
    enc->f298[ch] = pred->rscale;
    adxenc_GetHist(&enc->f88[ch], &enc->f8c[ch], next->f08, next->f0a);
    fn_803BEF54(enc, ch);
}

/* Clears the rest of each channel's block buffer when fewer than a block's samples were read. */
static inline void adxenc_Pad(AdxEncObj *enc, s16 **buf, s32 n) {
    s32 i;

    if (n < enc->f44) {
        for (i = 0; i < enc->nch; i++) {
            if (buf[i] != NULL) {
                memset(buf[i] + n, 0, (enc->f44 - n) * 2);
            }
        }
    }
}

s32 fn_803BEA78(AdxEncObj *enc) {
    s32 total = 0;
    SJ sjo = enc->sjo;
    s16 *buf[2];
    s32 n;
    s32 i;

    do {
        i = sjo->vtbl->f24(sjo, 0) / 18;
        n = i / enc->nch;
        if (n <= 0) {
            break;
        }
        n = enc->f3c - enc->f30;
        buf[0] = enc->f90[0];
        buf[1] = enc->f90[1];
        if (enc->f44 < n) {
            n = enc->f44;
        }
        if (adxenc_read(enc, buf, n) == 0) {
            n = 0;
        } else {
            adxenc_Pad(enc, buf, n);
            enc->f30 += enc->f44;
            for (i = 0; i < enc->nch; i++) {
                adxenc_EncCh(enc, i);
            }
            n = enc->f44;
        }
        if (n == 0) {
            break;
        }
        total += fn_803BED14(enc);
    } while (enc->f30 < enc->f3c);
    return total;
}

#define ADXENC_CLAMP(v, lo, hi) ((((v) < (lo)) ? (lo) : (v)) > (hi) ? (hi) : (((v) < (lo)) ? (lo) : (v)))

/* The prediction error of sample i, 0 without a predictor. */
static inline s16 adxenc_GetErr(AdxEncPred *pred, s32 i) {
    if (pred == NULL) {
        return 0;
    }
    return pred->err[i];
}

#define ADXENC_ABS(v) (((v) < 0) ? -(v) : (v))
#define ADXENC_CLAMP4(v) (((((v) < -8) ? -8 : (v)) < 7) ? (((v) < -8) ? -8 : (v)) : 7)

/* Quantizes one channel's block to 4-bit codes and packs them into its output block. */
s32 fn_803BED14(AdxEncObj *enc) {
    s32 i;
    s32 n;
    SJ sjo = enc->sjo;
    s32 t;
    s16 x;
    u8 b;

    for (i = 0, n = 0; i < enc->nch; i++) {
        t = (s16)(enc->f290[i] - 1) ^ enc->key;
        enc->key = enc->keyadd + enc->key * enc->keymul;
        enc->key &= 0x7FFF;
        if (((s32 *)enc->f2a8[i])[0] == 0 && ((s32 *)enc->f2a8[i])[1] == 0 && ((s32 *)enc->f2a8[i])[2] == 0 &&
            ((s32 *)enc->f2a8[i])[3] == 0) {
            t = 0;
        }
        x = t;
        b = x >> 8;
        adxenc_put(sjo, &b, 1);
        b = x;
        adxenc_put(sjo, &b, 1);
        adxenc_put(sjo, enc->f2a8[i], 0x10);
        n += 0x12;
    }
    return n;
}

void fn_803BEF54(AdxEncObj *enc, s32 ch) {
    s16 *err = enc->f110[ch];
    s16 *qerr = enc->f190[ch];
    s16 *dec = enc->f210[ch];
    s32 i;
    s32 nib = 0;
    s32 per = 8 / enc->f54;
    u8 *out = enc->f2a8[ch]; /* the block's output bytes, indexed by k */
    AdxEncPred *pred = enc->pred[ch];
    s32 v;
    s32 q;
    s32 code;
    s32 k = -1; /* the output byte being filled */

    for (i = 0; i < enc->f44; i++) {
        err[i] = adxenc_GetErr(pred, i);
        v = pred->rscale * err[i];
        q = ADXENC_CLAMP(v, -0x8000, 0x7FFF);
        qerr[i] = q;
        if (qerr[i] < 0) {
            code = (q - 2340) / 4681;
        } else {
            code = (q + 2340) / 4681;
        }
        code = ADXENC_CLAMP4(code);
        v = pred->rscale * (code * pred->scale);
        dec[i] = ADXENC_CLAMP(v, -0x8000, 0x7FFF);
        if (i % per == 0) {
            nib = 1;
            out[++k] = 0;
        }
        out[k] |= (s8)((u8)(code << (8 - enc->f54)) >> (8 - enc->f54) << (enc->f54 * (per - nib)));
        nib++;
    }
}

/* Sets a predictor's two previous samples. */
static inline void adxenc_SetHist(AdxEncPred *pred, s16 h1, s16 h2) {
    pred->f08 = h1;
    pred->f0a = h2;
}

/* Runs one sample through a predictor: the error against the prediction from the two previous
 * samples is stored (clamped to 16 bits) and its largest magnitude kept; the first sample of a
 * block clears the errors. */
static inline void adxenc_Predict(AdxEncPred *pred, s32 i, s16 s) {
    s32 j;
    s32 v;
    s16 e;

    if (i == 0) {
        for (j = 0; j < pred->n; j++) {
            pred->err[j] = 0;
        }
        pred->maxerr = 0;
    }
    if (pred != NULL) {
        v = s - ((pred->k1 * pred->f08) >> 12) - ((pred->k2 * pred->f0a) >> 12);
        e = ADXENC_CLAMP(v, -0x8000, 0x7FFF);
        pred->err[i] = e;
        if (ADXENC_ABS(e) > pred->maxerr) {
            pred->maxerr = ADXENC_ABS(e);
        }
        pred->f0a = pred->f08;
        pred->f08 = s;
    }
}

/* Feeds a decoded sample to the decoder-side predictor. */
static inline void adxenc_Decode(AdxEncPred *pred, s16 d) {
    s32 v;

    if (pred != NULL) {
        v = d + ((pred->k1 * pred->f08 + pred->k2 * pred->f0a) >> 12);
        v = (((v > -0x8000) ? v : -0x8000) < 0x7FFF) ? ((v > -0x8000) ? v : -0x8000) : 0x7FFF;
        pred->f0a = pred->f08;
        pred->f08 = v;
    }
}

/* Predicts one channel's block twice: once open-loop to find the block's scale, then again from
 * the decoder's state, quantizing each error and decoding it as the player will. */
s32 fn_803BF188(AdxEncObj *enc, s32 ch) {
    s16 *src = enc->f90[ch];
    s32 i;
    AdxEncPred *pred = enc->pred[ch];
    AdxEncPred *dec = pred->next;
    s32 sc;
    s32 v;
    s16 q;
    s16 d;
    s16 s;
    s32 code;
    s16 *p; /* the second pass's sample pointer */

    adxenc_SetHist(pred, enc->f88[ch], enc->f8c[ch]);
    for (i = 0; i < enc->f44; i++) {
        adxenc_Predict(pred, i, src[i]);
    }
    sc = (pred->maxerr - 1) / 7 + 1;
    pred->scale = ((((sc < lbl_80568C40) ? sc : lbl_80568C40) > 1) ? ((sc < lbl_80568C40) ? sc : lbl_80568C40) : 1);
    if (pred->maxerr == 0) {
        pred->rscale = 32767.0;
    } else {
        pred->rscale = 32767.0 / pred->maxerr;
    }
    adxenc_SetHist(pred->next, enc->f88[ch], enc->f8c[ch]);
    p = src;
    for (i = 0; i < enc->f44; i++) {
        s = *p;
        adxenc_SetHist(pred, dec->f08, dec->f0a);
        adxenc_Predict(pred, i, s);
        q = adxenc_GetErr(pred, i);
        v = q * pred->rscale;
        q = ADXENC_CLAMP(v, -0x8000, 0x7FFF);
        if (q < 0) {
            code = (q - 2340) / 4681;
        } else {
            code = (q + 2340) / 4681;
        }
        code = ADXENC_CLAMP4(code);
        pred->code[i] = code;
        v = code * pred->scale;
        d = ADXENC_CLAMP(v, -0x8000, 0x7FFF);
        adxenc_Decode(pred->next, d);
        p++;
    }
    return 0;
}

s32 fn_803BF650(void *data, s32 size, s32 count, SJ sj) {
    SjChunk ck;
    s32 i;

    sj->vtbl->f18(sj, 0, size * count, &ck);
    if (ck.len < size * count) {
        sj->vtbl->f1c(sj, 0, &ck);
        return 0;
    }
    if (size == 4) {
        u32 *src4 = (u32 *)data;
        u32 *dst4 = (u32 *)ck.data;
        for (i = 0; i < count; i++) {
            *dst4++ = *src4++;
        }
    } else if (size == 2) {
        s16 *src2 = (s16 *)data;
        s16 *dst2 = (s16 *)ck.data;
        for (i = 0; i < count; i++) {
            *dst2++ = *src2++;
        }
    } else if (size == 1) {
        memcpy(ck.data, data, (u16)count);
    } else {
        for (;;) {
        }
    }
    sj->vtbl->f20(sj, 1, &ck);
    return count;
}
