/* Dolphin SDK OS: the fatal error screen.
 *
 * OSFatal stops everything (scheduler, audio, VI callbacks, EXI), gives the reset functions up
 * to a second to finish, and then continues on a fresh stack at the top of the arena (the
 * "fiber" switch), where Halt loads the IPL font, paints the whole frame buffer in the
 * background colour, prints the message in the foreground colour and halts the CPU.
 *
 * The VI calls are still unnamed in the binary: fn_8037D9DC is VIInit,
 * fn_8037F094 VISetBlack, fn_8037EEF0 VIFlush, fn_8037D6A8/fn_8037D6EC
 * VISetPreRetraceCallback/VISetPostRetraceCallback, fn_8037F110 VIGetRetraceCount,
 * fn_8037F020 VISetNextFrameBuffer, fn_8037E354 VIConfigure, fn_8037EB5C VIConfigurePan
 * (AISetStreamVolLeft/Right and GXAbortFrame have their names in symbols.txt; until wave 54 this
 * file called them by their old placeholders, which no longer link). fn_80374690 is OSLoadFont and
 * fn_8037490C OSGetFontTexel. ScreenReport matches since wave 57 (last paragraph); before that its
 * size, frame and instruction sequence were right (the pixel offset needs its own local, n), but
 * the register allocation differed: retail colours xfb with the other parameters (r26) and the
 * line pointer late (r19), the source of waves 40-56 gave the pointer r30 next to xpos and xfb r17. Measured without effect (wave 40, some
 * 200 compiled variants): the pointer declared at every position or in a block, void pointer,
 * byte pointer and u32 spellings of xfb and the pointer, dead early assignments, every order of the line-start, pixel
 * offset, texel value and parity expressions, and the loop shapes of earlier waves. Computing the
 * pointer from xpos per character is not strength-reduced (retail's source steps the pointer),
 * an offset instead of a pointer keeps xfb in r26 but adds the address arithmetic, and inline
 * helpers for the clear or the glyph loops are worse. Wave 42: `#pragma opt_propagation off`
 * (alone and with six declaration orders) renumbers every register (245 rows;
 * probes/dolphin_os_OSFatal_W42.py). Wave 43 (probes/dolphin_os_OSFatal_W43.py, 86 rows to
 * start from): the line start formed from a copy of xfb, as an index expression, shifted or with
 * x first, the pointer step written as a sum, after xpos's or as two steps, xfb as a u8 *
 * parameter, the clear loop with an index (and a counter) of its own, and `register` on xfb, the
 * pointer, the parameters or xpos and i all leave 86 rows or give more (87 to 130); retail keeps
 * the clear loop's row offset in r5 where this source has r18.
 *
 * Wave 47: ScreenClear and RGB2YUV are `static inline`, so they are no longer emitted out of line
 * as well (retail has only the four functions; .text is now retail's size, and Halt still
 * matches). The .bss (16 bytes short) and .sdata (4) differences are trailing alignment that the
 * next units' sections should absorb. ScreenReport, read with a GC/1.2.5n allocator trace (the
 * same simplify/colour algorithm as GC/2.7, K = 29): the line pointer has the most neighbours of
 * any value because it is live across the unrolled image-clear loop, so it is coloured second
 * (r30) and xfb, with the lowest spill cost, is pushed by cost (r17). A replay of the graph with
 * the pointer's edges to the clear loop's temporaries removed gives retail's colouring except
 * the pointer (r18 for r19) and xfbH - 24 (r17 for r16): retail's pointer is very probably not
 * live across the clear loop. No source shape for that was found yet.
 *
 * Wave 49: the build settings are right. Compiled with GC/1.1, 1.1p1, 1.2.5, 1.3, 1.3.2 and 2.0,
 * and with -O4,s, -O3, -O2, -inline off/deferred, -fp_contract off, peephole or scheduling off,
 * only GC/1.2.5n with this library's flags gives Halt, OSFatal and ConfigureVideo exactly (1.2.5 and
 * 1.1 miss Halt by two rows) and ScreenReport's 86 rows (every other version 250 or more). The 86
 * rows are register-only (the register-blind rows are scheduling that follows the registers). A
 * full what-if map of the clear loop (build/t/clrwant.py in the s1 worktree) shows retail's clear
 * loop is this one with every temporary one volatile register higher, because retail colours the
 * 24 * (i / 8) induction value early (r5): the replay gives exactly that when the induction value
 * has an index above the unrolled temporaries (the late copy v191 made at counter-loop conversion
 * survives, not the early v73 it is coalesced into; retail also initialises it after the counter,
 * li r4,0 then li r5,0). With that and the pointer's degree 12 lower, nine wanted registers still
 * differ (the pointer r17). No degree, cost or index change of single nodes or pairs gives
 * retail. Measured without effect (probes/dolphin_os_OSFatal_W49*.py): seven spellings of j and
 * seven store orders crossed (all identical code), split and rewritten forms of j (j = i % 8;
 * j += 24 * (i / 8) keeps the registers and makes the code register-blind closer, 87 rows), do,
 * while, goto and != forms of the clear loop, a block-scoped counter, i++ and i += 1, pointer
 * stores, and the type mutator on every local (int image[] gives 88).
 *
 * Wave 49, round 2 (tools/colsim.py on the GC/1.2.5n trace, retail map in build/t/want.txt of the
 * s1 worktree): no single change; --greedy 8 --neighbours --costs stops at 4 of 69 registers wrong
 * after four renumberings: the induction value v73 to ~143 (among the last unrolled temporaries),
 * the clear loop's sixth address temporary v62 to ~130, the line pointer v44 to just above xfb (the
 * lowest index after the first parameter) and v112 to ~115; xfb (r17 for r26), the pointer and two
 * clear-loop temporaries stay wrong, and no further change of any kind helps. Source forms meant to
 * make 24 * (i / 8) a late back-end temporary all compile to this function's code unchanged: the
 * term written inside each store's address (four orders), a macro, an inline function returning
 * the index, casts to s32, shift/add spellings, and the pointer declared last; an inline function
 * returning a row pointer, a u16 cast and the shift/add forms that change the code are 151 to 293
 * rows. The line restart written as for(;;), do-while or while loops instead of the label gives
 * identical code or more rows (92-117), so xfb's spill cost is not a loop-weighting matter of the
 * restart. Probes: probes/dolphin_os_OSFatal_W49e.py to W49g.py.
 *
 * Wave 52 (agent S1; tools/autowant.py now builds the full want map on 1.2.5n,
 * build/autowant_ScreenReport.txt): 35 of 119 colours wrong. colsim --greedy 5 --neighbours
 * --costs gives the same path as wave 49 and stops at 4 wrong: the induction value v73 (LI 0,
 * with the counter-loop copy v191 coalesced into it) to ~143, the sixth clear-loop address v62 to
 * ~130, the line pointer v44 to 32.3 (between xfb and xfbW: no source form) and v112 to ~115;
 * xfb, the pointer, v112 and v116 stay wrong. Inline-result shapes (reverb_std's wave 52 lever)
 * change nothing that matters: the line start, the texel, the luma value, the row index (clear,
 * glyph or both), the font call, the width step and the line offset as inline functions keep xfb
 * cost-pushed (r17) and the pointer r30 (35-37 wrong, 86-103 rows;
 * probes/dolphin_os_OSFatal_W52S1*.py).
 *
 * Wave 53 (agent S1, probes/dolphin_os_OSFatal_W53S1.py; 86 rows to start from): the reverbs'
 * closing lever (an inline result reading through a const pointer) does not carry over: the line
 * start as LineStart(&y, ...) 100 rows, the luma as Luma(&yuv) 102, the clear loop in an inline
 * taking image 110 or with block-local counters 130; the clear stores chained 123 (j+16 first:
 * 86, identical), the two restart compares the other way round 87/88, and opt_lifetimes,
 * opt_propagation, opt_common_subs, opt_loop_invariants or opt_strength_reduction off for this
 * function alone 105 to 315. autowant --greedy 6 still gives wave 52's chain and stops at 4
 * wrong (xfb r17, the pointer, v112, v116): xfb is cost-pushed (cost 17, degree 136, against
 * xfbH - 24 with cost 17 and degree 135), which no renumbering or single cost change undoes.
 *
 * Wave 54 (agent S1, probes/dolphin_os_OSFatal_W54S1.py; 86 rows). The data is ready: flipped to
 * Matching, the link's main.dol differs from retail only inside ScreenReport (0x80373390 to
 * 0x8037376C), so the .bss (-16) and .sdata (-4) gaps are alignment padding the next units absorb.
 * The spill-cost tie, replayed: at the first stall xfb and xfbH - 24 both have cost 17 and 49
 * neighbours left, and the tie goes to the higher index (xfbH - 24, r16, as in retail); after it ten
 * clear-loop values sit at exactly 29 neighbours (K) and xfb, cheapest, is cost-pushed again (r17).
 * Retail's colours need a different PASS GROUPING, not a tie: the line pointer pushed in one pass
 * with the glyph row counter (also the zero), xfbW, xfbW - 48, image and the two magic numbers (r20..r25,
 * pointer r19), and only then xfb, yuv, x, y, leading and xpos together (r26..r31). The pointer
 * and xpos have the same neighbours but one (the line offset), so that grouping needs the pointer
 * at least one neighbour below the parameters and xpos one above them at that pass, which the
 * same instruction stream cannot give (both are live from the line start to the line end, the
 * parameters everywhere). Replays of degree -2..+2 on any one node or two nodes, cost changes of
 * -3..+100 on any node, any single edge removed, and those combined with the induction value
 * renumbered: 5 saved registers wrong at best. Source forms (all 86 rows, identical code): const on
 * each parameter and on all of them, leading as u32, the newline branch's two statements
 * swapped, a byte pointer local for the two parity stores (top, first or block-scoped); 100
 * rows: identity inlines through a const pointer on the font call's result, on width, on xpos's
 * start and on xfb, and opt_dead_assignments off before the closing brace; 247-265 rows:
 * opt_lifetimes with opt_propagation off, and opt_lifetimes off with const leading or the parity
 * pointer.
 *
 * Wave 55 (agent S1; probes/dolphin_os_OSFatal_W55S1*.py; still 86 rows, data re-checked: flipped,
 * main.dol differs from retail in 91 words, all inside ScreenReport). WHAT RETAIL'S GRAPH NEEDS,
 * found by replaying the traced graph with nodes REMOVED (not only renumbered): retail's colouring
 * comes out EXACTLY (0 of 121 wrong) when (1) the clear loop's 24 * (i / 8) induction value is one
 * node with its own late index: this compiler makes it as `LI v73,0` in the preheader plus a copy
 * `MR v191,v73` at counter-loop conversion and merges v191 (higher index) into v73, so v73 keeps a
 * low index and v191 stays behind as a dead neighbour of every clear-loop temporary; that one extra
 * neighbour is what leaves ten of them at exactly K = 29 and gets xfb cost-pushed (r17). Retail's
 * order `li r4,0; li r5,0` (counter first, induction after, no copy) is that single-node form; and
 * (2) the line pointer is declared BEFORE i (its index above i's; ptr, i, xpos, j, k, texel, n and
 * ~1700 other orders work). Either alone changes nothing (12 or 35 wrong), which is why no single
 * probe ever moved. Removing another dead neighbour instead (string's v39, the zero's v84) also
 * works, but only with the induction's index moved above the unrolled temporaries too.
 * Not reached from source: in a micro harness (the clear loop alone, GC/1.2.5n, Dolphin flags) 40
 * spellings of the loop (index forms, casts, block locals, do/while, explicit pointer, store forms,
 * a zero local, a variable start, register, nested store loops) and 12 optimizer pragmas
 * (opt_strength_reduction_strict, unroll counts, propagation, common_subs, lifetimes, ...) all give
 * either the LI+MR pair or other code; forms without the pair (the row as `j = i / 8; j *= 24`,
 * `(i / 8) * 24` in its own statement, signed i) reduce i / 8 instead of 24 * (i / 8) and add a
 * mulli (93-95 instructions for 92). Also measured: xfb as the stepped line pointer with a local
 * base (74 rows but one extra copy; the base is then cost-pushed instead). Every earlier probe
 * table re-run with the pointer declared first: 101 rows or more.
 *
 * Wave 56 (agent S1; probes/dolphin_os_OSFatal_W56S1.py; still 86 rows). WHERE THE COPY COMES
 * FROM, traced in mwcceppc (GC/1.2.5n): not counter-loop conversion but the SECOND value-numbering
 * pass. Strength reduction gives 24 * (i / 8) the first new register (v191) and, because the
 * i / 8 induction starts with an LI, puts `LI v191,0` right after `LI v73,0`. Value numbering
 * (LI handler 0x51EB60) tries to reuse a constant only for a destination in [first @-temp register,
 * register counter after code generation] (0x5882DA / 0x5882E2, set at 0x4C1980 / 0x4C17C0), and
 * the first strength-reduced register IS that upper bound, so `LI v191,0` becomes `MR v191,v73`
 * (v73, the front end's @-temp for i / 8, is in range; named locals such as i are never reused).
 * The loop tree puts the clear loop first (children sorted by header block), so it always gets
 * the bound. PROOF: the pointer declared first plus a debugger patch that only makes v73's LI
 * immediate unequal before that pass compiles ScreenReport to retail's 247 instructions and, linked
 * with the unit flipped to Matching, gives main.dol: OK (data and sections included). So this
 * unit links the moment the clear loop's product is not that first register. The only source
 * lever found: a second product of i / 8 with another multiplier, processed first, takes the
 * bound and the dead copy is gone (micro harness: `d = 3 * (i / 8);` before j gives
 * `li i,0; li iv,0` with i in r4, the induction in r5, as retail) - but the front end deletes the
 * dead product unless opt_dead_assignments is off, which this compiler reads once per function
 * and which keeps other dead induction starts, renumbering the whole function (113 rows for the
 * pragma alone, 187-197 with the product; k as the target 197, a new local 187 wherever declared;
 * the pragma scoped round the loop only: no effect). Reads of the dead value that the front end
 * folds (k - k, k * 0, k & 0, k ^ k as the glyph loop's start) do not keep it.
 *
 * Wave 57 (agent S1; probes/dolphin_os_OSFatal_W57S1.py): MATCHED, main.dol: OK. Strength
 * reduction takes a loop's inductions in list order, i before the front end's i / 8 induction, and
 * each induction's products in use order (a mulli, a left shift by 15 or less, or an indexed
 * access off an invariant base); the first product found gets the register value numbering may
 * turn into a copy. i had no such use, so 24 * (i / 8) got it. The statement `i * 3;` in the clear
 * loop gives i one: the front end keeps an expression statement (it deletes dead assignments, but
 * not this), strength reduction gives the product the first new register, the product's copy,
 * increment and start are deleted as dead right after, and 24 * (i / 8) gets the next register and
 * keeps `li r5,0` with its own late index. With the line pointer declared before i that is 0 rows,
 * and the unit links (its data needed nothing more). Also 0: `i * 2;`, `i << 1;`, `i * 3;` after
 * the three stores, and `j = (i * 3, 24 * (i / 8) + (i % 8));`. Products of i / 8 instead
 * (3 *, 16 *, << 1) leave a dead temporary in each of the eight unrolled copies: 152 rows (202
 * after the stores); `if (3 * (i / 8)) {}` 101 (deleted); `(void)(i * 3);` 101 (made an induction
 * of its own, step 24, and the copy stays). Not it (all with the pointer first): dead chains
 * `d = 3 * (i / 8); e = d;` (also via k, n, texel, three steps or `e = d + 1`) are deleted whole
 * by the front end (101-113 rows, the extra rows from the new locals alone); `d += 3 * (i / 8)`
 * stays in the code (267 instructions); the row as a named local (r = i / 8, before or after i, or
 * k, n, texel, j) 101-173; and in a micro harness of the clear loop the row computed by inline
 * helpers (five shapes) and a start set before the loop or from a parameter keep the copy or are
 * not unrolled; conditions other than i < 24 and i <= 23 (i * 3 < 72, i != 24, a second counter)
 * are not unrolled at all. */
