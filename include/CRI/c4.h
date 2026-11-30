/* CRI MPV (Sofdec's MPEG-1 video decoder, "CRI MPV/GC Ver.1.958"), types shared by the files of
 * range c4 (0x803D5DF0..0x803E0CB4, wave 45).  Private to this range for now: the CRI files of the
 * other ranges will be unified with it later.  Field names are descriptive; offsets come from the
 * code that uses them. */
#ifndef CRI_C4_H
#define CRI_C4_H

#include <dolphin/types.h>

#ifndef NULL
#define NULL 0
#endif

/* A stream-joint object: an interface whose vtable hands out chunks of a byte stream. */
typedef struct SjChunk {
    u8 *data;                   /* 0x00 */
    s32 len;                    /* 0x04 */
} SjChunk;

typedef struct SjObj SjObj;
typedef struct SjVtbl {
    void *unk00[3];
    void (*destroy)(SjObj *sj);                                 /* 0x0C */
    void *unk10[2];
    void (*get)(SjObj *sj, s32 lane, s32 len, SjChunk *ck);     /* 0x18 */
    void (*put)(SjObj *sj, s32 lane, SjChunk *ck);              /* 0x1C */
    void (*unget)(SjObj *sj, s32 lane, SjChunk *ck);            /* 0x20 */
    s32 (*count)(SjObj *sj, s32 lane);                          /* 0x24 */
} SjVtbl;

struct SjObj {
    SjVtbl *vtbl;
};

/* An error callback: called with its object and the error code. */
typedef void (*MpvErrFn)(void *obj, s32 code);

/* Error state: the library's own (lbl_805C8D48) and the start of each handle's. */
typedef struct MpvErrInfo {
    MpvErrFn func;  /* 0x00 */
    void *obj;      /* 0x04 */
    s32 code;       /* 0x08 */
    s32 unk0C;      /* 0x0C */
    s32 unk10;      /* 0x10 */
} MpvErrInfo;

/* Information about the decoded picture (0x80 bytes, copied out by the decode call). */
typedef struct MpvPicInfo {
    s32 width;                  /* 0x00 */
    s32 height;                 /* 0x04 */
    s32 mbWidth;                /* 0x08 */
    s32 unk0C[(0x38 - 0x0C) / 4];
    s32 unk38;                  /* 0x38 */
    s32 unk3C;                  /* 0x3C */
    s32 unk40;                  /* 0x40 */
    s32 unk44;                  /* 0x44 */
    s32 unk48;                  /* 0x48 */
    s32 unk4C;                  /* 0x4C */
    s16 unk50;                  /* 0x50 */
    s16 unk52;                  /* 0x52 */
    u8 unk54;                   /* 0x54 */
    s8 unk55;                   /* 0x55 */
    s8 unk56;                   /* 0x56 */
    s8 unk57;                   /* 0x57 */
    u8 unk58;                   /* 0x58 */
    u8 unk59;                   /* 0x59 */
    u8 unk5A;                   /* 0x5A */
    u8 unk5B;                   /* 0x5B */
    u8 unk5C;                   /* 0x5C */
    u8 unk5D;                   /* 0x5D */
    s8 unk5E;                   /* 0x5E */
    s8 unk5F;                   /* 0x5F */
    s8 unk60;                   /* 0x60 */
    u8 unk61;                   /* 0x61 */
    u8 unk62;                   /* 0x62 */
    u8 unk63;                   /* 0x63 */
    u8 unk64;                   /* 0x64 */
    s32 unk68;                  /* 0x68 */
    u8 unk6C[0x80 - 0x6C];
} MpvPicInfo;

/* The caller's description of a decode (0x30 bytes, copied into the handle). */
/* A picture's three planes. */
typedef struct MpvPlanes {
    u8 *u;                      /* 0x00 */
    u8 *v;                      /* 0x04 */
    u8 *y;                      /* 0x08 */
    s16 strideC;                /* 0x0C */
    s16 strideY;                /* 0x0E */
} MpvPlanes;

typedef struct MpvFrame {
    MpvPlanes fwd;              /* 0x00: forward reference */
    MpvPlanes bwd;              /* 0x10: backward reference */
    u8 *buf;                    /* 0x20: frame buffer */
    MpvPicInfo *info;           /* 0x24: receives the picture information */
    s32 used0;                  /* 0x28 */
    s32 used1;                  /* 0x2C */
} MpvFrame;

/* A callback slot of a handle. */
typedef struct MpvCallback {
    void *func;                 /* 0x00 */
    void *obj;                  /* 0x04 */
    void *data;                 /* 0x08 */
} MpvCallback;

/* A decoder handle (0x13C0 bytes; MPV_Init lays them out in an array). */
/* The blocks of a macroblock and where each goes. */
typedef struct MpvBlkInfo {
    u8 *clip;                   /* 0x00 */
    void *work;                 /* 0x04 */
    s16 *coef0;                 /* 0x08 */
    s16 *coef1;                 /* 0x0C */
} MpvBlkInfo;

typedef struct MpvBlockDst {
    s32 unk00;                  /* 0x00 */
    u8 *dst;                    /* 0x04 */
} MpvBlockDst;

