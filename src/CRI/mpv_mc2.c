/* CRI MPV: the second set of motion-compensation routines, 0x803DFA6C..0x803E0CB4 (range c4,
 * wave 45; written wave 49).  fn_803DFA6C fills the two tables of motion-compensation routines
 * (lbl_805CA940 with the 8x8 chroma routines of mpv_mc.c, lbl_805CA920 with this file's 16x16
 * luma ones); the four routines after it copy or average a predicted luma block (half a pixel both
 * ways, half horizontally, half vertically, full pixel) into the macroblock's coefficient buffer,
 * whose rows 8..15 start 0x40 bytes further on (the i == 7 step).  .data: the jump table of
 * fn_803E0654's switch.  The next file starts at fn_803E0CB4 (range c5), whose .rodata begins on
 * an 8-byte boundary after this range's.
 *
 * LANGUAGE AND ASSEMBLY (see mpv_mc.c).  fn_803E0654 is a C function whose case bodies are asm
 * statements on register variables: the switch and its jump table, and the row loops of the
 * unaligned cases (for loops of 16 rows with the i == 7 step, which GC/2.7 unrolls by two around
 * the asm statement) are the compiler's; wave 49 reproduced it byte for byte that way.  The
 * other three routines have the same shape (a C loop of 16 rows round an asm row), but GC/2.7
 * gives their loop counter and index other registers than retail's in every framing tried (C or
 * asm loads of the arguments, an explicit count variable, split variables; the counter is coloured
 * before the arguments), so they are kept as function-level asm functions, byte for byte: the
 * owner's rule (wave 49) keeps a routine whose evidence points to assembly as an asm function
 * when no C or C-with-asm-statements form fits the hash.
 * Built with cflags_cri_mpv.  Status: Matching. */
#include "CRI/c4.h"

void fn_803DB088(MpvMcArgs *a);
void fn_803DA96C(MpvMcArgs *a);
void fn_803DAD58(MpvMcArgs *a);
void fn_803DA83C(MpvMcArgs *a);
void fn_803E0654(MpvMcArgs *a);
void fn_803DFD24(MpvMcArgs *a);
void fn_803E0194(MpvMcArgs *a);
void fn_803DFAF8(MpvMcArgs *a);

extern void *lbl_805CA920[8];
extern void *lbl_805CA940[8];

/* Fills the tables of motion-compensation routines, by prediction kind. */
void fn_803DFA6C(void) {
    lbl_805CA940[0] = fn_803DB088;
    lbl_805CA940[1] = fn_803DA96C;
    lbl_805CA940[2] = fn_803DAD58;
    lbl_805CA940[3] = fn_803DA83C;
    lbl_805CA940[4] = fn_803DB088;
    lbl_805CA940[5] = fn_803DA96C;
    lbl_805CA940[6] = fn_803DAD58;
    lbl_805CA940[7] = fn_803DAD58;
    lbl_805CA920[0] = fn_803E0654;
    lbl_805CA920[1] = fn_803DFD24;
    lbl_805CA920[2] = fn_803E0194;
    lbl_805CA920[3] = fn_803DFAF8;
    lbl_805CA920[4] = fn_803E0654;
    lbl_805CA920[5] = fn_803DFD24;
    lbl_805CA920[6] = fn_803E0194;
    lbl_805CA920[7] = fn_803E0194;
}

