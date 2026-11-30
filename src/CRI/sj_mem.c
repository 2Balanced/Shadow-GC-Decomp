/* CRI SJ: SJMEM, the stream joint over a block of memory (0x803C8E8C..0x803C9A7C, wave 45, share c2).
 * A handle is a 0x24-byte object with an interface table (0x80568C80: three empty slots, then
 * destroy, the interface ID, reset, the chunk functions, the data count, the "enough data" test and
 * the error callback setter), the interface ID (the 16 bytes at 0x80517120 open this file's
 * .rodata), the buffer and its size, the data window (length and offset) and the error callback.
 * Channel 1 is the data; channel 0 (free space) is always empty for this kind. Every function
 * checks its handle and reports "E20040902xx : NULL pointer is specified." or "... : Specified
 * handle is invalid." through the SJ error relay; retail keeps the messages of the functions the
 * game does not link (249/250), held in place below by an unused function.
 * C, built with cflags_cri_adx. */
#include "CRI/c2.h"

typedef struct SjMem SjMem;

typedef struct {
    void *x00;
    void *x04;
    void *x08;
    void (*destroy)(SjMem *sj);
    const SjUuid *(*getUuid)(SjMem *sj);
    void (*reset)(SjMem *sj);
    void (*getChunk)(SjMem *sj, s32 ch, s32 nbyte, SjChunk *ck);
    void (*ungetChunk)(SjMem *sj, s32 ch, SjChunk *ck);
    void (*putChunk)(SjMem *sj, s32 ch, SjChunk *ck);
    s32 (*getNumData)(SjMem *sj, s32 ch);
    s32 (*isGetChunk)(SjMem *sj, s32 ch, s32 nbyte, s32 *rbyte);
    void (*entryErrFunc)(SjMem *sj, SjErrFunc func, void *obj);
} SjMemIf;

struct SjMem {
    const SjMemIf *vtbl; /* 0x00 */
    s32 used;            /* 0x04 */
    const SjUuid *uuid;  /* 0x08 */
    s32 len;             /* 0x0C: data in the window */
    s32 ofs;             /* 0x10: start of the window */
    s8 *buf;             /* 0x14 */
    s32 bufsize;         /* 0x18 */
    SjErrFunc errfn;     /* 0x1C */
    void *errobj;        /* 0x20 */
};

void fn_803C8D94(void); /* SJ: unlock */
void fn_803C8DE0(void); /* SJ: lock */
void fn_803C8E2C(void);
void fn_803C8E5C(void);
void fn_803CAF48(const char *msg); /* SJ: reports an error */

static const SjUuid lbl_80517120 = {0xDD9EEE41, 0x1679, 0x11D2, {0x93, 0x6C, 0x00, 0x60, 0x08, 0x94, 0x48, 0xBC}};

static inline void sjmem_Error(const char *code, const char *msg) {
    char buf[64];

    strcpy(buf, code);
    strcat(buf, msg);
    fn_803CAF48(buf);
}

#define SJMEM_NULL " : NULL pointer is specified."
#define SJMEM_INVALID " : Specified handle is invalid."

s32 fn_803C8E8C(SjMem *sj) {
    s32 size;

    fn_803C8DE0();
    if (sj == NULL) {
        sjmem_Error("E2004090251", SJMEM_NULL);
        size = 0;
    } else if (sj->used == 0) {
        sjmem_Error("E2004090252", SJMEM_INVALID);
        size = 0;
    } else {
        size = sj->bufsize;
    }
    fn_803C8D94();
    return size;
}

s8 *unused_sjmem_249(SjMem *sj) {
    s8 *buf;

    fn_803C8DE0();
    if (sj == NULL) {
        sjmem_Error("E2004090249", SJMEM_NULL);
        buf = NULL;
    } else if (sj->used == 0) {
        sjmem_Error("E2004090250", SJMEM_INVALID);
        buf = NULL;
    } else {
        buf = sj->buf;
    }
    fn_803C8D94();
    return buf;
}

