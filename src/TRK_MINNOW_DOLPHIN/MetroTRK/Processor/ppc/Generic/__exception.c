/* MetroTRK's exception vector table (gTRKInterruptVectorTable up to gTRKInterruptVectorTableEnd,
 * .init 0x800034AC-0x800053E0).
 *
 * __TRK_copy_vectors (dolphin_trk.c) copies 0x100 bytes from gTRKInterruptVectorTable + offset
 * over each low-memory exception vector the OS leaves to the debugger, so the table is an image
 * of the vector area: one 0x100-byte slot per exception offset, the vector's code at the start of
 * its slot and zeros after it. The slot at offset 0, which is no vector, holds the nub's banner.
 * Every vector parks r2-r4 in SPRG1-SPRG3, takes SRR0 into r2 and SRR1 into r4, and returns from
 * the interrupt into TRKInterruptHandler (targimpl.c) with the vector's offset in r3 and the MMU
 * on (MSR IR and DR, 0x30). The reset vector branches to __TRK_reset; the machine check first
 * invalidates the instruction block at SRR0 and the data block at DAR; the 603e's three TLB miss
 * vectors (0x1000-0x1200) first leave the temporary registers (MSR TGPR) if they are in use; the
 * performance monitor vector at 0xF00 branches over the AltiVec unavailable vector at 0xF20.
 * Offsets 0xA00, 0xB00, 0x1500 and 0x1800-0x1B00 have no vector.
 *
 * Hand-written assembly in the original, so kept as an asm function (CONTRIBUTING.md): no
 * compiler prologue or epilogue, every vector ends in rfi, the code stands at fixed 0x100-byte
 * offsets with zero fill between, it works on the supervisor registers (SPRG1-3, SRR0/1, DAR)
 * directly, and the table's two names are bare labels at its ends (retail's symbols, and dtk's
 * TRK signatures, have gTRKInterruptVectorTable as a label, not an object). It is a unit of its
 * own in .init: mem_TRK's TRK_memset/TRK_memcpy end at 0x800034AC and dolphin_trk's __TRK_reset
 * starts at 0x800053E0, none of the units linked between those two (targimpl, targsupp,
 * mpc_7xx_603e) has an .init piece, and dtk's link order puts the table right after
 * mpc_7xx_603e; the file takes the name of MetroTRK's exception vector module.
 *
 * GC/2.7's inline assembler has no data, fill or alignment directive: opword, which places one
 * word, is all it offers. So the banner is written as words of four characters each, the zero
 * fill between the vectors as zero words, and the two labels are entry points of the function
 * (TRKInterruptVectors is this file's own name for it). */
#include <TRK_MINNOW_DOLPHIN/trk.h>

/* targimpl.h declares the table as an array for its user; an entry point has to be declared as a
 * function, so this file declares the names it needs itself rather than include that header. */
void TRKInterruptHandler(void);
void gTRKInterruptVectorTable(void);
void gTRKInterruptVectorTableEnd(void);

/* Zero words of fill. */
#define ZERO_1 opword 0
#define ZERO_2 ZERO_1; ZERO_1
#define ZERO_4 ZERO_2; ZERO_2
#define ZERO_8 ZERO_4; ZERO_4
#define ZERO_16 ZERO_8; ZERO_8
#define ZERO_32 ZERO_16; ZERO_16
#define ZERO_64 ZERO_32; ZERO_32

/* The rest of a slot behind a vector of 13 instructions (51 words), and an unused slot. */
#define SLOT_REST ZERO_32; ZERO_16; ZERO_2; ZERO_1
#define SLOT_EMPTY ZERO_64

/* The body every vector ends with: hands the exception to TRKInterruptHandler. */
#define TRK_VECTOR(offset)                                                                         \
    mtsprg1 r2;                                                                                    \
    mtsprg2 r3;                                                                                    \
    mtsprg3 r4;                                                                                    \
    mfsrr0 r2;                                                                                     \
    mfsrr1 r4;                                                                                     \
    mfmsr r3;                                                                                      \
    ori r3, r3, 0x30;                                                                              \
    mtsrr1 r3;                                                                                     \
    lis r3, TRKInterruptHandler@h;                                                                 \
    ori r3, r3, TRKInterruptHandler@l;                                                             \
    mtsrr0 r3;                                                                                     \
    li r3, offset;                                                                                 \
    rfi