/* Luma, half a pixel both ways: each output byte is the rounded mean of four neighbours. */
asm void fn_803DFAF8(MpvMcArgs *a) {
    nofralloc
    stwu     r1, -0x40(r1)
    li       r7, 0x10
    li       r4, 0x0
    stmw     r21, 0x14(r1)
    lwz      r0, 0x20(r3)
    lwz      r5, 0x24(r3)
    lwz      r6, 0x28(r3)
    lwz      r3, 0x18(r3)
    mtctr    r7
L_803DFB1C:
    dcbt     r6, r0
    lbz      r11, 0x1(r6)
    lbz      r9, 0x2(r5)
    lbz      r8, 0x0(r6)
    lbz      r12, 0x1(r5)
    add      r7, r9, r11
    lbz      r22, 0x2(r6)
    add      r10, r12, r8
    lbz      r21, 0x3(r5)
    add      r8, r7, r22
    lbz      r28, 0x5(r6)
    addi     r23, r8, 0x2
    add      r24, r10, r11
    add      r8, r21, r22
    lbz      r11, 0x3(r6)
    add      r23, r12, r23
    lbz      r7, 0x6(r5)
    add      r10, r8, r11
    lbz      r26, 0x4(r5)
    addi     r10, r10, 0x2
    lbz      r22, 0x4(r6)
    lbz      r27, 0x5(r5)
    add      r8, r26, r11
    add      r10, r9, r10
    lbz      r25, 0x6(r6)
    add      r12, r27, r22
    add      r11, r7, r28
    add      r22, r8, r22
    lbz      r9, 0x0(r5)
    add      r12, r12, r28
    add      r11, r11, r25
    addi     r28, r11, 0x2
    lbz      r8, 0x7(r5)
    addi     r11, r22, 0x2
    addi     r22, r24, 0x2
    add      r11, r21, r11
    addi     r12, r12, 0x2
    add      r22, r9, r22
    rlwinm   r23, r23, 14, 8, 15
    rlwimi   r23, r22, 22, 0, 7
    add      r28, r27, r28
    rlwimi   r23, r10, 6, 16, 23
    lbz      r21, 0x7(r6)
    add      r10, r8, r25
    lbz      r9, 0x8(r5)
    add      r10, r10, r21
    lbz      r24, 0x8(r6)
    addi     r25, r10, 0x2
    add      r12, r26, r12
    add      r25, r7, r25
    add      r7, r9, r21
    rlwinm   r22, r28, 14, 8, 15
    lbz      r10, 0x9(r5)
    rlwimi   r22, r12, 22, 0, 7
    add      r7, r7, r24
    addi     r21, r7, 0x2
    lbz      r12, 0x9(r6)
    rlwimi   r23, r11, 30, 24, 31
    add      r7, r10, r24
    add      r7, r7, r12
    add      r21, r8, r21
    rlwimi   r22, r25, 6, 16, 23
    stw      r23, 0x0(r3)
    rlwimi   r22, r21, 30, 24, 31
    addi     r31, r7, 0x2
    stw      r22, 0x4(r3)
    add      r31, r9, r31
    lbz      r11, 0xa(r5)
    lbz      r8, 0xa(r6)
    add      r7, r11, r12
    lbz      r12, 0xb(r5)
    add      r7, r7, r8
    lbz      r22, 0xb(r6)
    addi     r30, r7, 0x2
    add      r30, r10, r30
    add      r7, r12, r8
    lbz      r26, 0xd(r6)
    lbz      r8, 0xe(r5)
    add      r7, r7, r22
    addi     r29, r7, 0x2
    lbz      r10, 0xc(r5)
    lbz      r23, 0xc(r6)
    add      r9, r8, r26
    lbz      r27, 0xe(r6)
    add      r7, r10, r22
    add      r22, r7, r23
    lbz      r21, 0xd(r5)
    add      r24, r9, r27
    lbz      r7, 0xf(r5)
    addi     r28, r24, 0x2
    lbz      r25, 0x10(r5)
    lbz      r9, 0xf(r6)
    add      r23, r21, r23
    lbz      r24, 0x10(r6)
    add      r23, r23, r26
    rlwinm   r26, r30, 14, 8, 15
    add      r29, r11, r29
    addi     r11, r22, 0x2
    addi     r30, r23, 0x2
    rlwimi   r26, r31, 22, 0, 7
    add      r27, r7, r27
    add      r25, r25, r9
    add      r11, r12, r11
    add      r12, r25, r24
    rlwimi   r26, r29, 6, 16, 23
    addi     r12, r12, 0x2
    add      r9, r27, r9
    add      r30, r10, r30
    rlwimi   r26, r11, 30, 24, 31
    addi     r10, r9, 0x2
    add      r28, r21, r28
    rlwinm   r9, r28, 14, 8, 15
    add      r12, r7, r12
    add      r8, r8, r10
    stw      r26, 0x40(r3)
    rlwimi   r9, r30, 22, 0, 7
    cmpwi    r4, 0x7
    rlwimi   r9, r8, 6, 16, 23
    add      r5, r5, r0
    rlwimi   r9, r12, 30, 24, 31
    add      r6, r6, r0
    stw      r9, 0x44(r3)
    addi     r3, r3, 0x8
    bne      L_803DFD10
    addi     r3, r3, 0x40
L_803DFD10:
    addi     r4, r4, 0x1
    bdnz     L_803DFB1C
    lmw      r21, 0x14(r1)
    addi     r1, r1, 0x40
    blr
}