s32 fn_803C8F38(SjMem *sj, s32 ch, s32 nbyte, s32 *rbyte) {
    s32 n;

    fn_803C8DE0();
    if (sj == NULL) {
        sjmem_Error("E2004090247", SJMEM_NULL);
        n = 0;
    } else if (sj->used == 0) {
        sjmem_Error("E2004090248", SJMEM_INVALID);
        n = 0;
    } else {
        if (ch == 0) {
            n = 0;
        } else if (ch == 1) {
            n = nbyte;
            if (sj->len < n) {
                n = sj->len;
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

void fn_803C904C(SjMem *sj, s32 ch, SjChunk *ck) {
    s32 ofs;

    fn_803C8DE0();
    if (sj == NULL) {
        sjmem_Error("E2004090245", SJMEM_NULL);
    } else if (sj->used == 0) {
        sjmem_Error("E2004090246", SJMEM_INVALID);
    } else if (ck->len > 0 && ck->data != NULL) {
        if (ch == 0) {
            if (sj->errfn != NULL) {
                sj->errfn(sj->errobj, -3);
            }
        } else if (ch == 1) {
            ofs = sj->ofs - ck->len;
            ofs = (ofs > 0) ? ofs : 0;
            sj->ofs = ofs;
            sj->len = (sj->bufsize < sj->len + ck->len) ? sj->bufsize : sj->len + ck->len;
            if (ofs != ck->data - sj->buf) {
                if (sj->errfn != NULL) {
                    sj->errfn(sj->errobj, -3);
                }
            }
        } else {
            ck->len = 0;
            ck->data = NULL;
            if (sj->errfn != NULL) {
                sj->errfn(sj->errobj, -3);
            }
        }
    }
    fn_803C8D94();
}

void fn_803C91E0(SjMem *sj, s32 ch, SjChunk *ck) {
    fn_803C8DE0();
    if (sj == NULL) {
        sjmem_Error("E2004090243", SJMEM_NULL);
    } else if (sj->used == 0) {
        sjmem_Error("E2004090244", SJMEM_INVALID);
    } else if (ck->len > 0 && ck->data != NULL && ch != 0 && ch != 1) {
        ck->len = 0;
        ck->data = NULL;
        if (sj->errfn != NULL) {
            sj->errfn(sj->errobj, -3);
        }
    }
    fn_803C8D94();
}

void fn_803C92E4(SjMem *sj, s32 ch, s32 nbyte, SjChunk *ck) {
    fn_803C8DE0();
    if (sj == NULL) {
        sjmem_Error("E2004090241", SJMEM_NULL);
    } else if (sj->used == 0) {
        sjmem_Error("E2004090242", SJMEM_INVALID);
    } else if (ch == 0) {
        ck->len = 0;
        ck->data = NULL;
    } else if (ch == 1) {
        ck->len = (sj->len < nbyte) ? sj->len : nbyte;
        ck->data = sj->buf + sj->ofs;
        sj->ofs += ck->len;
        sj->len -= ck->len;
    } else {
        ck->len = 0;
        ck->data = NULL;
        if (sj->errfn != NULL) {
            sj->errfn(sj->errobj, -3);
        }
    }
    fn_803C8D94();
}

s32 fn_803C9418(SjMem *sj, s32 ch) {
    s32 n;

    fn_803C8DE0();
    if (sj == NULL) {
        sjmem_Error("E2004090239", SJMEM_NULL);
        n = 0;
    } else if (sj->used == 0) {
        sjmem_Error("E2004090240", SJMEM_INVALID);
        n = 0;
    } else if (ch == 1) {
        n = sj->len;
    } else if (ch == 0) {
        n = 0;
    } else {
        if (sj->errfn != NULL) {
            sj->errfn(sj->errobj, -3);
        }
        n = 0;
    }
    fn_803C8D94();
    return n;
}

static inline void sjmem_Reset(SjMem *sj) {
    if (sj == NULL) {
        sjmem_Error("E2004090237", SJMEM_NULL);
    } else if (sj->used == 0) {
        sjmem_Error("E2004090238", SJMEM_INVALID);
    } else {
        sj->len = sj->bufsize;
        sj->ofs = 0;
    }
}

void fn_803C950C(SjMem *sj) {
    fn_803C8DE0();
    sjmem_Reset(sj);
    fn_803C8D94();
}

void fn_803C95B8(SjMem *sj, SjErrFunc func, void *obj) {
    fn_803C8DE0();
    if (sj == NULL) {
        sjmem_Error("E2004090235", SJMEM_NULL);
    } else if (sj->used == 0) {
        sjmem_Error("E2004090236", SJMEM_INVALID);
    } else {
        sj->errfn = func;
        sj->errobj = obj;
    }
    fn_803C8D94();
}

const SjUuid *fn_803C9674(SjMem *sj) {
    const SjUuid *uuid;

    fn_803C8DE0();
    if (sj == NULL) {
        sjmem_Error("E2004090233", SJMEM_NULL);
        uuid = NULL;
    } else if (sj->used == 0) {
        sjmem_Error("E2004090234", SJMEM_INVALID);
        uuid = NULL;
    } else {
        uuid = sj->uuid;
    }
    fn_803C8D94();
    return uuid;
}

void fn_803C9720(SjMem *sj) {
    fn_803C8DE0();
    if (sj == NULL) {
        sjmem_Error("E2004090231", SJMEM_NULL);
    } else if (sj->used == 0) {
        sjmem_Error("E2004090232", SJMEM_INVALID);
    } else {
        memset(sj, 0, sizeof(SjMem));
        sj->used = 0;
    }
    fn_803C8D94();
}

void fn_803C9A54(void *obj, s32 code);

SjMemIf lbl_80568C80 = {
    NULL,
    NULL,
    NULL,
    fn_803C9720,
    fn_803C9674,
    fn_803C950C,
    fn_803C92E4,
    fn_803C904C,
    fn_803C91E0,
    fn_803C9418,
    fn_803C8F38,
    fn_803C95B8,
};

s32 lbl_805BACC8 = 0;
SjMem lbl_805BACCC[32];

static inline s32 sjmem_FindFree(void) {
    s32 i;

    for (i = 0; i < 32; i++) {
        if (lbl_805BACCC[i].used == 0) {
            break;
        }
    }
    return i;
}

SjMem *fn_803C97D4(s8 *buf, s32 bufsize) {
    SjMem *sj;
    s32 i;

    fn_803C8DE0();
    i = sjmem_FindFree();
    if (i == 32) {
        sj = NULL;
    } else {
        sj = &lbl_805BACCC[i];
        sj->used = 1;
        sj->vtbl = &lbl_80568C80;
        sj->buf = buf;
        sj->bufsize = bufsize;
        sj->uuid = &lbl_80517120;
        sj->errfn = fn_803C9A54;
        sj->errobj = sj;
        sjmem_Reset(sj);
    }
    fn_803C8D94();
    return sj;
}

void fn_803C99A0(void) {
    fn_803C8DE0();
    if (--lbl_805BACC8 == 0) {
        memset(lbl_805BACCC, 0, sizeof(lbl_805BACCC));
    }
    fn_803C8D94();
    fn_803C8E2C();
}

void fn_803C99F4(void) {
    fn_803C8E5C();
    fn_803C8DE0();
    if (lbl_805BACC8 == 0) {
        memset(lbl_805BACCC, 0, sizeof(lbl_805BACCC));
    }
    lbl_805BACC8++;
    fn_803C8D94();
}

void fn_803C9A54(void *obj, s32 code) {
    fn_803CAF48("SJMEM Error");
}