__declspec(section ".init") asm void TRKInterruptVectors(void) {
    nofralloc
    entry gTRKInterruptVectorTable

    /* 0x000: the banner, "Metrowerks Target Resident Kernel for PowerPC" */
    opword 'Metr'; opword 'ower'; opword 'ks T'; opword 'arge'
    opword 't Re'; opword 'side'; opword 'nt K'; opword 'erne'
    opword 'l fo'; opword 'r Po'; opword 'werP'; opword 'C\0\0\0'
    ZERO_32; ZERO_16; ZERO_4

    /* 0x100: system reset */
    b __TRK_reset
    ZERO_32; ZERO_16; ZERO_8; ZERO_4; ZERO_2; ZERO_1

    /* 0x200: machine check */
    mtsprg1 r2
    mfsrr0 r2
    icbi 0, r2
    mfdar r2
    dcbi 0, r2
    mfsprg1 r2
    TRK_VECTOR(0x200)
    ZERO_32; ZERO_8; ZERO_4; ZERO_1

    /* 0x300: DSI */
    TRK_VECTOR(0x300)
    SLOT_REST

    /* 0x400: ISI */
    TRK_VECTOR(0x400)
    SLOT_REST

    /* 0x500: external interrupt */
    TRK_VECTOR(0x500)
    SLOT_REST

    /* 0x600: alignment */
    TRK_VECTOR(0x600)
    SLOT_REST

    /* 0x700: program */
    TRK_VECTOR(0x700)
    SLOT_REST

    /* 0x800: floating-point unavailable */
    TRK_VECTOR(0x800)
    SLOT_REST

    /* 0x900: decrementer */
    TRK_VECTOR(0x900)
    SLOT_REST

    /* 0xA00, 0xB00: reserved */
    SLOT_EMPTY
    SLOT_EMPTY

    /* 0xC00: system call */
    TRK_VECTOR(0xC00)
    SLOT_REST

    /* 0xD00: trace */
    TRK_VECTOR(0xD00)
    SLOT_REST

    /* 0xE00: floating-point assist */
    TRK_VECTOR(0xE00)
    SLOT_REST

    /* 0xF00: performance monitor, past the AltiVec unavailable vector at 0xF20 */
    b performance_monitor
    ZERO_4; ZERO_2; ZERO_1
    TRK_VECTOR(0xF20)
performance_monitor:
    TRK_VECTOR(0xF00)
    ZERO_16; ZERO_8; ZERO_4; ZERO_2

    /* 0x1000: instruction TLB miss (603e) */
    mtsprg1 r2
    mfcr r2
    mtsprg2 r2
    mfmsr r2
    andis. r2, r2, 0x2
    beq itlb_real_registers
    mfmsr r2
    xoris r2, r2, 0x2
    sync
    mtmsr r2
    sync
    mtsprg1 r2
itlb_real_registers:
    mfsprg2 r2
    mtcrf 0xFF, r2
    mfsprg1 r2
    TRK_VECTOR(0x1000)
    ZERO_32; ZERO_4

    /* 0x1100: data load TLB miss (603e) */
    mtsprg1 r2
    mfcr r2
    mtsprg2 r2
    mfmsr r2
    andis. r2, r2, 0x2
    beq dltlb_real_registers
    mfmsr r2
    xoris r2, r2, 0x2
    sync
    mtmsr r2
    sync
    mtsprg1 r2
dltlb_real_registers:
    mfsprg2 r2
    mtcrf 0xFF, r2
    mfsprg1 r2
    TRK_VECTOR(0x1100)
    ZERO_32; ZERO_4

    /* 0x1200: data store TLB miss (603e) */
    mtsprg1 r2
    mfcr r2
    mtsprg2 r2
    mfmsr r2
    andis. r2, r2, 0x2
    beq dstlb_real_registers
    mfmsr r2
    xoris r2, r2, 0x2
    sync
    mtmsr r2
    sync
    mtsprg1 r2
dstlb_real_registers:
    mfsprg2 r2
    mtcrf 0xFF, r2
    mfsprg1 r2
    TRK_VECTOR(0x1200)
    ZERO_32; ZERO_4

    /* 0x1300: instruction address breakpoint */
    TRK_VECTOR(0x1300)
    SLOT_REST

    /* 0x1400: system management */
    TRK_VECTOR(0x1400)
    SLOT_REST

    /* 0x1500: reserved */
    SLOT_EMPTY

    /* 0x1600, 0x1700: processor specific */
    TRK_VECTOR(0x1600)
    SLOT_REST
    TRK_VECTOR(0x1700)
    SLOT_REST

    /* 0x1800-0x1B00: reserved */
    SLOT_EMPTY
    SLOT_EMPTY
    SLOT_EMPTY
    SLOT_EMPTY

    /* 0x1C00-0x1F00: processor specific */
    TRK_VECTOR(0x1C00)
    SLOT_REST
    TRK_VECTOR(0x1D00)
    SLOT_REST
    TRK_VECTOR(0x1E00)
    SLOT_REST
    TRK_VECTOR(0x1F00)

    entry gTRKInterruptVectorTableEnd
}