#include <dolphin/os.h>

/* The colour conversion keeps separate multiplies and adds (no fused multiply-add). */
#pragma fp_contract off

void *memmove(void *dst, const void *src, unsigned long n);
unsigned long strlen(const char *s);

volatile u16 __VIRegs[] : 0xCC002000;
volatile u32 __EXIRegs[] : 0xCC006800;

u32 __OSBusClock : 0x800000F8;
#define OS_TIMER_CLOCK (__OSBusClock / 4)
#define OSMillisecondsToTicks(msec) ((msec) * (OS_TIMER_CLOCK / 1000))

#define VI_NTSC 0
#define VI_PAL 1
#define VI_MPAL 2
#define VI_EURGB60 5

#define VI_TVMODE_NTSC_INT 0
#define VI_TVMODE_NTSC_PROG 2
#define VI_TVMODE_PAL_INT 4
#define VI_TVMODE_EURGB60_INT 20

#define VI_XFBMODE_SF 0
#define VI_XFBMODE_DF 1

#define OS_INTERRUPTMASK_PI_VI 0x00000080
#define DECREMENTER_EXCEPTION 8

typedef struct GXColor {
    u8 r;
    u8 g;
    u8 b;
    u8 a;
} GXColor;

typedef struct GXRenderModeObj {
    s32 viTVmode;
    u16 fbWidth;
    u16 efbHeight;
    u16 xfbHeight;
    u16 viXOrigin;
    u16 viYOrigin;
    u16 viWidth;
    u16 viHeight;
    s32 xFBmode;
    u8 field_rendering;
    u8 aa;
    u8 sample_pattern[12][2];
    u8 vfilter[7];
} GXRenderModeObj;

