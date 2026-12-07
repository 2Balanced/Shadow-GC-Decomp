/* CRI ADX: ADXB, the ADX/WAV/AIFF/AU/SPSD block decoder, 0x803BA1EC-0x803BBAC4 (rodata
 * 0x805146A8-0x80514F30, bss 0x805A6F48-0x805A7EF0). The file also carries the key generator whose
 * banner opens its rodata ("SKG/GC Ver.0.64 Build:Feb 28 2005 15:48:53", then a table of primes
 * used to derive the ADX decryption key from a key string); it is expanded twice in the ADX header
 * decoder ADXB_DecodeHeaderAdx. Sixteen decoder handles of 0xF8 bytes; the decode dispatch; the ADX block
 * decoder; the accessors ADXSJD uses; ADXB_DecodeHeader (fn_803BAABC, which reports its own
 * failures through ADXSJD's message "E03010901 ADXB_DecodeHeader: Can not decode this file
 * format."); create, destroy and init. Functions keep their fn_ symbols.
 * Matching (37/37, linked since wave 56).
 * Wave 52 (C3): the .rodata and .bss symbols are split in symbols.txt to this file's objects
 * (skg_banner, skg_prime, skg_fmt, @476, @477, skg_name; the .bss words). adxb_cpy is `static
 * inline` (a plain static helper was also emitted out of line).
 * Wave 56 (C3), the two decoder functions:
 * - fn_803BA638 (the decode start) under '#pragma opt_common_subs off' (retail reloads f68, f50
 *   and the decoder handle for the calls), opt_lifetimes off and opt_propagation off. Retail's
 *   `mr` of blk - 1 is the back end's: `t = blk - 1; t = f70 + t;` then `(blk - 1) - t % blk`
 *   computes blk - 1 twice and the second becomes a copy of t's register. The divide
 *   n = f4c / f50 is written first, so its two loads are the lowest back-end temporaries and are
 *   coloured after the copy (r5, r7 as retail); the locals are declared with blk, pos and nrest
 *   last, so they take r29-r31. `d = total - pos - 1;` kept as a variable (propagation off) keeps
 *   the -1 inside the sum (GC/2.7 otherwise moves it behind the + blk), and `dst = f5c;
 *   dst += f68;` loads the buffer into the argument register.
 * - fn_803BA2C8 (the decode step): the callback loop and its counter i are in the function body,
 *   not in the decode-end inline (a counter that belongs to an inline expansion turns the hoisted
 *   zero of the strength-reduced offset into a copy of the counter, research-notes wave 51); t is
 *   the caller's local too, passed to the inline by pointer, so it is coloured after the offset
 *   and takes r23 as retail (declared t, i, pd). The inline's other locals are numbered after
 *   the optimizer's temporaries in declaration order; '#pragma opt_lifetimes off' keeps t one
 *   node. Probes: probes/CRI_adxb_w55C3*.py, probes/CRI_adxb_w56C3*.py.
 * ADXB_DecodeHeaderAdx (named by its own message) matches. Its key generator (adxb_GetKey) is an
 * inline function expanded twice, which GC/2.7 only expands under '#pragma inline_max_size'; it
 * writes the sample count with "%08X" (a file-scope format array, which puts the string ahead of
 * the function's messages as in retail), turns each character into a prime and walks three
 * fully unrolled 8-step loops of the prime table (x = prime[x * c % 1024]), storing the three keys
 * at the end. Key flags 8-15 take the handle's own key, filled from the default key globals when
 * it is zero. The banner and the table open .rodata; "CRI-MW" ends it and no linked code reads
 * it (an unreferenced static array keeps it in place). */
#include "CRI/c1.h"

extern void *memset(void *dst, int val, u32 n);
extern int sprintf(char *dst, const char *fmt, ...);
extern void fn_803BD01C(char *msg1, char *msg2);
extern s32 fn_803BC778(u8 *hdr, s32 len, s16 *hdrlen, s8 *type, s8 *nbits, s8 *blklen, s8 *nch,
                       s32 *sfreq, s32 *nsmpl, s32 *blksmpl);
extern s32 fn_803BC6E0(u8 *hdr, s32 len, u8 *ver, u8 *flag);
extern s32 fn_803BC730(u8 *hdr, s32 len, s16 *v);
extern s32 fn_803BC610(u8 *hdr, s32 len, s16 *vol, s16 *pan);
extern s32 fn_803BC4F4(u8 *hdr, s32 len, s32 *f0, s16 *f2, s16 *f6, s32 *f8, s32 *fc, s32 *f10,
                       s32 *f14);
