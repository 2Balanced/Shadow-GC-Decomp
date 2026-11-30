/* CRI SJ: SJRBF, the ring-buffer stream joint (0x803C9A7C..0x803CAC1C, wave 45, share c2).
 * Its .rodata starts with the banner "SJ/GC Ver.6.31" (0x80517288, 8-aligned after SJMEM's) and
 * the interface ID (0x805172B4), which every function addresses through the banner's base. A
 * handle (0x40 bytes, 256 of them) has two channels: 0 is the free space, 1 the data. Getting a
 * chunk takes from a channel's read position (up to the end of the buffer plus the extra area
 * behind it), ungetting gives it back, putting adds to the other channel; data put into the extra
 * area or the buffer's head is mirrored to the other copy so a chunk is always contiguous. The
 * handle also counts what went through each channel. The interface table is at 0x80568CB0.
 * The internal get, unget and put are out of line (the API wrappers lock and call them); the rest
 * expand their internals inside the lock. Messages of functions not linked (227/228) are held by
 * an unused function.
 * C, built with cflags_cri_adx. */
#include "CRI/c2.h"

typedef struct SjRbf SjRbf;

typedef struct {
    void *x00;
    void *x04;
    void *x08;
    void (*destroy)(SjRbf *sj);
    const SjUuid *(*getUuid)(SjRbf *sj);
    void (*reset)(SjRbf *sj);
    void (*getChunk)(SjRbf *sj, s32 ch, s32 nbyte, SjChunk *ck);
    void (*ungetChunk)(SjRbf *sj, s32 ch, SjChunk *ck);
    void (*putChunk)(SjRbf *sj, s32 ch, SjChunk *ck);
    s32 (*getNumData)(SjRbf *sj, s32 ch);
    s32 (*isGetChunk)(SjRbf *sj, s32 ch, s32 nbyte, s32 *rbyte);
    void (*entryErrFunc)(SjRbf *sj, SjErrFunc func, void *obj);
} SjRbfIf;

struct SjRbf {
    const SjRbfIf *vtbl; /* 0x00 */
    s32 used;            /* 0x04 */
    const SjUuid *uuid;  /* 0x08 */
    s32 ndata;           /* 0x0C: channel 1 */
    s32 nfree;           /* 0x10: channel 0 */
    s32 pos0;            /* 0x14 */
    s32 pos1;            /* 0x18 */
    s8 *buf;             /* 0x1C */
    s32 bufsize;         /* 0x20 */
    s32 xtrsize;         /* 0x24 */
    s32 cnt[2][2];       /* 0x28: per channel, taken and added */
    SjErrFunc errfn;     /* 0x38 */
    void *errobj;        /* 0x3C */
};

void fn_803C8D94(void); /* SJ: unlock */
void fn_803C8DE0(void); /* SJ: lock */
void fn_803C8E2C(void);
void fn_803C8E5C(void);
void fn_803CAF48(const char *msg); /* SJ: reports an error */

const char lbl_80517288[] = "\nSJ/GC Ver.6.31 Build:Feb 28 2005 15:48:28\n";
static const SjUuid lbl_805172B4 = {0x3B9A9E81, 0x0DBB, 0x11D2, {0xA6, 0xBF, 0x44, 0x45, 0x53, 0x54, 0x00, 0x00}};

static inline void sjrbf_Error(const char *code, const char *msg) {
    char buf[64];

    strcpy(buf, code);
    strcat(buf, msg);
    fn_803CAF48(buf);
}

#define SJRBF_NULL " : NULL pointer is specified."
#define SJRBF_INVALID " : Specified handle is invalid."
#define SJRBF_BUFSIZE " : Illegal buffer size."

s32 fn_803C9A7C(SjRbf *sj, s32 ch, s32 kind) {
    s32 n;

    fn_803C8DE0();
    if (sj == NULL) {
        sjrbf_Error("E2004090229", SJRBF_NULL);
        n = 0;
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090230", SJRBF_INVALID);
        n = 0;
    } else {
        n = sj->cnt[ch][kind];
    }
    fn_803C8D94();
    return n;
}