/* Luma, half a pixel horizontally (by the source's alignment). */
asm void fn_803DFD24(MpvMcArgs *a) {
    nofralloc
    stwu     r1, -0x40(r1)
    stmw     r20, 0x10(r1)
    lwz      r4, 0x24(r3)
    lwz      r0, 0x20(r3)
    clrlwi   r5, r4, 30
    lwz      r3, 0x18(r3)
    cmpwi    r5, 0x2
    beq      L_803DFF7C
    bge      L_803DFD58
    cmpwi    r5, 0x0
    beq      L_803DFD64
    bge      L_803DFE64
    b        L_803E0188
L_803DFD58:
    cmpwi    r5, 0x4
    bge      L_803E0188
    b        L_803E0094
L_803DFD64:
    lis      r6, 0x101
    lis      r5, 0xfeff
    li       r7, 0x10
    li       r9, 0x0
    addi     r6, r6, 0x101
    subi     r5, r5, 0x102
    mtctr    r7
L_803DFD80:
    dcbt     r4, r0
    cmpwi    r9, 0x7
    lwz      r10, 0x4(r4)
    lwz      r12, 0x8(r4)
    srwi     r7, r10, 24
    lwz      r21, 0x0(r4)
    mr       r22, r7
    lwz      r30, 0xc(r4)
    rlwimi   r22, r21, 8, 0, 23
    srwi     r8, r12, 24
    xor      r24, r21, r22
    srwi     r7, r30, 24
    mr       r11, r8
    lbz      r20, 0x10(r4)
    rlwimi   r11, r10, 8, 0, 23
    and      r23, r24, r5
    xor      r28, r10, r11
    mr       r29, r7
    rlwimi   r29, r12, 8, 0, 23
    mr       r8, r20
    and      r25, r28, r5
    and      r26, r24, r6
    srwi     r23, r23, 1
    xor      r31, r12, r29
    rlwimi   r8, r30, 8, 0, 23
    and      r27, r21, r22
    add      r26, r23, r26
    and      r28, r28, r6
    add      r27, r27, r26
    xor      r7, r30, r8
    srwi     r26, r25, 1
    stw      r27, 0x0(r3)
    and      r27, r10, r11
    and      r24, r31, r5
    add      r11, r26, r28
    and      r25, r31, r6
    srwi     r10, r24, 1
    and      r23, r7, r5
    add      r24, r27, r11
    and      r11, r12, r29
    add      r10, r10, r25
    stw      r24, 0x4(r3)
    add      r11, r11, r10
    and      r8, r30, r8
    and      r10, r7, r6
    srwi     r7, r23, 1
    add      r7, r7, r10
    stw      r11, 0x40(r3)
    add      r7, r8, r7
    add      r4, r4, r0
    stw      r7, 0x44(r3)
    addi     r3, r3, 0x8
    bne      L_803DFE58
    addi     r3, r3, 0x40
L_803DFE58:
    addi     r9, r9, 0x1
    bdnz     L_803DFD80
    b        L_803E0188
L_803DFE64:
    lis      r6, 0x101
    lis      r5, 0xfeff
    li       r8, 0x10
    li       r7, 0x0
    addi     r6, r6, 0x101
    subi     r5, r5, 0x102
    mtctr    r8
    subi     r4, r4, 0x1
L_803DFE84:
    dcbt     r4, r0
    cmpwi    r7, 0x7
    lwz      r23, 0x4(r4)
    lwz      r29, 0x8(r4)
    lwz      r22, 0x0(r4)
    srwi     r21, r23, 24
    lwz      r30, 0xc(r4)
    srwi     r20, r23, 16
    srwi     r10, r29, 24
    srwi     r31, r29, 16
    lwz      r12, 0x10(r4)
    srwi     r8, r30, 24
    srwi     r11, r30, 16
    rlwimi   r21, r22, 8, 0, 23
    rlwimi   r20, r22, 16, 0, 15
    srwi     r9, r12, 24
    xor      r24, r21, r20
    srwi     r12, r12, 16
    rlwimi   r10, r23, 8, 0, 23
    rlwimi   r31, r23, 16, 0, 15
    and      r23, r24, r5
    and      r25, r24, r6
    srwi     r24, r23, 1
    xor      r27, r10, r31
    add      r24, r24, r25
    and      r26, r21, r20
    add      r26, r26, r24
    and      r23, r27, r5
    stw      r26, 0x0(r3)
    rlwimi   r8, r29, 8, 0, 23
    rlwimi   r11, r29, 16, 0, 15
    and      r25, r27, r6
    xor      r27, r8, r11
    srwi     r24, r23, 1
    and      r23, r27, r5
    and      r26, r10, r31
    add      r10, r24, r25
    rlwimi   r9, r30, 8, 0, 23
    add      r10, r26, r10
    rlwimi   r12, r30, 16, 0, 15
    and      r25, r27, r6
    srwi     r23, r23, 1
    xor      r27, r9, r12
    and      r24, r8, r11
    stw      r10, 0x4(r3)
    add      r8, r23, r25
    add      r23, r24, r8
    and      r10, r27, r5
    and      r11, r27, r6
    stw      r23, 0x40(r3)
    srwi     r8, r10, 1
    and      r9, r9, r12
    add      r8, r8, r11
    add      r4, r4, r0
    add      r8, r9, r8
    stw      r8, 0x44(r3)
    addi     r3, r3, 0x8
    bne      L_803DFF70
    addi     r3, r3, 0x40
L_803DFF70:
    addi     r7, r7, 0x1
    bdnz     L_803DFE84
    b        L_803E0188
L_803DFF7C:
    lis      r6, 0x101
    lis      r5, 0xfeff
    li       r8, 0x10
    li       r7, 0x0
    addi     r6, r6, 0x101
    subi     r5, r5, 0x102
    mtctr    r8
    subi     r4, r4, 0x2
L_803DFF9C:
    dcbt     r4, r0
    cmpwi    r7, 0x7
    lwz      r23, 0x4(r4)
    lwz      r30, 0x8(r4)
    lwz      r22, 0x0(r4)
    srwi     r21, r23, 16
    lwz      r29, 0xc(r4)
    srwi     r20, r23, 8
    srwi     r10, r30, 16
    srwi     r31, r30, 8
    lwz      r12, 0x10(r4)
    srwi     r8, r29, 16
    srwi     r11, r29, 8
    rlwimi   r21, r22, 16, 0, 15
    rlwimi   r20, r22, 24, 0, 7
    srwi     r9, r12, 16
    xor      r24, r21, r20
    srwi     r12, r12, 8
    rlwimi   r10, r23, 16, 0, 15
    rlwimi   r31, r23, 24, 0, 7
    and      r23, r24, r5
    and      r25, r24, r6
    srwi     r24, r23, 1
    xor      r27, r10, r31
    add      r24, r24, r25
    and      r26, r21, r20
    add      r26, r26, r24
    and      r23, r27, r5
    stw      r26, 0x0(r3)
    rlwimi   r8, r30, 16, 0, 15
    rlwimi   r11, r30, 24, 0, 7
    and      r25, r27, r6
    xor      r27, r8, r11
    srwi     r24, r23, 1
    and      r23, r27, r5
    and      r26, r10, r31
    add      r10, r24, r25
    rlwimi   r9, r29, 16, 0, 15
    add      r10, r26, r10
    rlwimi   r12, r29, 24, 0, 7
    and      r25, r27, r6
    srwi     r23, r23, 1
    xor      r27, r9, r12
    and      r24, r8, r11
    stw      r10, 0x4(r3)
    add      r8, r23, r25
    add      r23, r24, r8
    and      r10, r27, r5
    and      r11, r27, r6
    stw      r23, 0x40(r3)
    srwi     r8, r10, 1
    and      r9, r9, r12
    add      r8, r8, r11
    add      r4, r4, r0
    add      r8, r9, r8
    stw      r8, 0x44(r3)
    addi     r3, r3, 0x8
    bne      L_803E0088
    addi     r3, r3, 0x40
L_803E0088:
    addi     r7, r7, 0x1
    bdnz     L_803DFF9C
    b        L_803E0188
L_803E0094:
    lis      r6, 0x101
    lis      r5, 0xfeff
    li       r7, 0x10
    li       r9, 0x0
    addi     r6, r6, 0x101
    subi     r5, r5, 0x102
    mtctr    r7
    subi     r4, r4, 0x3
L_803E00B4:
    dcbt     r4, r0
    cmpwi    r9, 0x7
    lwz      r20, 0x4(r4)
    lwz      r31, 0x8(r4)
    lwz      r7, 0x0(r4)
    srwi     r21, r20, 8
    lwz      r30, 0xc(r4)
    srwi     r10, r31, 8
    rlwimi   r21, r7, 24, 0, 7
    lwz      r29, 0x10(r4)
    xor      r23, r21, r20
    rlwimi   r10, r20, 24, 0, 7
    and      r8, r23, r5
    srwi     r11, r30, 8
    xor      r22, r10, r31
    and      r25, r23, r6
    srwi     r24, r8, 1
    rlwimi   r11, r31, 24, 0, 7
    xor      r7, r11, r30
    and      r26, r22, r5
    add      r25, r24, r25
    and      r23, r21, r20
    add      r25, r23, r25
    srwi     r12, r29, 8
    rlwimi   r12, r30, 24, 0, 7
    stw      r25, 0x0(r3)
    and      r25, r10, r31
    and      r24, r22, r6
    srwi     r26, r26, 1
    xor      r8, r12, r29
    add      r31, r26, r24
    and      r27, r7, r5
    and      r10, r7, r6
    and      r28, r8, r5
    add      r31, r25, r31
    srwi     r7, r27, 1
    add      r7, r7, r10
    stw      r31, 0x4(r3)
    and      r11, r11, r30
    and      r10, r8, r6
    add      r8, r11, r7
    srwi     r7, r28, 1
    stw      r8, 0x40(r3)
    and      r8, r12, r29
    add      r7, r7, r10
    add      r4, r4, r0
    add      r7, r8, r7
    stw      r7, 0x44(r3)
    addi     r3, r3, 0x8
    bne      L_803E0180
    addi     r3, r3, 0x40
L_803E0180:
    addi     r9, r9, 0x1
    bdnz     L_803E00B4
L_803E0188:
    lmw      r20, 0x10(r1)
    addi     r1, r1, 0x40
    blr
}