extern s32 fn_803BC374(u8 *hdr, s32 len, s32 *ainflen, u8 *dataid, s16 *defvol, s16 *defpan);
extern void fn_803C3F10(void *adxpd, s32 sfreq, s32 v);
extern void fn_803B86C8(ADXB adxb);
extern void fn_803BBAF8(ADXB adxb);
extern void fn_803B879C(ADXB adxb);
extern void fn_803B9314(ADXB adxb);
extern void fn_803B7808(ADXB adxb);
extern void fn_803C3D54(void *adxpd);
extern void fn_803C3D6C(void *adxpd);
extern void fn_803C3EEC(void *adxpd, s32 *a, s32 *b);
extern void fn_803C3EB8(void *adxpd, s16 a, s16 b, s16 c);
extern void fn_803C3EC8(void *adxpd, s32 *a, s32 *b);
extern void fn_803C3E9C(void *adxpd, s16 *a, s16 *b, s16 *c);
extern void fn_803C3E64(void *adxpd);
extern void *fn_803C3F40(void);
extern void fn_803C4098(void);
extern s32 fn_803C3E5C(void *adxpd);
extern void fn_803C3C54(void *adxpd);
extern s32 fn_803C3D4C(void *adxpd);
extern void fn_803C3DA0(void *adxpd);
extern s32 fn_803C3DC0(void *adxpd, s16 *src, s32 n, s16 *dst, s16 *dst2);
extern s32 fn_803C3DF4(void *adxpd, s16 *src, s32 n, s16 *dst, s16 *dst2);
extern s32 fn_803C3E28(void *adxpd, s16 *src, s32 n, s16 *dst, s16 *dst2);
extern void fn_803BC218(void);
extern void fn_803BC1F8(void);
extern s32 fn_803BBAC4(u8 *hdr);
extern s32 fn_803BBDD0(ADXB adxb, u8 *hdr, s32 len);
extern s32 fn_803B7854(u8 *hdr);
extern s32 fn_803B833C(ADXB adxb, u8 *hdr, s32 len);
extern s32 fn_803B903C(u8 *hdr);
extern s32 fn_803B8EB8(ADXB adxb, u8 *hdr, s32 len);
extern s32 fn_803B9F7C(u8 *hdr);
extern s32 fn_803B9E04(ADXB adxb, u8 *hdr, s32 len);

/* The fields of an ADX decoder handle (adx_dhn.c) read here. */
typedef struct AdxbDecHn {
    u8 pad00[0x10];
    s32 result;     /* 0x10: decoded blocks */
    u8 pad14[0x20 - 0x14];
    s16 *p20;       /* 0x20 */
    s16 *p24;       /* 0x24 */
} AdxbDecHn;

s32 lbl_805A6F48;
s32 lbl_805A6F4C[2];
void (*lbl_805A6F54)(void *ahx, s16 *key);
void (*lbl_805A6F58)(ADXB adxb, s32 v, s16 *l, s16 *r);
void (*lbl_805A6F5C)(ADXB adxb);
s16 lbl_805A6F60; /* the default decryption key */
s16 lbl_805A6F62;
s16 lbl_805A6F64;
volatile s32 lbl_805A6F68;
AdxbObj lbl_805A6F6C[16];

/* Never called, so the linker drops it. With small data off GC/2.7 lays out uninitialised globals
 * in the order the code first uses them; this gives retail's order. */
static void adxb_order(void) {
    lbl_805A6F48 = 0;
    lbl_805A6F4C[0] = 0;
    lbl_805A6F54 = NULL;
    lbl_805A6F58 = NULL;
    lbl_805A6F5C = NULL;
    lbl_805A6F60 = 0;
    lbl_805A6F62 = 0;
    lbl_805A6F64 = 0;
    lbl_805A6F68 = 0;
    lbl_805A6F6C[0].used = 0;
}

/* The key generator (SKG) the ADX header decoder expands: its banner opens this file's .rodata,
 * and a table of 1024 primes from 16411 up turns a key string into the three 16-bit decryption
 * keys. */