/* Only the field this file reads. */
typedef struct OSFontHeader {
    u16 fontType;
    u16 firstChar;
    u16 lastChar;
    u16 invalChar;
    u16 ascent;
    u16 descent;
    u16 width;
    u16 leading;
} OSFontHeader;

typedef struct OSBootInfo {
    u8 diskID[0x20];
    u32 magic;
    u32 version;
    u32 memorySize;
    u32 consoleType;
    void *arenaLo;
    void *arenaHi;
    void *FSTLocation;
    u32 FSTMaxLength;
} OSBootInfo;

typedef struct OSFatalParam {
    GXColor fg;
    GXColor bg;
    const char *msg;
} OSFatalParam;

typedef void (*VIRetraceCallback)(u32 retraceCount);
typedef void (*EXICallback)(s32 chan, OSContext *context);

void fn_8037D9DC(void);
void fn_8037F094(BOOL black);
void fn_8037EEF0(void);
VIRetraceCallback fn_8037D6A8(VIRetraceCallback callback);
VIRetraceCallback fn_8037D6EC(VIRetraceCallback callback);
u32 fn_8037F110(void);
void fn_8037F020(void *fb);
void fn_8037E354(const GXRenderModeObj *rm);
void fn_8037EB5C(u16 xOrg, u16 yOrg, u16 width, u16 height);
u32 VIGetTvFormat(void);
void AISetStreamVolLeft(u8 volume);
void AISetStreamVolRight(u8 volume);
EXICallback EXISetExiCallback(s32 chan, EXICallback callback);
BOOL EXILock(s32 chan, u32 dev, EXICallback unlockedCallback);
BOOL EXIUnlock(s32 chan);
BOOL EXIDeselect(s32 chan);
BOOL EXISync(s32 chan);
void GXAbortFrame(void);
void OSSwitchFiber(u32 pc, u32 newsp);
u32 fn_80374690(OSFontHeader *fontData, void *temp);
char *fn_8037490C(char *string, void *image, s32 pos, s32 stride, s32 *width);
void __OSStopAudioSystem(void);
u32 __OSUnmaskInterrupts(u32 mask);
BOOL __OSCallResetFunctions(BOOL final);
void OSDefaultExceptionHandler(__OSException exception, OSContext *context);
void *OSAllocFromArenaLo(u32 size, u32 align);
void OSSetArenaLo(void *addr);
void OSSetArenaHi(void *addr);
void *OSGetArenaLo(void);
void *OSGetArenaHi(void);

