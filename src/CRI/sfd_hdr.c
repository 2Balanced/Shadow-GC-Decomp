/* CRI Sofdec SFD: the handle's queues and the stream header (SFH) parser.
 *
 * 0x803F05D0-0x803F0FB4 (no data). Two queues of 32 entries in the handle (+0xD30), transfer
 * state tests, a library call (0xFF000161 reports a bad handle), the header info readers, the
 * header parser (each field read through the SFH getters, -1 where a getter fails) and its entry.
 * The file has no data, so its start (after CRI/sfd_sj.c, whose init/finish end at 0x803F05D0)
 * rests on what the functions do; it ends where CRI/sfd_sfh.c's callers of the parse entry
 * begin (they would expand it if they were in this file).
 *
 * Wave 46 (agent c5): fn_803F08F0 matches with an info pointer, a sub pointer taken from it and the
 * inline reader.
 * Wave 47 (agent c8): fn_803F094C matches, Matching. The allocator trace showed the second id
 * counter at 30 neighbours (12 physical, the two parameters, nine '?:' results and the six values
 * of the 'valid' test), so it was set aside and coloured first. Every getter result now goes
 * through one local 't' under '#pragma opt_lifetimes off' (which keeps 't' one node instead of a
 * web per assignment): the counters drop to 15-22 neighbours, are pushed first and take r29 after
 * the info pointer (r31) and the SFH handle (r30), as retail has them.
 */
#include <CRI/c6.h>

typedef struct SfdHdrSub {
    s32 x00;            /* info +0x5C */
    s32 x04;
    s32 x08;
    s32 x0c;
    s32 x10;
    s32 valid;          /* info +0x70 */
    s32 val;            /* info +0x74 */
} SfdHdrSub;

typedef struct SfdHdrInfo {
    s32 valid;          /* 0x00 */
    s32 major;          /* 0x04 */
    s32 minor;          /* 0x08 */
    s32 x0c;
    s32 x10;
    s32 x14;
    s32 x18;
    s32 x1c;
    s32 x20;
    s32 x24;
    s32 x28;
    s32 x2c;
    s32 x30;
    s32 x34;
    s32 x38;
    s32 x3c;
    s32 x40;
    s32 x44;
    s32 x48;
    s32 x4c;
    s32 x50;
    s32 x54;
    s32 x58;
    SfdHdrSub sub;      /* 0x5C */
    s32 x78;
    s32 x7c;
    s32 x80;
    s32 x84;
    s32 x88;
    s32 x8c;
    s32 size;           /* 0x90 */
    u8 data[0x800];     /* 0x94 */
} SfdHdrInfo;

typedef struct SfdHdrQue {
    u8 pad0[0x164];
    s32 total;          /* 0x164 */
    s32 hidx;           /* 0x168 */
    s32 hist[32];       /* 0x16C */
    s32 x1ec;           /* 0x1EC */
    s32 x1f0;
    s32 wr;             /* 0x1F4 */
    s32 rd;             /* 0x1F8 */
    s32 ent[32];        /* 0x1FC */
} SfdHdrQue;

typedef struct SfdHdrFrm {
    u8 pad0[0x0C];
    SfdHdrInfo info;    /* 0x0C */
} SfdHdrFrm;

typedef struct SfdHdrHn {
    u8 pad0[0x78];
    SfdHdrInfo info;    /* 0x78 */
    u8 pad1[0x930 - 0x90C];
    s32 x930;
    s32 x934;
    s32 x938;
    u8 pad2[0xD30 - 0x93C];
    SfdHdrQue que;      /* 0xD30 */
    u8 pad3[0x3550 - 0xFAC];
    SfdHdrFrm *frm;     /* 0x3550 */
} SfdHdrHn;

typedef void (*SfdHdrFn)(void *obj, void *buf, s32 len);