// lbl_805146A8: skg banner
static const char lbl_805146A8[] = "\nSKG/GC Ver.0.64 Build:Feb 28 2005 15:48:53\n";
// lbl_805146D8: skg prime
static const s16 lbl_805146D8[1024] = {
    16411, 16417, 16421, 16427, 16433, 16447, 16451, 16453, 16477, 16481, 16487, 16493, 16519, 16529, 16547, 16553,
    16561, 16567, 16573, 16603, 16607, 16619, 16631, 16633, 16649, 16651, 16657, 16661, 16673, 16691, 16693, 16699,
    16703, 16729, 16741, 16747, 16759, 16763, 16787, 16811, 16823, 16829, 16831, 16843, 16871, 16879, 16883, 16889,
    16901, 16903, 16921, 16927, 16931, 16937, 16943, 16963, 16979, 16981, 16987, 16993, 17011, 17021, 17027, 17029,
    17033, 17041, 17047, 17053, 17077, 17093, 17099, 17107, 17117, 17123, 17137, 17159, 17167, 17183, 17189, 17191,
    17203, 17207, 17209, 17231, 17239, 17257, 17291, 17293, 17299, 17317, 17321, 17327, 17333, 17341, 17351, 17359,
    17377, 17383, 17387, 17389, 17393, 17401, 17417, 17419, 17431, 17443, 17449, 17467, 17471, 17477, 17483, 17489,
    17491, 17497, 17509, 17519, 17539, 17551, 17569, 17573, 17579, 17581, 17597, 17599, 17609, 17623, 17627, 17657,
    17659, 17669, 17681, 17683, 17707, 17713, 17729, 17737, 17747, 17749, 17761, 17783, 17789, 17791, 17807, 17827,
    17837, 17839, 17851, 17863, 17881, 17891, 17903, 17909, 17911, 17921, 17923, 17929, 17939, 17957, 17959, 17971,
    17977, 17981, 17987, 17989, 18013, 18041, 18043, 18047, 18049, 18059, 18061, 18077, 18089, 18097, 18119, 18121,
    18127, 18131, 18133, 18143, 18149, 18169, 18181, 18191, 18199, 18211, 18217, 18223, 18229, 18233, 18251, 18253,
    18257, 18269, 18287, 18289, 18301, 18307, 18311, 18313, 18329, 18341, 18353, 18367, 18371, 18379, 18397, 18401,
    18413, 18427, 18433, 18439, 18443, 18451, 18457, 18461, 18481, 18493, 18503, 18517, 18521, 18523, 18539, 18541,
    18553, 18583, 18587, 18593, 18617, 18637, 18661, 18671, 18679, 18691, 18701, 18713, 18719, 18731, 18743, 18749,
    18757, 18773, 18787, 18793, 18797, 18803, 18839, 18859, 18869, 18899, 18911, 18913, 18917, 18919, 18947, 18959,
    18973, 18979, 19001, 19009, 19013, 19031, 19037, 19051, 19069, 19073, 19079, 19081, 19087, 19121, 19139, 19141,
    19157, 19163, 19181, 19183, 19207, 19211, 19213, 19219, 19231, 19237, 19249, 19259, 19267, 19273, 19289, 19301,
    19309, 19319, 19333, 19373, 19379, 19381, 19387, 19391, 19403, 19417, 19421, 19423, 19427, 19429, 19433, 19441,
    19447, 19457, 19463, 19469, 19471, 19477, 19483, 19489, 19501, 19507, 19531, 19541, 19543, 19553, 19559, 19571,
    19577, 19583, 19597, 19603, 19609, 19661, 19681, 19687, 19697, 19699, 19709, 19717, 19727, 19739, 19751, 19753,
    19759, 19763, 19777, 19793, 19801, 19813, 19819, 19841, 19843, 19853, 19861, 19867, 19889, 19891, 19913, 19919,
    19927, 19937, 19949, 19961, 19963, 19973, 19979, 19991, 19993, 19997, 20011, 20021, 20023, 20029, 20047, 20051,
    20063, 20071, 20089, 20101, 20107, 20113, 20117, 20123, 20129, 20143, 20147, 20149, 20161, 20173, 20177, 20183,
    20201, 20219, 20231, 20233, 20249, 20261, 20269, 20287, 20297, 20323, 20327, 20333, 20341, 20347, 20353, 20357,
    20359, 20369, 20389, 20393, 20399, 20407, 20411, 20431, 20441, 20443, 20477, 20479, 20483, 20507, 20509, 20521,
    20533, 20543, 20549, 20551, 20563, 20593, 20599, 20611, 20627, 20639, 20641, 20663, 20681, 20693, 20707, 20717,
    20719, 20731, 20743, 20747, 20749, 20753, 20759, 20771, 20773, 20789, 20807, 20809, 20849, 20857, 20873, 20879,
    20887, 20897, 20899, 20903, 20921, 20929, 20939, 20947, 20959, 20963, 20981, 20983, 21001, 21011, 21013, 21017,
    21019, 21023, 21031, 21059, 21061, 21067, 21089, 21101, 21107, 21121, 21139, 21143, 21149, 21157, 21163, 21169,
    21179, 21187, 21191, 21193, 21211, 21221, 21227, 21247, 21269, 21277, 21283, 21313, 21317, 21319, 21323, 21341,
    21347, 21377, 21379, 21383, 21391, 21397, 21401, 21407, 21419, 21433, 21467, 21481, 21487, 21491, 21493, 21499,
    21503, 21517, 21521, 21523, 21529, 21557, 21559, 21563, 21569, 21577, 21587, 21589, 21599, 21601, 21611, 21613,
    21617, 21647, 21649, 21661, 21673, 21683, 21701, 21713, 21727, 21737, 21739, 21751, 21757, 21767, 21773, 21787,
    21799, 21803, 21817, 21821, 21839, 21841, 21851, 21859, 21863, 21871, 21881, 21893, 21911, 21929, 21937, 21943,
    21961, 21977, 21991, 21997, 22003, 22013, 22027, 22031, 22037, 22039, 22051, 22063, 22067, 22073, 22079, 22091,
    22093, 22109, 22111, 22123, 22129, 22133, 22147, 22153, 22157, 22159, 22171, 22189, 22193, 22229, 22247, 22259,
    22271, 22273, 22277, 22279, 22283, 22291, 22303, 22307, 22343, 22349, 22367, 22369, 22381, 22391, 22397, 22409,
    22433, 22441, 22447, 22453, 22469, 22481, 22483, 22501, 22511, 22531, 22541, 22543, 22549, 22567, 22571, 22573,
    22613, 22619, 22621, 22637, 22639, 22643, 22651, 22669, 22679, 22691, 22697, 22699, 22709, 22717, 22721, 22727,
    22739, 22741, 22751, 22769, 22777, 22783, 22787, 22807, 22811, 22817, 22853, 22859, 22861, 22871, 22877, 22901,
    22907, 22921, 22937, 22943, 22961, 22963, 22973, 22993, 23003, 23011, 23017, 23021, 23027, 23029, 23039, 23041,
    23053, 23057, 23059, 23063, 23071, 23081, 23087, 23099, 23117, 23131, 23143, 23159, 23167, 23173, 23189, 23197,
    23201, 23203, 23209, 23227, 23251, 23269, 23279, 23291, 23293, 23297, 23311, 23321, 23327, 23333, 23339, 23357,
    23369, 23371, 23399, 23417, 23431, 23447, 23459, 23473, 23497, 23509, 23531, 23537, 23539, 23549, 23557, 23561,
    23563, 23567, 23581, 23593, 23599, 23603, 23609, 23623, 23627, 23629, 23633, 23663, 23669, 23671, 23677, 23687,
    23689, 23719, 23741, 23743, 23747, 23753, 23761, 23767, 23773, 23789, 23801, 23813, 23819, 23827, 23831, 23833,
    23857, 23869, 23873, 23879, 23887, 23893, 23899, 23909, 23911, 23917, 23929, 23957, 23971, 23977, 23981, 23993,
    24001, 24007, 24019, 24023, 24029, 24043, 24049, 24061, 24071, 24077, 24083, 24091, 24097, 24103, 24107, 24109,
    24113, 24121, 24133, 24137, 24151, 24169, 24179, 24181, 24197, 24203, 24223, 24229, 24239, 24247, 24251, 24281,
    24317, 24329, 24337, 24359, 24371, 24373, 24379, 24391, 24407, 24413, 24419, 24421, 24439, 24443, 24469, 24473,
    24481, 24499, 24509, 24517, 24527, 24533, 24547, 24551, 24571, 24593, 24611, 24623, 24631, 24659, 24671, 24677,
    24683, 24691, 24697, 24709, 24733, 24749, 24763, 24767, 24781, 24793, 24799, 24809, 24821, 24841, 24847, 24851,
    24859, 24877, 24889, 24907, 24917, 24919, 24923, 24943, 24953, 24967, 24971, 24977, 24979, 24989, 25013, 25031,
    25033, 25037, 25057, 25073, 25087, 25097, 25111, 25117, 25121, 25127, 25147, 25153, 25163, 25169, 25171, 25183,
    25189, 25219, 25229, 25237, 25243, 25247, 25253, 25261, 25301, 25303, 25307, 25309, 25321, 25339, 25343, 25349,
    25357, 25367, 25373, 25391, 25409, 25411, 25423, 25439, 25447, 25453, 25457, 25463, 25469, 25471, 25523, 25537,
    25541, 25561, 25577, 25579, 25583, 25589, 25601, 25603, 25609, 25621, 25633, 25639, 25643, 25657, 25667, 25673,
    25679, 25693, 25703, 25717, 25733, 25741, 25747, 25759, 25763, 25771, 25793, 25799, 25801, 25819, 25841, 25847,
    25849, 25867, 25873, 25889, 25903, 25913, 25919, 25931, 25933, 25939, 25943, 25951, 25969, 25981, 25997, 25999,
    26003, 26017, 26021, 26029, 26041, 26053, 26083, 26099, 26107, 26111, 26113, 26119, 26141, 26153, 26161, 26171,
    26177, 26183, 26189, 26203, 26209, 26227, 26237, 26249, 26251, 26261, 26263, 26267, 26293, 26297, 26309, 26317,
    26321, 26339, 26347, 26357, 26371, 26387, 26393, 26399, 26407, 26417, 26423, 26431, 26437, 26449, 26459, 26479,
    26489, 26497, 26501, 26513, 26539, 26557, 26561, 26573, 26591, 26597, 26627, 26633, 26641, 26647, 26669, 26681,
};