static OSFatalParam FatalParam;
static OSContext FatalContext;

/* Fills a YUY2 frame buffer (two pixels per Y-Cb-Y-Cr word) with one colour. */
static inline void ScreenClear(void *xfb, u16 xfbW, u16 xfbH, GXColor yuv) {
    int i;
    int j;
    u8 *ptr;

    ptr = (u8 *)xfb;
    for (i = 0; i < xfbH; i++) {
        for (j = 0; j < xfbW; j += 2) {
            *ptr++ = yuv.r;
            *ptr++ = yuv.g;
            *ptr++ = yuv.r;
            *ptr++ = yuv.b;
        }
    }
}

/* Draws `string` with the IPL font into a YUY2 frame buffer, starting at (x, y). */
static void ScreenReport(void *xfb, u16 xfbW, u16 xfbH, GXColor yuv, s32 x, s32 y, s32 leading,
                         char *string) {
    /* The declaration order steers the register allocation: the line pointer must come before i
     * (wave 55). */
    u8 *ptr;
    u32 i;
    s32 xpos;
    u32 j;
    u32 k;
    u32 texel;
    s32 width;
    u32 n;
    u32 image[24 / 8 * 24];
    /* Never used: each still takes a stack slot below image with this compiler. */
    s32 unused0;
    s32 unused1;

next:
    if (xfbH - 24 < y) {
        return;
    }
    ptr = (u8 *)xfb + (y * xfbW + x) * 2;
    xpos = x;
    while (*string != '\0') {
        if (*string == '\n') {
            ++string;
            y += leading;
            goto next;
        }
        if (xfbW - 48 < xpos) {
            y += leading;
            goto next;
        }

        for (i = 0; i < 24; ++i) {
            /* A statement with no effect (no instruction is left of it), kept only for the
             * register allocation (wave 57): the front end keeps the product, strength reduction
             * gives it its first new register and then deletes it, so 24 * (i / 8) below gets
             * the next register and keeps its own `li` instead of a copy of a zero. */
            i * 3;
            j = 24 * (i / 8) + (i % 8);
            image[j + 0] = 0;
            image[j + 8] = 0;
            image[j + 16] = 0;
        }
        string = fn_8037490C(string, image, 0, 6, &width);

        for (i = 0; i < 24; ++i) {
            j = 24 * (i / 8) + (i % 8);
            for (k = 0; k < 24; ++k) {
                texel = (image[j + 8 * (k / 8)] >> (4 * (7 - (k % 8)))) & 0xF;
                if (texel != 0) {
                    n = (i * xfbW + k) * 2;
                    ptr[n] = (u8)(16 + (s32)(yuv.r * (texel * 239)) / 255 / 15);
                    if ((xpos + k) % 2) {
                        ptr[n - 1] = yuv.g;
                        ptr[n + 1] = yuv.b;
                    } else {
                        ptr[n - 1] = yuv.b;
                        ptr[n + 1] = yuv.g;
                    }
                }
            }
        }
        ptr += width * 2;
        xpos += width;
    }
}