void fn_803F1338(void *lock);
void fn_803F1358(void *lock);
s32 fn_803F1378(void *hn);
s32 fn_803FC0D8(void *hn, s32 id);
void fn_803FC178(void *hn, s32 id, s32 val);
s32 fn_803F1884(void *hn);
void fn_803D35D4(void *dst, const void *src, s32 n);
void *fn_80401FEC(void *buf, s32 len);
void fn_80401FC0(void *sfh);
s32 fn_80401D54(void *sfh, s32 *out);
s32 fn_80401744(void *sfh, s32 *major, s32 *minor);
s32 fn_80401200(void *sfh, s32 *out);
s32 fn_804016A8(void *sfh, s32 *out);
s32 fn_80401618(void *sfh, s32 *out);
s32 fn_8040157C(void *sfh, s32 *out);
s32 fn_804014E0(void *sfh, s32 *out);
s32 fn_80401454(void *sfh, s32 *out);
s32 fn_804013C8(void *sfh, s32 *out);
s32 fn_8040133C(void *sfh, s32 *out);
s32 fn_804012B0(void *sfh, s32 *out);
s32 fn_80401164(void *sfh, s32 *out);
s32 fn_804010C8(void *sfh, s32 *out);
s32 fn_8040102C(void *sfh, s32 *out);
s32 fn_80401C64(void *sfh, u8 id, s32 *out);
s32 fn_80400EDC(void *sfh, u8 id, s32 *out);
s32 fn_80400D7C(void *sfh, u8 id, s32 *out);
s32 fn_80400C30(void *sfh, u8 id, s32 *out);
s32 fn_80400AD4(void *sfh, u8 id, s32 *out);
s32 fn_80400984(void *sfh, u8 id, s32 *out);
s32 fn_80400810(void *sfh, u8 id, s32 *out);
s32 fn_8040067C(void *sfh, u8 id, s32 *a, s32 *b);
s32 fn_804004C0(void *sfh, u8 id, s32 *out);
s32 fn_80401918(void *sfh, u8 id, s32 *out);
s32 fn_80400338(void *sfh, u8 id, s32 *out);
s32 fn_804001B0(void *sfh, u8 id, s32 *out);
s32 fn_80400028(void *sfh, u8 id, s32 *out);
s32 fn_803FFEA0(void *sfh, u8 id, s32 *out);
s32 fn_803FFD1C(void *sfh, u8 id, s32 *out);
s32 fn_803FFB80(void *sfh, u8 id, s32 *out);
s32 fn_803FF9E4(void *sfh, u8 id, s32 *out);
void fn_80402088(s32 n, void *work);
void fn_80402058(void);
s32 fn_803F1060(SfdHdrHn *hn, u8 *buf, s32 len);
void fn_803F0F60(SfdHdrInfo *info);
void fn_803F094C(void *sfh, SfdHdrInfo *info);

void fn_803F0F60(SfdHdrInfo *info) {
    void *sfh = fn_80401FEC(info->data, info->size);
    if (sfh != NULL) {
        fn_803F094C(sfh, info);
        fn_80401FC0(sfh);
    }
}

static inline s32 SfdHdrFindId(void *sfh, s32 lo, s32 hi, s32 *on) {
    s32 id;
    for (id = lo; id <= hi; id++) {
        if (fn_80401C64(sfh, id, on) != 0 && *on != 0) {
            return id;
        }
    }
    return 0;
}