typedef struct MpvHandle {
    u8 unk000[0x40];
    u8 *clip;                   /* 0x040 */
    u8 unk044[0x110 - 0x44];
    MpvBlkInfo blk;             /* 0x110 */
    MpvBlockDst blocks[6];      /* 0x120 */
    u8 unk150[0x188 - 0x150];
    s32 state;                  /* 0x188: 2 = in use */
    s32 unk18C;                 /* 0x18C */
    s32 params[16];             /* 0x190: parameters (the library's defaults in MpvLib) */
    MpvPicInfo picInfo;         /* 0x1D0 */
    MpvErrFn errFunc;           /* 0x250 */
    void *errObj;               /* 0x254 */
    s32 errCode;                /* 0x258 */
    s32 count0;                 /* 0x25C */
    s32 count1;                 /* 0x260 */
    MpvFrame frame;             /* 0x264 */
    u8 *bufU;                   /* 0x294 */
    u8 *bufV;                   /* 0x298 */
    u8 *bufY;                   /* 0x29C */
    s16 strideC;                /* 0x2A0 */
    s16 strideY;                /* 0x2A2 */
    u8 unk2A4[0x2A8 - 0x2A4];
    s32 bitRate;                /* 0x2A8: 0x3FFFF = variable */
    s32 vbvSize;                /* 0x2AC: in 2 KB units */
    s32 unk2B0;                 /* 0x2B0 */
    s32 unk2B4;                 /* 0x2B4 */
    s32 unk2B8;                 /* 0x2B8 */
    s32 unk2BC;                 /* 0x2BC */
    void (*sliceFunc)(struct MpvHandle *h, SjObj *sj);  /* 0x2C0 */
    u8 unk2C4[0x2D4 - 0x2C4];
    void (*skipFunc)(struct MpvHandle *h);  /* 0x2D4 */
    u8 unk2D8[0x2EC - 0x2D8];
    s32 quantScale;             /* 0x2EC */
    u8 unk2F0[0x24];            /* 0x2F0: predictor state */
    u8 unk314[0x24];            /* 0x314: predictor state */
    s32 mbNext;                 /* 0x338 */
    s32 mbRow;                  /* 0x33C */
    s32 mbCol;                  /* 0x340 */
    s32 mbCount;                /* 0x344 */
    s32 unk348;                 /* 0x348 */
    s32 unk34C;                 /* 0x34C */
    u8 unk350[0x35C - 0x350];
    s32 mode;                   /* 0x35C: 2 = handled by fn_803E0CE0 */
    s32 stcCode[3];             /* 0x360: from the "STCCODE" user data */
    u8 unk36C[0x1320 - 0x36C];
    s32 unk1320;                /* 0x1320 */
    s32 unk1324;                /* 0x1324 */
    SjChunk ck;                 /* 0x1328: the bit reader's chunk */
    s32 bitPos;                 /* 0x1330 */
    s32 idctPrec;               /* 0x1334: from the "IDCPREC" user data */
    void *idctFunc;             /* 0x1338 */
    void *unk133C;              /* 0x133C */
    u8 unk1340[0x1344 - 0x1340];
    s32 unk1344;                /* 0x1344 */
    void *unk1348;              /* 0x1348 */
    void *unk134C;              /* 0x134C */
    u8 unk1350[0x1358 - 0x1350];
    MpvCallback cb[4];          /* 0x1358 */
    void *usrFunc;              /* 0x1388 */
    void *usrObj;               /* 0x138C */
    void *usrData;              /* 0x1390 */
    u8 unk1394[0x13A0 - 0x1394];
    s32 unk13A0;                /* 0x13A0 */
    u8 unk13A4[0x13C0 - 0x13A4];
} MpvHandle;

/* The handle as the API passes it; the functions copy it into a typed local. */
typedef void *MpvHn;

#define MPV_ERR(n) ((s32)(0xFF030000 + (n)))

/* The library's state (lbl_805C8E50). */
typedef struct MpvLibSub {
    s32 params[16];             /* 0x00: default parameters */
    s32 unk40;                  /* 0x40 */
    s32 unk44;                  /* 0x44 */
    u32 hid2;                   /* 0x48 */
    u8 *work;                   /* 0x4C */
    u8 *workBody;               /* 0x50 */
    s32 nHandles;               /* 0x54 */
    MpvHandle *handles;         /* 0x58 */
    const char *banner;         /* 0x5C */
    s32 unk60;                  /* 0x60 */
} MpvLibSub;

extern s32 lbl_805C8E50;                /* nonzero: HID2 as it was at MPV_Init */
extern u8 lbl_805C8E54[0x400];          /* clipping table: 0 x 0x180, 0..255, 255 x 0x180 */
extern u8 *lbl_805C9254;                /* its centre */
extern MpvHandle *lbl_805C9258;         /* the handle last checked */
extern MpvLibSub lbl_805C9264;          /* defaults and the handle array */

/* Pointers into the VLC decoding tables (mpv_vlc.c), each a global of its own. */
extern void *lbl_805CA8C8;
extern void *lbl_805CA8CC;
extern void *lbl_805CA8D0;
extern void *lbl_805CA8D4;
extern void *lbl_805CA8D8;
extern void *lbl_805CA8DC;
extern void *lbl_805CA8E0;
extern void *lbl_805CA8E4;
extern void *lbl_805CA8E8;
extern void *lbl_805CA8EC;
extern void *lbl_805CA8F0;
extern void *lbl_805CA8F4;
extern void *lbl_805CA8F8;
extern void *lbl_805CA8FC;
extern void *lbl_805CA900;
extern void *lbl_805CA904;
extern void *lbl_805CA908;
extern void *lbl_805CA90C;
extern void *lbl_805CA910;
extern void *lbl_805CA914;
extern void *lbl_805CA918;
extern void *lbl_805CA91C;

/* mpv_err.c */
s32 fn_803D7940(MpvHandle *h, s32 code);
/* mpv_lib.c */
s32 fn_803D9E30(MpvHandle *h);

#endif