static void ConfigureVideo(u16 xfbWidth, u16 xfbHeight) {
    GXRenderModeObj mode;

    mode.fbWidth = xfbWidth;
    mode.efbHeight = 480;
    mode.xfbHeight = xfbHeight;
    mode.viXOrigin = 40;
    mode.viWidth = 640;
    mode.viHeight = xfbHeight;

    switch (VIGetTvFormat()) {
    case VI_NTSC:
    case VI_MPAL:
        if (__VIRegs[54] & 1) {
            mode.viTVmode = VI_TVMODE_NTSC_PROG;
            mode.viYOrigin = 0;
            mode.xFBmode = VI_XFBMODE_SF;
        } else {
            mode.viTVmode = VI_TVMODE_NTSC_INT;
            mode.viYOrigin = 0;
            mode.xFBmode = VI_XFBMODE_DF;
        }
        break;
    case VI_EURGB60:
        mode.viTVmode = VI_TVMODE_EURGB60_INT;
        mode.viYOrigin = 0;
        mode.xFBmode = VI_XFBMODE_DF;
        break;
    case VI_PAL:
        mode.viTVmode = VI_TVMODE_PAL_INT;
        mode.viYOrigin = 47;
        mode.xFBmode = VI_XFBMODE_DF;
        break;
    }

    fn_8037E354(&mode);
    fn_8037EB5C(0, 0, 640, 480);
}