/* Luma, half a pixel vertically: the rounded mean of src and src2 (by the alignment). */
asm void fn_803E0194(MpvMcArgs *a) {
    nofralloc
    stwu     r1, -0x50(r1)
    stmw     r17, 0x14(r1)
    lwz      r6, 0x28(r3)
    lwz      r5, 0x24(r3)
    lwz      r4, 0x18(r3)
    lwz      r0, 0x20(r3)
    dcbt     r0, r6
    clrlwi   r3, r5, 30
    cmpwi    r3, 0x2
    beq      L_803E03EC
    bge      L_803E01D0
    cmpwi    r3, 0x0
    beq      L_803E01DC
    bge      L_803E02C0
    b        L_803E0648
L_803E01D0:
    cmpwi    r3, 0x4
    bge      L_803E0648
    b        L_803E0518
L_803E01DC:
    lis      r7, 0x101
    lis      r3, 0xfeff
    li       r8, 0x10
    li       r10, 0x0
    addi     r7, r7, 0x101
    subi     r3, r3, 0x102
    mtctr    r8
L_803E01F8:
    dcbt     r6, r0
    cmpwi    r10, 0x7
    lwz      r17, 0x0(r5)
    lwz      r18, 0x0(r6)
    lwz      r11, 0x4(r5)
    xor      r9, r17, r18
    lwz      r12, 0x4(r6)
    and      r19, r9, r3
    lwz      r21, 0x8(r5)
    xor      r29, r11, r12
    lwz      r22, 0x8(r6)
    and      r25, r29, r3
    lwz      r23, 0xc(r5)
    lwz      r24, 0xc(r6)
    xor      r8, r21, r22
    and      r20, r8, r3
    and      r27, r9, r7
    xor      r9, r23, r24
    srwi     r26, r19, 1
    and      r19, r9, r3
    and      r28, r17, r18
    add      r26, r26, r27
    and      r27, r29, r7
    add      r26, r28, r26
    srwi     r25, r25, 1
    stw      r26, 0x0(r4)
    and      r26, r11, r12
    add      r12, r25, r27
    and      r11, r8, r7
    add      r12, r26, r12
    srwi     r8, r20, 1
    stw      r12, 0x4(r4)
    and      r12, r21, r22
    add      r8, r8, r11
    and      r11, r9, r7
    add      r9, r12, r8
    srwi     r8, r19, 1
    stw      r9, 0x40(r4)
    and      r9, r23, r24
    add      r8, r8, r11
    add      r5, r5, r0
    add      r8, r9, r8
    add      r6, r6, r0
    stw      r8, 0x44(r4)
    addi     r4, r4, 0x8
    bne      L_803E02B4
    addi     r4, r4, 0x40
L_803E02B4:
    addi     r10, r10, 0x1
    bdnz     L_803E01F8
    b        L_803E0648
L_803E02C0:
    lis      r7, 0x101
    lis      r3, 0xfeff
    li       r8, 0x10
    li       r9, 0x0
    addi     r7, r7, 0x101
    subi     r3, r3, 0x102
    mtctr    r8
    subi     r5, r5, 0x1
    subi     r6, r6, 0x1
L_803E02E4:
    dcbt     r6, r0
    cmpwi    r9, 0x7
    lwz      r8, 0x4(r5)
    lwz      r30, 0x4(r6)
    lwz      r28, 0x8(r5)
    srwi     r10, r8, 24
    lwz      r17, 0x0(r5)
    srwi     r11, r30, 24
    lwz      r18, 0x0(r6)
    srwi     r12, r28, 24
    lwz      r26, 0x8(r6)
    rlwimi   r10, r17, 8, 0, 23
    rlwimi   r11, r18, 8, 0, 23
    lwz      r24, 0xc(r5)
    lbz      r22, 0x10(r5)
    xor      r31, r10, r11
    lwz      r23, 0xc(r6)
    srwi     r29, r26, 24
    lbz      r21, 0x10(r6)
    rlwimi   r29, r30, 8, 0, 23
    rlwimi   r12, r8, 8, 0, 23
    and      r19, r31, r3
    srwi     r27, r24, 24
    srwi     r25, r23, 24
    rlwimi   r27, r28, 8, 0, 23
    xor      r18, r12, r29
    rlwimi   r25, r26, 8, 0, 23
    and      r31, r31, r7
    srwi     r28, r19, 1
    and      r30, r10, r11
    and      r20, r18, r3
    xor      r8, r27, r25
    add      r11, r28, r31
    and      r26, r18, r7
    srwi     r10, r20, 1
    and      r19, r8, r3
    add      r11, r30, r11
    rlwimi   r22, r24, 8, 0, 23
    rlwimi   r21, r23, 8, 0, 23
    stw      r11, 0x0(r4)
    and      r11, r12, r29
    add      r10, r10, r26
    add      r11, r11, r10
    xor      r18, r22, r21
    and      r12, r8, r7
    srwi     r10, r19, 1
    and      r8, r18, r3
    stw      r11, 0x4(r4)
    and      r11, r27, r25
    add      r10, r10, r12
    add      r10, r11, r10
    srwi     r8, r8, 1
    and      r11, r18, r7
    stw      r10, 0x40(r4)
    and      r10, r22, r21
    add      r5, r5, r0
    add      r8, r8, r11
    add      r6, r6, r0
    add      r8, r10, r8
    stw      r8, 0x44(r4)
    addi     r4, r4, 0x8
    bne      L_803E03E0
    addi     r4, r4, 0x40
L_803E03E0:
    addi     r9, r9, 0x1
    bdnz     L_803E02E4
    b        L_803E0648
L_803E03EC:
    lis      r7, 0x101
    lis      r3, 0xfeff
    li       r8, 0x10
    li       r9, 0x0
    addi     r7, r7, 0x101
    subi     r3, r3, 0x102
    mtctr    r8
    subi     r5, r5, 0x2
    subi     r6, r6, 0x2
L_803E0410:
    dcbt     r6, r0
    cmpwi    r9, 0x7
    lwz      r31, 0x4(r5)
    lwz      r30, 0x4(r6)
    lwz      r28, 0x8(r5)
    srwi     r10, r31, 16
    lwz      r8, 0x0(r5)
    srwi     r11, r30, 16
    lwz      r17, 0x0(r6)
    srwi     r12, r28, 16
    lwz      r26, 0x8(r6)
    rlwimi   r10, r8, 16, 0, 15
    rlwimi   r11, r17, 16, 0, 15
    lwz      r24, 0xc(r5)
    lhz      r22, 0x10(r5)
    xor      r18, r10, r11
    lwz      r23, 0xc(r6)
    srwi     r29, r26, 16
    lhz      r21, 0x10(r6)
    rlwimi   r12, r31, 16, 0, 15
    rlwimi   r29, r30, 16, 0, 15
    srwi     r27, r24, 16
    xor      r17, r12, r29
    srwi     r25, r23, 16
    rlwimi   r25, r26, 16, 0, 15
    rlwimi   r27, r28, 16, 0, 15
    and      r19, r18, r3
    and      r31, r18, r7
    srwi     r28, r19, 1
    and      r30, r10, r11
    and      r20, r17, r3
    xor      r8, r27, r25
    add      r11, r28, r31
    and      r26, r17, r7
    srwi     r10, r20, 1
    and      r19, r8, r3
    add      r11, r30, r11
    rlwimi   r22, r24, 16, 0, 15
    rlwimi   r21, r23, 16, 0, 15
    stw      r11, 0x0(r4)
    and      r11, r12, r29
    add      r10, r10, r26
    add      r11, r11, r10
    xor      r17, r22, r21
    and      r12, r8, r7
    srwi     r10, r19, 1
    and      r8, r17, r3
    stw      r11, 0x4(r4)
    and      r11, r27, r25
    add      r10, r10, r12
    add      r10, r11, r10
    srwi     r8, r8, 1
    and      r11, r17, r7
    stw      r10, 0x40(r4)
    and      r10, r22, r21
    add      r5, r5, r0
    add      r8, r8, r11
    add      r6, r6, r0
    add      r8, r10, r8
    stw      r8, 0x44(r4)
    addi     r4, r4, 0x8
    bne      L_803E050C
    addi     r4, r4, 0x40
L_803E050C:
    addi     r9, r9, 0x1
    bdnz     L_803E0410
    b        L_803E0648
L_803E0518:
    lis      r7, 0x101
    lis      r3, 0xfeff
    li       r8, 0x10
    li       r9, 0x0
    addi     r7, r7, 0x101
    subi     r3, r3, 0x102
    mtctr    r8
    subi     r5, r5, 0x3
    subi     r6, r6, 0x3
L_803E053C:
    dcbt     r6, r0
    cmpwi    r9, 0x7
    lwz      r31, 0x4(r5)
    lwz      r29, 0x4(r6)
    lwz      r27, 0x8(r5)
    srwi     r10, r31, 8
    lwz      r8, 0x0(r5)
    srwi     r11, r29, 8
    lwz      r17, 0x0(r6)
    srwi     r12, r27, 8
    lwz      r25, 0x8(r6)
    rlwimi   r10, r8, 24, 0, 7
    rlwimi   r11, r17, 24, 0, 7
    lwz      r23, 0xc(r6)
    lwz      r19, 0x10(r6)
    srwi     r30, r25, 8
    lwz      r18, 0x10(r5)
    srwi     r26, r23, 8
    lwz      r24, 0xc(r5)
    srwi     r21, r19, 8
    xor      r17, r10, r11
    rlwimi   r26, r25, 24, 0, 7
    srwi     r22, r18, 8
    srwi     r28, r24, 8
    rlwimi   r28, r27, 24, 0, 7
    rlwimi   r12, r31, 24, 0, 7
    rlwimi   r30, r29, 24, 0, 7
    and      r25, r17, r3
    xor      r18, r12, r30
    and      r19, r17, r7
    srwi     r31, r25, 1
    and      r20, r10, r11
    and      r27, r18, r3
    xor      r8, r28, r26
    add      r11, r31, r19
    and      r29, r18, r7
    srwi     r10, r27, 1
    and      r25, r8, r3
    add      r11, r20, r11
    rlwimi   r22, r24, 24, 0, 7
    rlwimi   r21, r23, 24, 0, 7
    stw      r11, 0x0(r4)
    and      r11, r12, r30
    add      r10, r10, r29
    add      r11, r11, r10
    xor      r17, r22, r21
    and      r12, r8, r7
    srwi     r10, r25, 1
    and      r8, r17, r3
    stw      r11, 0x4(r4)
    and      r11, r28, r26
    add      r10, r10, r12
    add      r10, r11, r10
    srwi     r8, r8, 1
    and      r11, r17, r7
    stw      r10, 0x40(r4)
    and      r10, r22, r21
    add      r5, r5, r0
    add      r8, r8, r11
    add      r6, r6, r0
    add      r8, r10, r8
    stw      r8, 0x44(r4)
    addi     r4, r4, 0x8
    bne      L_803E0640
    addi     r4, r4, 0x40
L_803E0640:
    addi     r9, r9, 0x1
    bdnz     L_803E053C
L_803E0648:
    lmw      r17, 0x14(r1)
    addi     r1, r1, 0x50
    blr
}