void unused_sjrbf_227(SjRbf *sj) {
    fn_803C8DE0();
    if (sj == NULL) {
        sjrbf_Error("E2004090227", SJRBF_NULL);
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090228", SJRBF_INVALID);
    } else {
        sj->cnt[0][0] = 0;
    }
    fn_803C8D94();
}

s32 fn_803C9B50(SjRbf *sj) {
    s32 n;

    fn_803C8DE0();
    if (sj == NULL) {
        sjrbf_Error("E2004090225", SJRBF_NULL);
        n = 0;
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090226", SJRBF_INVALID);
        n = 0;
    } else {
        n = sj->xtrsize;
    }
    fn_803C8D94();
    return n;
}

s32 fn_803C9BFC(SjRbf *sj) {
    s32 n;

    fn_803C8DE0();
    if (sj == NULL) {
        sjrbf_Error("E2004090223", SJRBF_NULL);
        n = 0;
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090224", SJRBF_INVALID);
        n = 0;
    } else {
        n = sj->bufsize;
    }
    fn_803C8D94();
    return n;
}

s8 *fn_803C9CA8(SjRbf *sj) {
    s8 *buf;

    fn_803C8DE0();
    if (sj == NULL) {
        sjrbf_Error("E2004090221", SJRBF_NULL);
        buf = NULL;
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090222", SJRBF_INVALID);
        buf = NULL;
    } else {
        buf = sj->buf;
    }
    fn_803C8D94();
    return buf;
}

s32 fn_803C9D54(SjRbf *sj, s32 ch, s32 nbyte, s32 *rbyte) {
    s32 n;
    s32 avail;

    fn_803C8DE0();
    if (sj == NULL) {
        sjrbf_Error("E2004090217", SJRBF_NULL);
        n = 0;
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090218", SJRBF_INVALID);
        n = 0;
    } else {
        if (ch == 0) {
            avail = sj->xtrsize + (sj->bufsize - sj->pos0);
            if (sj->nfree < avail) {
                avail = sj->nfree;
            }
            n = nbyte;
            if (avail < n) {
                n = avail;
            }
        } else if (ch == 1) {
            avail = sj->xtrsize + (sj->bufsize - sj->pos1);
            if (sj->ndata < avail) {
                avail = sj->ndata;
            }
            n = nbyte;
            if (avail < n) {
                n = avail;
            }
        } else {
            n = 0;
            if (sj->errfn != NULL) {
                sj->errfn(sj->errobj, -3);
            }
        }
        *rbyte = n;
        if (n != nbyte) {
            n = 0;
        } else {
            n = 1;
        }
    }
    fn_803C8D94();
    return n;
}

void fn_803C9EB8(SjRbf *sj, s32 ch, SjChunk *ck) {
    s32 pos;

    if (sj == NULL) {
        sjrbf_Error("E2004090215", SJRBF_NULL);
        return;
    }
    if (sj->used == 0) {
        sjrbf_Error("E2004090216", SJRBF_INVALID);
        return;
    }
    if (sj->bufsize == 0) {
        sjrbf_Error("E2004090220", SJRBF_BUFSIZE);
        return;
    }
    if (ck->len <= 0 || ck->data == NULL) {
        return;
    }
    {
        if (ch == 0) {
            pos = (sj->pos0 + sj->bufsize - ck->len) % sj->bufsize;
            if (pos == (ck->data - sj->buf) % sj->bufsize) {
                sj->pos0 = pos;
                sj->nfree += ck->len;
            } else if (sj->errfn != NULL) {
                sj->errfn(sj->errobj, -3);
            }
            sj->cnt[0][0] -= ck->len;
        } else if (ch == 1) {
            pos = (sj->pos1 + sj->bufsize - ck->len) % sj->bufsize;
            if (pos == (ck->data - sj->buf) % sj->bufsize) {
                sj->pos1 = pos;
                sj->ndata += ck->len;
            } else if (sj->errfn != NULL) {
                sj->errfn(sj->errobj, -3);
            }
            sj->cnt[1][0] -= ck->len;
        } else {
            ck->len = 0;
            ck->data = NULL;
            if (sj->errfn != NULL) {
                sj->errfn(sj->errobj, -3);
            }
        }
    }
}