void fn_803BA2C8(ADXB adxb);
void fn_803BA638(ADXB adxb);

static inline void adxb_cpy(s16 *dst, s16 *src, s32 n) {
    while (n-- > 0) {
        *dst++ = *src++;
    }
}

void fn_803BA1EC(ADXB adxb) {
    s32 n;

    if (adxb->f98 == 0) {
        fn_803BA2C8(adxb);
    } else if (adxb->f98 == 10) {
        fn_803B86C8(adxb);
    } else if (adxb->f98 == 2) {
        fn_803BBAF8(adxb);
    } else if (adxb->f98 == 3) {
        fn_803B879C(adxb);
    } else if (adxb->f98 == 4) {
        fn_803B9314(adxb);
    } else if (adxb->f98 == 1) {
        fn_803B7808(adxb);
    }
    if (adxb->ff0 != NULL) {
        s32 nsmpl;
        s32 cur;
        s32 prev;
        prev = adxb->fe8;
        cur = adxb->f94;
        nsmpl = adxb->f90;
        n = cur - prev;
        if (n < 0) {
            n = (0x7FFFFFFF - prev) + cur;
        }
        adxb->ff0(adxb->ff4, n, adxb->nch * (nsmpl * 2));
        adxb->fe8 = adxb->f94;
    }
}