#define CLAMP(x, lo, hi) ((x) > (hi) ? (hi) : ((x) < (lo) ? (lo) : (x)))

/* ITU-R BT.601 conversion with rounding and range clamping. */
static inline GXColor RGB2YUV(GXColor rgb) {
    f32 Y;
    f32 Cb;
    f32 Cr;
    GXColor yuv;

    Y = 0.257f * rgb.r + 0.504f * rgb.g + 0.098f * rgb.b + 16.0f + 0.5f;
    Cb = -0.148f * rgb.r - 0.291f * rgb.g + 0.439f * rgb.b + 128.0f + 0.5f;
    Cr = 0.439f * rgb.r - 0.368f * rgb.g - 0.071f * rgb.b + 128.0f + 0.5f;

    yuv.r = (u8)CLAMP(Y, 16.0f, 235.0f);
    yuv.g = (u8)CLAMP(Cb, 16.0f, 240.0f);
    yuv.b = (u8)CLAMP(Cr, 16.0f, 240.0f);
    yuv.a = 0;
    return yuv;
}

static void Halt(void);

void OSFatal(GXColor fg, GXColor bg, const char *msg) {
    OSBootInfo *bootInfo = (OSBootInfo *)OSPhysicalToCached(0);
    u32 count;
    OSTime t;

    OSDisableInterrupts();
    OSDisableScheduler();
    OSClearContext(&FatalContext);
    OSSetCurrentContext(&FatalContext);
    __OSStopAudioSystem();
    AISetStreamVolLeft(0);
    AISetStreamVolRight(0);

    fn_8037D9DC();
    __OSUnmaskInterrupts(OS_INTERRUPTMASK_PI_VI);
    fn_8037F094(TRUE);
    fn_8037EEF0();
    fn_8037D6A8(NULL);
    fn_8037D6EC(NULL);
    OSEnableInterrupts();
    count = fn_8037F110();
    while ((s32)fn_8037F110() - (s32)count < 1) {
    }

    /* Give the reset functions up to a second. */
    t = OSGetTime();
    while (!__OSCallResetFunctions(FALSE) && OSGetTime() - t < OSMillisecondsToTicks(1000)) {
    }
    OSDisableInterrupts();
    __OSCallResetFunctions(TRUE);

    EXISetExiCallback(0, NULL);
    EXISetExiCallback(2, NULL);
    while (!EXILock(0, 1, NULL)) {
        EXISync(0);
        EXIDeselect(0);
        EXIUnlock(0);
    }
    EXIUnlock(0);
    while ((__EXIRegs[3] & 1) == 1) {
    }

    __OSSetExceptionHandler(DECREMENTER_EXCEPTION, OSDefaultExceptionHandler);
    GXAbortFrame();
    OSSetArenaLo((void *)0x81400000);
    OSSetArenaHi(bootInfo->FSTLocation);

    FatalParam.fg = fg;
    FatalParam.bg = bg;
    FatalParam.msg = msg;
    OSSwitchFiber((u32)Halt, (u32)OSGetArenaHi());
}