#pragma opt_lifetimes off
void fn_803F094C(void *sfh, SfdHdrInfo *info) {
    s32 hdr;
    s32 v88;
    s32 major;
    s32 minor;
    s32 v7c;
    s32 v78;
    s32 v74;
    s32 v70;
    s32 v6c;
    s32 v68;
    s32 v64;
    s32 v60;
    s32 v5c;
    s32 v58;
    s32 v54;
    s32 v50;
    s32 v4c;
    s32 v48;
    s32 v44;
    s32 v40;
    s32 v3c;
    s32 v38;
    s32 v34;
    s32 v30;
    s32 v2c;
    s32 v28;
    s32 v24;
    s32 v20;
    s32 v1c;
    s32 v18;
    s32 v14;
    s32 v10;
    s32 v0c;
    s32 v08;
    s32 ver;
    s32 id;
    s32 id2;
    s32 t;
    if (fn_80401D54(sfh, &hdr) == 0) {
        hdr = 0;
    }
    if (hdr == 0) {
        return;
    }
    if (fn_80401744(sfh, &major, &minor) == 0) {
        major = 0;
        minor = 0;
    }
    info->major = major;
    info->minor = minor;
    ver = info->major * 100 + info->minor;
    if (fn_80401200(sfh, &v88) == 0) {
        v88 = 0;
    }
    if (ver < 110) {
        v88 = -v88;
    }
    info->x0c = v88;
    if (fn_804016A8(sfh, &v68) == 0) {
        t = -1;
    } else {
        t = v68;
    }
    info->x10 = t;
    if (fn_80401618(sfh, &v64) == 0) {
        t = -1;
    } else {
        t = v64;
    }
    info->x14 = t;
    if (fn_8040157C(sfh, &v60) == 0) {
        t = -1;
    } else {
        t = v60;
    }
    info->x18 = t;
    if (info->x18 == -1) {
        info->x18 = 2;
    }
    if (fn_804014E0(sfh, &v5c) == 0) {
        t = -1;
    } else {
        t = v5c;
    }
    info->x1c = t;
    if (fn_80401454(sfh, &v58) == 0) {
        t = -1;
    } else {
        t = v58;
    }
    info->x20 = t;
    if (fn_804013C8(sfh, &v54) == 0) {
        t = -1;
    } else {
        t = v54;
    }
    info->x24 = t;
    if (fn_8040133C(sfh, &v50) == 0) {
        t = -1;
    } else {
        t = v50;
    }
    info->x28 = t;
    if (fn_804012B0(sfh, &v4c) == 0) {
        t = -1;
    } else {
        t = v4c;
    }
    info->x2c = t;
    if (fn_80401164(sfh, &v48) == 0) {
        t = -1;
    } else {
        t = v48;
    }
    info->x30 = t;
    if (fn_804010C8(sfh, &v44) == 0) {
        t = -1;
    } else {
        t = v44;
    }
    info->x34 = t;
    if (fn_8040102C(sfh, &v40) == 0) {
        t = -1;
    } else {
        t = v40;
    }
    info->x38 = t;
    if (fn_80401C64(sfh, 0xBD, &v7c) != 0 && v7c != 0) {
        t = 0xBD;
    } else {
        t = 0;
    }
    info->x3c = t;
    if (fn_80401C64(sfh, 0xBF, &v78) != 0 && v78 != 0) {
        t = 0xBF;
    } else {
        t = 0;
    }
    info->x40 = t;
    info->x44 = SfdHdrFindId(sfh, 0xC0, 0xDF, &v74);
    info->x48 = SfdHdrFindId(sfh, 0xE0, 0xEF, &v70);
    id = info->x44;
    if (id != 0) {
        if (fn_80400EDC(sfh, id, &v3c) == 0) {
            t = -1;
        } else {
            t = v3c;
        }
        info->x4c = t;
        if (fn_80400D7C(sfh, id, &v38) == 0) {
            t = -1;
        } else {
            t = v38;
        }
        info->x50 = t;
        if (fn_80400C30(sfh, id, &v34) == 0) {
            t = -1;
        } else {
            t = v34;
        }
        info->x54 = t;
        if (fn_80400AD4(sfh, id, &v30) == 0) {
            t = -1;
        } else {
            t = v30;
        }
        info->x58 = t;
    }
    id2 = info->x48;
    if (fn_80400984(sfh, id2, &v2c) == 0) {
        t = -1;
    } else {
        t = v2c;
    }
    info->sub.x00 = t;
    if (fn_80400810(sfh, id2, &v28) == 0) {
        t = -1;
    } else {
        t = v28;
    }
    info->sub.x04 = t;
    if (fn_8040067C(sfh, id2, &info->sub.x08, &info->sub.x0c) == 0) {
        info->sub.x08 = -1;
        info->sub.x0c = -1;
    }
    if (fn_804004C0(sfh, id2, &v24) == 0) {
        t = -1;
    } else {
        t = v24;
    }
    info->sub.x10 = t;
    if (fn_80401918(sfh, id2, &v6c) == 0) {
        v6c = 0;
    }
    info->sub.valid = (v6c != 0);
    if (v6c != 0) {
        if (fn_80400338(sfh, id2, &v20) == 0) {
            t = -1;
        } else {
            t = v20;
        }
        info->sub.val = t;
        if (fn_804001B0(sfh, id2, &v1c) == 0) {
            t = -1;
        } else {
            t = v1c;
        }
        info->x78 = t;
        if (fn_80400028(sfh, id2, &v18) == 0) {
            t = -1;
        } else {
            t = v18;
        }
        info->x7c = t;
        if (fn_803FFEA0(sfh, id2, &v14) == 0) {
            t = -1;
        } else {
            t = v14;
        }
        info->x80 = t;
        if (fn_803FFD1C(sfh, id2, &v10) == 0) {
            t = -1;
        } else {
            t = v10;
        }
        info->x84 = t;
        if (fn_803FFB80(sfh, id2, &v0c) == 0) {
            t = -1;
        } else {
            t = v0c;
        }
        info->x88 = t;
        if (fn_803FF9E4(sfh, id2, &v08) == 0) {
            t = -1;
        } else {
            t = v08;
        }
        info->x8c = t;
    }
    info->valid = 1;
}
#pragma opt_lifetimes reset