/* The decode end of an ADX block decode: the optional per-block callback over the decoded
 * samples (lbl_805A6F58), the sample count of the blocks decoded (the first block may be cut
 * by the start padding), and the copy of what was written past the ring buffer's end back to
 * its start, per channel. *tp (the caller's t) is the decode start rounded up to a whole
 * block, pad the samples the first block skips; q is that block count. */
static inline void adxb_decend(ADXB adxb, s32 *tp) {
    s32 blk;
    s32 nch;
    s32 pos;
    s16 *buf;
    s32 len;
    s32 ofs;
    s32 pad;
    s32 nblk;
    s32 q;
    s32 n;

    blk = adxb->f58;
    nch = adxb->f54;
    pos = adxb->f68;
    buf = adxb->f5c;
    len = adxb->f40;
    ofs = adxb->f44;
    *tp = blk - 1;
    *tp = adxb->f70 + *tp;
    pad = (blk - 1) - *tp % blk;
    nblk = fn_803C3D4C(adxb->adxpd);
    n = nblk * blk / adxb->f50;
    q = *tp / blk;
    if (q * adxb->f50 <= nblk) {
        n -= pad;
    }
    adxb->f90 = n;
    adxb->f94 = nblk * nch;
    pos += n;
    if (pos >= len) {
        pos -= len;
        if (adxb->f50 == 2 || adxb->fdc != NULL) {
            adxb_cpy(buf, buf + len, pos);
            adxb_cpy(buf + ofs, buf + (ofs + len), pos);
        } else {
            adxb_cpy(buf, buf + len, pos);
        }
    }
}

#pragma opt_lifetimes off
void fn_803BA2C8(ADXB adxb) {
    s32 t;
    s32 i;
    AdxbDecHn *pd;

    if (adxb->stat == 1 && fn_803C3E5C(adxb->adxpd) == 0) {
        adxb->f78(adxb->f7c, &adxb->f68, &adxb->f6c, &adxb->f70);
        fn_803BA638(adxb);
        adxb->stat = 2;
    }
    if (adxb->stat == 2) {
        fn_803C3C54(adxb->adxpd);
        if (fn_803C3E5C(adxb->adxpd) == 3) {
            if (adxb->fdc != NULL) {
                pd = adxb->adxpd;
                fn_803BC218();
                for (i = 0; i < pd->result * 32; i++) {
                    lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);
                }
                fn_803BC1F8();
            }
            adxb_decend(adxb, &t);
            fn_803C3D54(adxb->adxpd);
            adxb->f80(adxb->f84, adxb->f94, adxb->f90);
            adxb->stat = 3;
        }
    }
}
#pragma opt_lifetimes reset

#pragma opt_common_subs off
#pragma opt_lifetimes off
#pragma opt_propagation off
void fn_803BA638(ADXB adxb) {
    s32 pad;
    s32 n;
    s32 m;
    void *pd;
    s16 *dst;
    s32 d;
    s32 t;
    s32 total;
    s32 f70;
    s32 nfill;
    s32 nfree;
    s32 nrest;
    s32 pos;
    s32 blk;

    blk = adxb->f58;
    pos = adxb->f68;
    total = adxb->f60;
    nfree = adxb->f6c;
    f70 = adxb->f70;
    n = adxb->f4c / adxb->f50;
    t = blk - 1;
    t = f70 + t;
    nfill = t / blk;
    pad = (blk - 1) - t % blk;
    d = total - pos - 1;
    nrest = (blk + d) / blk;
    m = nrest * blk;
    if (nfill < nrest && pos + m - pad < total) {
        nrest++;
    }
    if (f70 < nfree) {
        nfree += pad;
    }
    if (n > nfree / blk) {
        n = nfree / blk;
    }
    if (n > nfill) {
        n = nfill;
    }
    if (n > nrest) {
        n = nrest;
    }
    if (adxb->f50 == 2) {
        pd = adxb->adxpd;
        dst = adxb->f5c;
        dst += adxb->f68;
        fn_803C3DF4(pd, adxb->f48, n * 2, dst, dst + adxb->f64);
        fn_803C3DA0(pd);
    } else if (adxb->fdc != NULL) {
        pd = adxb->adxpd;
        dst = adxb->f5c;
        dst += adxb->f68;
        fn_803C3DC0(pd, adxb->f48, n, dst, dst + adxb->f64);
        fn_803C3DA0(pd);
    } else {
        pd = adxb->adxpd;
        dst = adxb->f5c;
        dst += adxb->f68;
        fn_803C3E28(pd, adxb->f48, n, dst, NULL);
        fn_803C3DA0(pd);
    }
}
#pragma opt_common_subs reset
#pragma opt_lifetimes reset
#pragma opt_propagation reset