/* Luma, full pixel: copies the 16x16 block, by the alignment (doubles, words, halfwords or
 * shifted words). */
void fn_803E0654(register MpvMcArgs *a) {
    register u8 *s;
    register u32 c0_r0, c0_r3, c0_r4;
    register f64 c0_f0, c0_f1, c0_f2, c0_f3;
    register u32 c1_r0, c1_r3, c1_r4, c1_r5, c1_r6, c1_r7, c1_r8;
    register u32 c2_r0, c2_r3, c2_r4;
    register s32 c2_i;
    register u32 c2_r7, c2_r8, c2_r9, c2_r10, c2_r11, c2_r12;
    register u32 c3_r0, c3_r3, c3_r4;
    register s32 c3_i;
    register u32 c3_r7, c3_r8, c3_r9, c3_r10, c3_r11, c3_r12;
    register u32 c4_r0, c4_r3, c4_r4;
    register s32 c4_i;
    register u32 c4_r7, c4_r8, c4_r9, c4_r10, c4_r11, c4_r12;

    s = a->src;
    __dcbt(s, 0);
    switch ((u32)s & 7) {
    case 0:
        asm {
        @L803E0680:
            lwz c0_r0, 0x20(a)
            lwz c0_r3, 0x18(a)
            clrrwi c0_r0, c0_r0, 3
            lfd c0_f0, 0x0(s)
            add c0_r4, s, c0_r0
            lfd c0_f1, 0x8(s)
            lfd c0_f2, 0x0(c0_r4)
            lfd c0_f3, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f0, 0x0(c0_r3)
            stfd c0_f1, 0x40(c0_r3)
            lfd c0_f0, 0x0(c0_r4)
            lfd c0_f1, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f2, 0x8(c0_r3)
            stfd c0_f3, 0x48(c0_r3)
            lfd c0_f2, 0x0(c0_r4)
            lfd c0_f3, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f0, 0x10(c0_r3)
            stfd c0_f1, 0x50(c0_r3)
            lfd c0_f0, 0x0(c0_r4)
            lfd c0_f1, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f2, 0x18(c0_r3)
            stfd c0_f3, 0x58(c0_r3)
            lfd c0_f2, 0x0(c0_r4)
            lfd c0_f3, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f0, 0x20(c0_r3)
            stfd c0_f1, 0x60(c0_r3)
            lfd c0_f0, 0x0(c0_r4)
            lfd c0_f1, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f2, 0x28(c0_r3)
            stfd c0_f3, 0x68(c0_r3)
            lfd c0_f2, 0x0(c0_r4)
            lfd c0_f3, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f0, 0x30(c0_r3)
            stfd c0_f1, 0x70(c0_r3)
            lfd c0_f0, 0x0(c0_r4)
            lfd c0_f1, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f2, 0x38(c0_r3)
            stfd c0_f3, 0x78(c0_r3)
            lfd c0_f2, 0x0(c0_r4)
            lfd c0_f3, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f0, 0x80(c0_r3)
            stfd c0_f1, 0xc0(c0_r3)
            lfd c0_f0, 0x0(c0_r4)
            lfd c0_f1, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f2, 0x88(c0_r3)
            stfd c0_f3, 0xc8(c0_r3)
            lfd c0_f2, 0x0(c0_r4)
            lfd c0_f3, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f0, 0x90(c0_r3)
            stfd c0_f1, 0xd0(c0_r3)
            lfd c0_f0, 0x0(c0_r4)
            lfd c0_f1, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f2, 0x98(c0_r3)
            stfd c0_f3, 0xd8(c0_r3)
            lfd c0_f2, 0x0(c0_r4)
            lfd c0_f3, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f0, 0xa0(c0_r3)
            stfd c0_f1, 0xe0(c0_r3)
            lfd c0_f0, 0x0(c0_r4)
            lfd c0_f1, 0x8(c0_r4)
            add c0_r4, c0_r4, c0_r0
            stfd c0_f2, 0xa8(c0_r3)
            stfd c0_f3, 0xe8(c0_r3)
            lfd c0_f2, 0x0(c0_r4)
            lfd c0_f3, 0x8(c0_r4)
            stfd c0_f0, 0xb0(c0_r3)
            stfd c0_f1, 0xf0(c0_r3)
            stfd c0_f2, 0xb8(c0_r3)
            stfd c0_f3, 0xf8(c0_r3)
        }
        break;
    case 4:
        asm {
        @L803E07CC:
            lwz c1_r0, 0x20(a)
            lwz c1_r3, 0x18(a)
            lwz c1_r6, 0x0(s)
            clrrwi c1_r0, c1_r0, 2
            lwz c1_r7, 0x4(s)
            add c1_r4, s, c1_r0
            lwz c1_r8, 0x8(s)
            lwz c1_r5, 0xc(s)
            stw c1_r6, 0x0(c1_r3)
            stw c1_r7, 0x4(c1_r3)
            stw c1_r8, 0x40(c1_r3)
            stw c1_r5, 0x44(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x8(c1_r3)
            stw c1_r6, 0xc(c1_r3)
            stw c1_r7, 0x48(c1_r3)
            stw c1_r8, 0x4c(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x10(c1_r3)
            stw c1_r6, 0x14(c1_r3)
            stw c1_r7, 0x50(c1_r3)
            stw c1_r8, 0x54(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x18(c1_r3)
            stw c1_r6, 0x1c(c1_r3)
            stw c1_r7, 0x58(c1_r3)
            stw c1_r8, 0x5c(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x20(c1_r3)
            stw c1_r6, 0x24(c1_r3)
            stw c1_r7, 0x60(c1_r3)
            stw c1_r8, 0x64(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x28(c1_r3)
            stw c1_r6, 0x2c(c1_r3)
            stw c1_r7, 0x68(c1_r3)
            stw c1_r8, 0x6c(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x30(c1_r3)
            stw c1_r6, 0x34(c1_r3)
            stw c1_r7, 0x70(c1_r3)
            stw c1_r8, 0x74(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x38(c1_r3)
            stw c1_r6, 0x3c(c1_r3)
            stw c1_r7, 0x78(c1_r3)
            stw c1_r8, 0x7c(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x80(c1_r3)
            stw c1_r6, 0x84(c1_r3)
            stw c1_r7, 0xc0(c1_r3)
            stw c1_r8, 0xc4(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x88(c1_r3)
            stw c1_r6, 0x8c(c1_r3)
            stw c1_r7, 0xc8(c1_r3)
            stw c1_r8, 0xcc(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x90(c1_r3)
            stw c1_r6, 0x94(c1_r3)
            stw c1_r7, 0xd0(c1_r3)
            stw c1_r8, 0xd4(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0x98(c1_r3)
            stw c1_r6, 0x9c(c1_r3)
            stw c1_r7, 0xd8(c1_r3)
            stw c1_r8, 0xdc(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0xa0(c1_r3)
            stw c1_r6, 0xa4(c1_r3)
            stw c1_r7, 0xe0(c1_r3)
            stw c1_r8, 0xe4(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0xa8(c1_r3)
            stw c1_r6, 0xac(c1_r3)
            stw c1_r7, 0xe8(c1_r3)
            stw c1_r8, 0xec(c1_r3)
            lwz c1_r5, 0x0(c1_r4)
            lwz c1_r6, 0x4(c1_r4)
            lwz c1_r7, 0x8(c1_r4)
            lwz c1_r8, 0xc(c1_r4)
            add c1_r4, c1_r4, c1_r0
            stw c1_r5, 0xb0(c1_r3)
            stw c1_r6, 0xb4(c1_r3)
            stw c1_r7, 0xf0(c1_r3)
            stw c1_r8, 0xf4(c1_r3)
            lwz c1_r5, 0x4(c1_r4)
            lwz c1_r6, 0x8(c1_r4)
            lwz c1_r7, 0xc(c1_r4)
            lwz c1_r0, 0x0(c1_r4)
            stw c1_r0, 0xb8(c1_r3)
            stw c1_r5, 0xbc(c1_r3)
            stw c1_r6, 0xf8(c1_r3)
            stw c1_r7, 0xfc(c1_r3)
        }
        break;
    case 2: case 6:
        asm {
            lwz c2_r4, 0x20(a)
            mr c2_r8, s
            lwz c2_r7, 0x18(a)
            clrrwi c2_r3, c2_r4, 1
        }
        for (c2_i = 0; c2_i < 16; c2_i++) {
            asm {
                lwz c2_r9, 0x2(c2_r8)
                lwz c2_r11, 0xa(c2_r8)
                lhz c2_r4, 0x0(c2_r8)
                srwi c2_r0, c2_r9, 16
                lwz c2_r10, 0x6(c2_r8)
                srwi s, c2_r11, 16
                lhz c2_r12, 0xe(c2_r8)
                rlwimi c2_r0, c2_r4, 16, 0, 15
                srwi c2_r4, c2_r10, 16
                rlwimi s, c2_r10, 16, 0, 15
                stw c2_r0, 0x0(c2_r7)
                rlwimi c2_r4, c2_r9, 16, 0, 15
                mr c2_r0, c2_r12
                add c2_r8, c2_r8, c2_r3
                stw c2_r4, 0x4(c2_r7)
                rlwimi c2_r0, c2_r11, 16, 0, 15
                stw s, 0x40(c2_r7)
                stw c2_r0, 0x44(c2_r7)
            }
            c2_r7 += 8;
            if (c2_i == 7) {
                c2_r7 += 0x40;
            }
        }
        break;
    case 1: case 5:
        asm {
            mr c3_r8, s
            lwz c3_r7, 0x18(a)
            lwz s, 0x20(a)
        }
        for (c3_i = 0; c3_i < 16; c3_i++) {
            asm {
                dcbt c3_r8, s
                lwz c3_r9, 0x3(c3_r8)
                lwz c3_r10, 0x7(c3_r8)
                lwz c3_r4, -0x1(c3_r8)
                srwi c3_r0, c3_r9, 24
                srwi c3_r3, c3_r10, 24
                lwz c3_r11, 0xb(c3_r8)
                lbz c3_r12, 0xf(c3_r8)
                rlwimi c3_r0, c3_r4, 8, 0, 23
                srwi c3_r4, c3_r11, 24
                rlwimi c3_r3, c3_r9, 8, 0, 23
                stw c3_r0, 0x0(c3_r7)
                rlwimi c3_r4, c3_r10, 8, 0, 23
                mr c3_r0, c3_r12
                add c3_r8, c3_r8, s
                stw c3_r3, 0x4(c3_r7)
                rlwimi c3_r0, c3_r11, 8, 0, 23
                stw c3_r4, 0x40(c3_r7)
                stw c3_r0, 0x44(c3_r7)
            }
            c3_r7 += 8;
            if (c3_i == 7) {
                c3_r7 += 0x40;
            }
        }
        break;
    case 3: case 7:
        asm {
            mr c4_r8, s
            lwz c4_r7, 0x18(a)
            lwz s, 0x20(a)
        }
        for (c4_i = 0; c4_i < 16; c4_i++) {
            asm {
                dcbt c4_r8, s
                lwz c4_r9, 0x1(c4_r8)
                lwz c4_r10, 0x5(c4_r8)
                lwz c4_r4, -0x3(c4_r8)
                srwi c4_r0, c4_r9, 8
                srwi c4_r3, c4_r10, 8
                lwz c4_r11, 0x9(c4_r8)
                lwz c4_r12, 0xd(c4_r8)
                rlwimi c4_r0, c4_r4, 24, 0, 7
                srwi c4_r4, c4_r11, 8
                rlwimi c4_r3, c4_r9, 24, 0, 7
                stw c4_r0, 0x0(c4_r7)
                rlwimi c4_r4, c4_r10, 24, 0, 7
                srwi c4_r0, c4_r12, 8
                add c4_r8, c4_r8, s
                stw c4_r3, 0x4(c4_r7)
                rlwimi c4_r0, c4_r11, 24, 0, 7
                stw c4_r4, 0x40(c4_r7)
                stw c4_r0, 0x44(c4_r7)
            }
            c4_r7 += 8;
            if (c4_i == 7) {
                c4_r7 += 0x40;
            }
        }
        break;
    }
}