static void Halt(void) {
    u32 count;
    OSFontHeader *fontData;
    u8 *xfb;
    u32 len;
    OSFatalParam *fp;

    OSEnableInterrupts();
    fp = &FatalParam;
    len = strlen(fp->msg) + 1;
    fp->msg = memmove(OSAllocFromArenaLo(len, 32), fp->msg, len);

    fontData = (OSFontHeader *)OSAllocFromArenaLo(0xA1004, 32);
    fn_80374690(fontData, OSGetArenaLo());

    xfb = (u8 *)OSAllocFromArenaLo(640 * 480 * 2, 32);
    ScreenClear(xfb, 640, 480, RGB2YUV(fp->bg));
    fn_8037F020(xfb);
    ConfigureVideo(640, 480);
    fn_8037EEF0();
    count = fn_8037F110();
    while ((s32)fn_8037F110() - (s32)count < 2) {
    }

    ScreenReport(xfb, 640, 480, RGB2YUV(fp->fg), 48, 100, fontData->leading, (char *)fp->msg);
    DCFlushRange(xfb, 640 * 480 * 2);
    fn_8037F094(FALSE);
    fn_8037EEF0();
    count = fn_8037F110();
    while ((s32)fn_8037F110() - (s32)count < 1) {
    }

    OSDisableInterrupts();
    OSReport("%s\n", fp->msg);
    PPCHalt();
}