s32 fn_803BA7C4(ADXB adxb) {
    return adxb->f90;
}

s32 fn_803BA7CC(ADXB adxb) {
    return adxb->f94;
}

void fn_803BA7D4(ADXB adxb) {
    if (adxb->stat == 3) {
        fn_803C3D54(adxb->adxpd);
        adxb->f8c = 0;
        adxb->stat = 0;
    }
}

void fn_803BA81C(ADXB adxb) {
    if (adxb->fdc != NULL) {
        lbl_805A6F5C(adxb);
    }
    fn_803C3D6C(adxb->adxpd);
    adxb->stat = 0;
}

void fn_803BA870(ADXB adxb) {
    if (adxb->stat == 0) {
        adxb->stat = 1;
    }
}

void fn_803BA888(ADXB adxb, s16 *buf, s32 len) {
    if (adxb->f98 == 0) {
        adxb->f48 = buf;
        adxb->f4c = len / adxb->blklen;
        adxb->f74 = 0;
    } else {
        adxb->f48 = buf;
        adxb->f4c = len / (adxb->nbits / 8 * adxb->nch);
        adxb->f74 = 0;
    }
    adxb->f90 = 0;
    adxb->f94 = 0;
    adxb->fec = 0;
    adxb->fe8 = 0;
}

s32 fn_803BA8FC(ADXB adxb) {
    return adxb->stat;
}

void fn_803BA904(ADXB adxb) {
    fn_803C3EEC(adxb->adxpd, &adxb->fac, &adxb->fb0);
    fn_803C3EB8(adxb->adxpd, adxb->fa6, adxb->fa8, adxb->faa);
}

void fn_803BA950(ADXB adxb) {
    fn_803C3EC8(adxb->adxpd, &adxb->fac, &adxb->fb0);
    fn_803C3E9C(adxb->adxpd, &adxb->fa6, &adxb->fa8, &adxb->faa);
}

s32 fn_803BA99C(ADXB adxb, s32 ch) {
    return adxb->fd6[ch];
}

s32 fn_803BA9AC(ADXB adxb) {
    return adxb->fd4;
}

s32 fn_803BA9B4(ADXB adxb) {
    return adxb->fc0;
}

s32 fn_803BA9BC(ADXB adxb) {
    return adxb->f34;
}

s32 fn_803BA9C4(ADXB adxb) {
    return adxb->f30;
}

s32 fn_803BA9CC(ADXB adxb) {
    if (adxb == NULL) {
        return 0;
    }
    return adxb->f2c;
}

s32 fn_803BA9E4(ADXB adxb) {
    return adxb->f28;
}

s32 fn_803BA9EC(ADXB adxb) {
    return adxb->f24;
}

s32 fn_803BA9F4(ADXB adxb) {
    return adxb->f18;
}

s32 fn_803BA9FC(ADXB adxb) {
    return adxb->f10;
}

s32 fn_803BAA04(ADXB adxb) {
    if (adxb->f98 == 0) {
        return 16;
    }
    if (adxb->f98 == 2) {
        if (adxb->f9c == 2) {
            return 4;
        }
        if (adxb->f9c == 1) {
            return 8;
        }
        return 16;
    }
    if (adxb->f98 == 1) {
        if (adxb->f9c == 2) {
            return 4;
        }
        return 16;
    }
    return 16;
}

s32 fn_803BAA70(ADXB adxb) {
    if (adxb->nch == 1 && adxb->fdc != NULL) {
        return 2;
    }
    return adxb->nch;
}

s32 fn_803BAA98(ADXB adxb) {
    return adxb->f14;
}

s32 fn_803BAAA0(ADXB adxb) {
    return adxb->f98;
}

s32 fn_803BAAA8(ADXB adxb) {
    return adxb->f3c;
}

void fn_803BAAB0(ADXB adxb, s32 (*func)(void *obj, s32 *a, s32 *b, s32 *c), void *obj) {
    adxb->f78 = func;
    adxb->f7c = obj;
}

