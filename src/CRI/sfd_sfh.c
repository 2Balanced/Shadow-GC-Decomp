/* CRI Sofdec SFD: the stream header's copies and the SFH work.
 *
 * 0x803F0FB4-0x803F1338 (.bss 0x805CA990-0x805CAB98: the SFH work the init hands to
 * fn_80402088). The header copy from and into the frame's buffer, the header reader that stores a
 * new header (memcpy, at most 0x800 bytes), the 0x000001BF header search, two info clears and the
 * SFH init/finish wrappers. Its own file: both copies call the header parse entry fn_803F0F60
 * (CRI/sfd_hdr.c, 21 instructions) where the same file would expand it, and the library file
 * after it starts its .bss at 0x805CAB98 (its init addresses that .bss from a pooled base there).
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

u8 lbl_805CA990[0x208];

void fn_803F130C(void) {
    fn_80402088(0x20, lbl_805CA990);
}

void fn_803F12EC(void) {
    fn_80402058();
}

void fn_803F12D0(SfdHdrInfo *info) {
    info->valid = 0;
    info->major = 0;
    info->minor = 0;
    info->x0c = 0;
    info->size = 0;
}

void fn_803F12BC(SfdHdrInfo *info) {
    info->valid = 0;
    info->x0c = 0;
    info->size = 0;
}

/* NonMatching (9 rows). Wave 50 (S1, tools/schedtrace.py): the first code's block reaches the
 * scheduler with all four loads addressed from the incoming pointer (-6..-3(r5)) and `buf -= 6`
 * (addi r28) sunk to the end of the block, so the loads go by height (buf[1] frees two, then
 * buf[0]). Retail forms r28 first and loads buf[1..3] through it, only buf[0] from -6(r5): its
 * input already differs (the address propagation), so this is not a scheduler choice; the
 * probes/CRI_sfd_sfh*.py spellings (pointer locals, buf[-6], inline readers, casts) stay at 9 to
 * 34 rows. */

s32 fn_803F11A4(SfdHdrHn *hn, s32 type, u8 *buf, s32 len, s32 *out) {
    void *sfh;
    s32 hdr;
    s32 ok;
    s32 code;
    *out = 0;
    if (type != 2) {
        return 0;
    }
    buf -= 6;
    len += 6;
    code = (buf[0] << 8) | buf[1];
    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {
        code = (buf[-2] << 8) | buf[-1];
        code <<= 8;
        code |= buf[0];
        code <<= 8;
        code |= buf[1];
        buf -= 2;
        len += 2;
        if (code != 0x1BF) {
            return 0;
        }
    }
    sfh = fn_80401FEC(buf - 12, len + 12);
    if (sfh == NULL) {
        ok = 0;
    } else {
        if (fn_80401D54(sfh, &hdr) == 0) {
            hdr = 0;
        }
        fn_80401FC0(sfh);
        ok = hdr;
    }
    if (ok == 0) {
        return 0;
    }
    *out = fn_803F1060(hn, buf - 12, len + 12);
    return 1;
}

static inline SfdHdrInfo *SfdHdrFrmInfo(SfdHdrHn *hn) {
    if (hn->frm == NULL) {
        return NULL;
    }
    if (fn_803F1884(hn) > 0) {
        return NULL;
    }
    return &hn->frm->info;
}

s32 fn_803F1060(SfdHdrHn *hn, u8 *buf, s32 len) {
    SfdHdrFn fn;
    void *obj;
    s32 n;
    SfdHdrInfo *dst;
    fn = (SfdHdrFn)fn_803FC0D8(hn, 0x4B);
    obj = (void *)fn_803FC0D8(hn, 0x4C);
    if (fn != NULL) {
        fn(obj, buf, len);
    }
    if (hn->info.valid != 0) {
        return 0;
    }
    n = 0x800;
    if (len < 0x800) {
        n = len;
    }
    fn_803D35D4(hn->info.data, buf, n);
    hn->info.size = n;
    fn_803F0F60(&hn->info);
    hn->x930 = hn->info.x24;
    hn->x934 = hn->info.x28;
    hn->x938 = hn->info.x2c;
    dst = SfdHdrFrmInfo(hn);
    if (dst != NULL) {
        *dst = hn->info;
    }
    return 1;
}

void fn_803F0FB4(SfdHdrHn *hn) {
    SfdHdrInfo *src = SfdHdrFrmInfo(hn);
    if (src != NULL) {
        hn->info = *src;
        fn_803F0F60(&hn->info);
        hn->x930 = hn->info.x24;
        hn->x934 = hn->info.x28;
        hn->x938 = hn->info.x2c;
    }
}