void fn_803CA0D0(SjRbf *sj, s32 ch, SjChunk *ck) {
    fn_803C8DE0();
    fn_803C9EB8(sj, ch, ck);
    fn_803C8D94();
}

void fn_803CA128(SjRbf *sj, s32 ch, SjChunk *ck) {
    s32 ofs;
    s32 end;
    s32 n;

    if (sj == NULL) {
        sjrbf_Error("E2004090213", SJRBF_NULL);
        return;
    }
    if (sj->used == 0) {
        sjrbf_Error("E2004090214", SJRBF_INVALID);
        return;
    }
    if (ck->len <= 0 || ck->data == NULL) {
        return;
    }
    {
        if (ch == 1) {
            ofs = ck->data - sj->buf;
            if (ofs < sj->xtrsize) {
                n = sj->xtrsize - ofs;
                if (ck->len < n) {
                    n = ck->len;
                }
                memcpy(&sj->buf[sj->bufsize + ofs], ck->data, n);
            }
            end = ck->len + (ck->data - sj->buf);
            if (end > sj->bufsize) {
                n = end - sj->bufsize;
                if (ck->len < n) {
                    n = ck->len;
                }
                memcpy(sj->buf, sj->buf + (end - n), n);
            }
            sj->ndata += ck->len;
            sj->cnt[1][1] += ck->len;
        } else if (ch == 0) {
            sj->nfree += ck->len;
            sj->cnt[0][1] += ck->len;
        } else {
            ck->len = 0;
            ck->data = NULL;
            if (sj->errfn != NULL) {
                sj->errfn(sj->errobj, -3);
            }
        }
    }
}

void fn_803CA2D0(SjRbf *sj, s32 ch, SjChunk *ck) {
    fn_803C8DE0();
    fn_803CA128(sj, ch, ck);
    fn_803C8D94();
}

/* Retail calls the internal get from its wrapper, as it does the unget and the put. */
#pragma auto_inline off
void fn_803CA328(SjRbf *sj, s32 ch, s32 nbyte, SjChunk *ck) {
    if (sj == NULL) {
        sjrbf_Error("E2004090211", SJRBF_NULL);
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090212", SJRBF_INVALID);
    } else if (sj->bufsize == 0) {
        sjrbf_Error("E2004090219", SJRBF_BUFSIZE);
    } else if (ch == 0) {
        ck->len = (sj->nfree < sj->xtrsize + (sj->bufsize - sj->pos0)) ? sj->nfree
                                                                       : sj->xtrsize + (sj->bufsize - sj->pos0);
        ck->len = (ck->len < nbyte) ? ck->len : nbyte;
        ck->data = sj->buf + sj->pos0;
        sj->pos0 = (sj->pos0 + ck->len) % sj->bufsize;
        sj->nfree -= ck->len;
        sj->cnt[0][0] += ck->len;
    } else if (ch == 1) {
        ck->len = (sj->ndata < sj->xtrsize + (sj->bufsize - sj->pos1)) ? sj->ndata
                                                                       : sj->xtrsize + (sj->bufsize - sj->pos1);
        ck->len = (ck->len < nbyte) ? ck->len : nbyte;
        ck->data = sj->buf + sj->pos1;
        sj->pos1 = (sj->pos1 + ck->len) % sj->bufsize;
        sj->ndata -= ck->len;
        sj->cnt[1][0] += ck->len;
    } else {
        ck->len = 0;
        ck->data = NULL;
        if (sj->errfn != NULL) {
            sj->errfn(sj->errobj, -3);
        }
    }
}

#pragma auto_inline reset

void fn_803CA530(SjRbf *sj, s32 ch, s32 nbyte, SjChunk *ck) {
    fn_803C8DE0();
    fn_803CA328(sj, ch, nbyte, ck);
    fn_803C8D94();
}

s32 fn_803CA598(SjRbf *sj, s32 ch) {
    s32 n;

    fn_803C8DE0();
    if (sj == NULL) {
        sjrbf_Error("E2004090209", SJRBF_NULL);
        n = 0;
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090210", SJRBF_INVALID);
        n = 0;
    } else if (ch == 1) {
        n = sj->ndata;
    } else if (ch == 0) {
        n = sj->nfree;
    } else {
        if (sj->errfn != NULL) {
            sj->errfn(sj->errobj, -3);
        }
        n = 0;
    }
    fn_803C8D94();
    return n;
}