s32 ADXB_DecodeHeaderAdx(ADXB adxb, u8 *hdr, s32 len);

s32 fn_803BAABC(ADXB adxb, u8 *hdr, s32 len) {
    adxb->fc0 = 0;
    adxb->fd4 = 0;
    adxb->fd6[0] = -0x80;
    adxb->fd6[1] = -0x80;
    memset(adxb->fc4, 0, sizeof(adxb->fc4));
    if (*(u16 *)hdr == 0x8000) {
        return ADXB_DecodeHeaderAdx(adxb, hdr, len);
    }
    if (fn_803BBAC4(hdr) != 0) {
        return fn_803BBDD0(adxb, hdr, len);
    }
    if (fn_803B7854(hdr) != 0) {
        return fn_803B833C(adxb, hdr, len);
    }
    if (fn_803B903C(hdr) != 0) {
        return fn_803B8EB8(adxb, hdr, len);
    }
    if (fn_803B9F7C(hdr) != 0) {
        return fn_803B9E04(adxb, hdr, len);
    }
    return -1;
}

void fn_803BABD8(ADXB adxb) {
    adxb->f02 = 1;
    adxb->f14 = 48000;
    adxb->nch = 2;
    adxb->nbits = 16;
    adxb->f18 = 0x7FFFFFFF;
    adxb->blklen = 0x7F;
    adxb->f10 = 0x400;
    adxb->f98 = adxb->f9a;
    adxb->f50 = adxb->nch;
    adxb->f54 = adxb->blklen;
    adxb->f58 = adxb->f10;
    adxb->f5c = (s16 *)adxb->f3c;
    adxb->f60 = adxb->f40;
    adxb->f64 = adxb->f44;
    adxb->f8c = 0;
    adxb->f1c = 0;
    adxb->f24 = 0;
    adxb->f26 = 0;
    adxb->f20 = 0;
    adxb->f28 = 0;
    adxb->f2c = 0;
    adxb->f30 = 0;
    adxb->f34 = 0;
    adxb->f88 = 0;
}

/* Derives the three keys from the header's version, its encryption flag and the sample count. */
#pragma inline_max_size(2000)
// lbl_80514ED8: skg fmt
static const char lbl_80514ED8[] = "%08X";
static inline s32 adxb_GetKey(ADXB adxb, u8 ver, u8 flag, s32 nsmpl, s16 *k0, s16 *k1, s16 *k2) {
    char str[16];
    s32 i;
    s16 a;
    s16 b;
    s16 c;

    if (ver < 4) {
        *k0 = 0;
        *k1 = 0;
        *k2 = 0;
    } else if (flag >= 0x10) {
        sprintf(str, lbl_80514ED8, nsmpl);
        if (lbl_805A6F48 == 0) {
            lbl_805A6F48++;
        }
        *k0 = 0;
        *k1 = 0;
        *k2 = 0;
        a = lbl_805146D8[0x100];
        for (i = 0; i < 8; i++) {
            a = lbl_805146D8[(a * lbl_805146D8[0x80 + str[i]]) % 1024];
        }
        b = lbl_805146D8[0x200];
        for (i = 0; i < 8; i++) {
            b = lbl_805146D8[(b * lbl_805146D8[0x80 + str[i]]) % 1024];
        }
        c = lbl_805146D8[0x300];
        for (i = 0; i < 8; i++) {
            c = lbl_805146D8[(c * lbl_805146D8[0x80 + str[i]]) % 1024];
        }
        *k0 = a;
        *k1 = b;
        *k2 = c;
    } else if (flag >= 8) {
        if (adxb->fa0 == 0 && adxb->fa2 == 0 && adxb->fa4 == 0) {
            adxb->fa0 = lbl_805A6F60;
            adxb->fa2 = lbl_805A6F62;
            adxb->fa4 = lbl_805A6F64;
        }
        *k0 = adxb->fa0;
        *k1 = adxb->fa2;
        *k2 = adxb->fa4;
    } else {
        *k0 = 0;
        *k1 = 0;
        *k2 = 0;
    }
    return 0;
}