s32 fn_803F0924(SfdHdrHn *hn) {
    if (hn->info.valid != 0) {
        return hn->info.minor + hn->info.major * 100;
    }
    return 0;
}

static inline s32 SfdHdrSubVal(SfdHdrSub *sub) {
    if (sub->valid != 0) {
        return sub->val;
    }
    return -1;
}

s32 fn_803F08F0(SfdHdrHn *hn) {
    SfdHdrInfo *info = &hn->info;
    SfdHdrSub *sub = &info->sub;
    if (info->valid == 0) {
        return -1;
    }
    return SfdHdrSubVal(sub);
}

s32 fn_803F0894(void *hn) {
    if (fn_803F1378(hn) != 0) {
        return fn_803F1478(NULL, 0xFF000161);
    }
    fn_803FC178(hn, 0x31, 1);
    return 0;
}

s32 fn_803F0864(void *hn) {
    return fn_803FC0D8(hn, 0x31) != 0;
}

s32 fn_803F080C(void *hn) {
    if (fn_803FC0D8(hn, 0x31) != 0 || fn_803FC0D8(hn, 0x38) != 0) {
        return 1;
    }
    return 0;
}

s32 fn_803F07B4(void *hn) {
    if (fn_803FC0D8(hn, 0x31) != 0 || fn_803FC0D8(hn, 0x39) != 0) {
        return 1;
    }
    return 0;
}

void fn_803F0734(SfdHdrHn *hn, s32 n) {
    SfdHdrQue *q = &hn->que;
    s32 lock[2];
    s32 i;
    fn_803F1358(lock);
    q->total += n;
    i = q->hidx;
    q->hist[(i + 1) % 32] = q->total;
    q->hidx = i + 1;
    fn_803F1338(lock);
}

s32 fn_803F068C(SfdHdrHn *hn, s32 val, s32 x) {
    SfdHdrQue *q = &hn->que;
    s32 lock[2];
    s32 ret;
    fn_803F1358(lock);
    if (q->wr - q->rd >= 32) {
        ret = 0;
    } else {
        q->x1ec = x;
        ret = 1;
        q->ent[q->wr % 32] = val;
        q->wr++;
    }
    fn_803F1338(lock);
    return ret;
}

s32 fn_803F05D0(SfdHdrHn *hn, s32 *val, s32 *x) {
    SfdHdrQue *q = &hn->que;
    s32 lock[2];
    s32 ret;
    fn_803F1358(lock);
    if (q->wr - q->rd <= 0) {
        *val = -1;
        ret = 0;
    } else {
        ret = 1;
        *x = q->x1ec;
        *val = q->ent[q->rd % 32];
        q->rd++;
    }
    fn_803F1338(lock);
    return ret;
}