static inline void sjrbf_Reset(SjRbf *sj) {
    if (sj == NULL) {
        sjrbf_Error("E2004090207", SJRBF_NULL);
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090208", SJRBF_INVALID);
    } else {
        sj->ndata = 0;
        sj->nfree = sj->bufsize;
        sj->pos0 = 0;
        sj->pos1 = 0;
        sj->cnt[0][0] = 0;
        sj->cnt[0][1] = 0;
        sj->cnt[1][0] = 0;
        sj->cnt[1][1] = 0;
    }
}

void fn_803CA68C(SjRbf *sj) {
    fn_803C8DE0();
    sjrbf_Reset(sj);
    fn_803C8D94();
}

void fn_803CA750(SjRbf *sj, SjErrFunc func, void *obj) {
    fn_803C8DE0();
    if (sj == NULL) {
        sjrbf_Error("E2004090205", SJRBF_NULL);
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090206", SJRBF_INVALID);
    } else {
        sj->errfn = func;
        sj->errobj = obj;
    }
    fn_803C8D94();
}

const SjUuid *fn_803CA80C(SjRbf *sj) {
    const SjUuid *uuid;

    fn_803C8DE0();
    if (sj == NULL) {
        sjrbf_Error("E2004090203", SJRBF_NULL);
        uuid = NULL;
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090204", SJRBF_INVALID);
        uuid = NULL;
    } else {
        uuid = sj->uuid;
    }
    fn_803C8D94();
    return uuid;
}

void fn_803CA8B8(SjRbf *sj) {
    fn_803C8DE0();
    if (sj == NULL) {
        sjrbf_Error("E2004090201", SJRBF_NULL);
    } else if (sj->used == 0) {
        sjrbf_Error("E2004090202", SJRBF_INVALID);
    } else {
        memset(sj, 0, sizeof(SjRbf));
        sj->used = 0;
    }
    fn_803C8D94();
}

void fn_803CABF4(void *obj, s32 code);

SjRbfIf lbl_80568CB0 = {
    NULL,
    NULL,
    NULL,
    fn_803CA8B8,
    fn_803CA80C,
    fn_803CA68C,
    fn_803CA530,
    fn_803CA0D0,
    fn_803CA2D0,
    fn_803CA598,
    fn_803C9D54,
    fn_803CA750,
};

s32 lbl_805BB150 = 0;
SjRbf lbl_805BB154[256];

static inline s32 sjrbf_FindFree(void) {
    s32 i;

    for (i = 0; i < 256; i++) {
        if (lbl_805BB154[i].used == 0) {
            break;
        }
    }
    return i;
}

SjRbf *fn_803CA96C(s8 *buf, s32 bufsize, s32 xtrsize) {
    SjRbf *sj;
    s32 i;

    fn_803C8DE0();
    i = sjrbf_FindFree();
    if (i == 256) {
        sj = NULL;
    } else {
        sj = &lbl_805BB154[i];
        sj->used = 1;
        sj->vtbl = &lbl_80568CB0;
        sj->buf = buf;
        sj->bufsize = bufsize;
        sj->xtrsize = xtrsize;
        sj->uuid = &lbl_805172B4;
        sj->errfn = fn_803CABF4;
        sj->errobj = sj;
        sjrbf_Reset(sj);
    }
    fn_803C8D94();
    return sj;
}

void fn_803CAB40(void) {
    fn_803C8DE0();
    if (--lbl_805BB150 == 0) {
        memset(lbl_805BB154, 0, sizeof(lbl_805BB154));
    }
    fn_803C8D94();
    fn_803C8E2C();
}

void fn_803CAB94(void) {
    fn_803C8E5C();
    fn_803C8DE0();
    if (lbl_805BB150 == 0) {
        memset(lbl_805BB154, 0, sizeof(lbl_805BB154));
    }
    lbl_805BB150++;
    fn_803C8D94();
}

void fn_803CABF4(void *obj, s32 code) {
    fn_803CAF48("SJRBF Error");
}