s32 ADXB_DecodeHeaderAdx(ADXB adxb, u8 *hdr, s32 len) {
    s16 hdrlen;
    u8 ver;
    u8 flag;
    s16 vol[2];
    s16 pan[2];
    s16 key[4];
    s16 k0;
    s16 k1;
    s16 k2;
    s32 ret;

    adxb->f02 = 1;
    if (fn_803BC778(hdr, len, &hdrlen, &adxb->hdrtype, &adxb->nbits, &adxb->blklen, &adxb->nch,
                    &adxb->f14, &adxb->f18, &adxb->f10) < 0) {
        return 0;
    }
    if (adxb->hdrtype > 4) {
        if (adxb->ahx == NULL) {
            fn_803BD01C("E1060101 ADXB_DecodeHeaderAdx: ", "can't play AHX data by this handle");
            return -1;
        }
        adxb->nbits = 8;
        adxb->blklen = adxb->nch * 0xC0;
        adxb->f10 = 0x60;
        adxb->f98 = 10;
        adxb->f1c = 0;
        adxb->f24 = 0;
        adxb->f26 = 0;
        adxb->f20 = 0;
        adxb->f28 = 0;
        adxb->f2c = 0;
        adxb->f30 = 0;
        adxb->f34 = 0;
        adxb->f88 = 0;
        if (fn_803BC6E0(hdr, len, &ver, &flag) < 0) {
            return 0;
        }
        key[0] = 0;
        ret = adxb_GetKey(adxb, ver, flag, adxb->f18, &key[1], &key[2], &key[3]);
        if (ret < 0) {
            return -1;
        }
        if (lbl_805A6F54 != NULL) {
            lbl_805A6F54(adxb->ahx, key);
        }
    } else {
        if (fn_803BC6E0(hdr, len, &ver, &flag) < 0) {
            return 0;
        }
        ret = adxb_GetKey(adxb, ver, flag, adxb->f18, &k0, &k1, &k2);
        if (ret < 0) {
            return -1;
        }
        fn_803C3EB8(adxb->adxpd, k0, k1, k2);
        if (fn_803BC730(hdr, len, &adxb->f1c) < 0) {
            return 0;
        }
        if (fn_803BC610(hdr, len, vol, pan) < 0) {
            return 0;
        }
        fn_803C3F10(adxb->adxpd, adxb->f14, adxb->f1c);
        fn_803C3EEC(adxb->adxpd, (s32 *)vol, (s32 *)pan);
        fn_803BC4F4(hdr, len, &adxb->f20, &adxb->f24, &adxb->f26, &adxb->f28, &adxb->f2c, &adxb->f30,
                    &adxb->f34);
        fn_803BC374(hdr, len, &adxb->fc0, adxb->fc4, &adxb->fd4, adxb->fd6);
        adxb->f98 = 0;
    }
    adxb->f50 = adxb->nch;
    adxb->f54 = adxb->blklen;
    adxb->f58 = adxb->f10;
    adxb->f5c = (s16 *)adxb->f3c;
    adxb->f60 = adxb->f40;
    adxb->f64 = adxb->f44;
    adxb->f8c = 0;
    return hdrlen;
}

// lbl_80514F24: skg name
static const char lbl_80514F24[] = "CRI-MW";

void fn_803BB7F8(ADXB adxb) {
    void *adxpd;

    if (adxb != NULL) {
        adxpd = adxb->adxpd;
        adxb->adxpd = NULL;
        fn_803C3E64(adxpd);
        memset(adxb, 0, sizeof(AdxbObj));
        adxb->used = 0;
    }
}

static void fn_803BBA14(ADXB adxb, s32 id, s32 n);
static s32 fn_803BBA30(ADXB adxb, s32 *a, s32 *b, s32 *c);

ADXB fn_803BB84C(s32 a, s32 b, s32 c, s32 d) {
    ADXB adxb;
    s32 i;

    for (i = 0; i < 16; i++) {
        if (lbl_805A6F6C[i].used == 0) {
            break;
        }
    }
    if (i == 16) {
        return NULL;
    }
    adxb = &lbl_805A6F6C[i];
    memset(adxb, 0, sizeof(AdxbObj));
    adxb->used = 1;
    adxb->adxpd = fn_803C3F40();
    if (adxb->adxpd == NULL) {
        fn_803BB7F8(adxb);
        return NULL;
    }
    adxb->f38 = a;
    adxb->f3c = b;
    adxb->f40 = c;
    adxb->f44 = d;
    adxb->f78 = (s32 (*)(void *, s32 *, s32 *, s32 *))fn_803BBA30;
    adxb->f7c = adxb;
    adxb->f80 = (void (*)(void *, s32, s32))fn_803BBA14;
    adxb->f84 = adxb;
    adxb->fc0 = 0;
    adxb->fd4 = 0;
    adxb->fd6[0] = -0x80;
    adxb->fd6[1] = -0x80;
    memset(adxb->fc4, 0, sizeof(adxb->fc4));
    return adxb;
}

static void fn_803BBA14(ADXB adxb, s32 id, s32 n) {
    adxb->f8c += n;
    adxb->f88 += n;
}

static s32 fn_803BBA30(ADXB adxb, s32 *a, s32 *b, s32 *c) {
    *a = adxb->f8c;
    *b = adxb->f40 - adxb->f8c;
    *c = adxb->f18 - adxb->f88;
    return adxb->f3c;
}

void fn_803BBA60(void) {
    fn_803C4098();
    lbl_805A6F48++;
    memset(lbl_805A6F6C, 0, sizeof(lbl_805A6F6C));
    lbl_805A6F68 = 0;
}

s32 fn_803BBAB4(void) {
    return lbl_805A6F68;
}
