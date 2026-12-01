/* CRI MPV: motion compensation, 0x803DA83C..0x803DB4D8 (range c4, wave 45; written wave 49).
 * The four routines that copy or average a predicted 8x8 chroma block from a reference picture
 * (half a pixel both ways, half horizontally, half vertically, full pixel); fn_803DFA6C
 * (mpv_mc2.c) puts them into its table of motion-compensation routines.  The file starts after
 * MPV_Init (fn_803DA4D8, the last function of mpv_lib.c) and ends where the VLC table builders
 * begin.  .data: the jump table of fn_803DB088's switch.
 *
 * LANGUAGE AND ASSEMBLY.  The routines were written as assembly, not compiled from C: they use
 * indexed update loads (lwzux, lfdux), a byte-reversed load (lwbrx), rotate-insert tricks and a
 * copy (mr r28,r31 in fn_803DAD58) that GC/2.7 never produces from C (no other function in the
 * game has an indexed update load).  Three of them are C functions whose bodies are asm
 * statements on register variables, the way CodeWarrior lets a C function mix the two: the
 * switch, its jump table in .data, the loop counters (li/mtctr/bdnz of a C for loop) and the
 * constants and argument loads are the compiler's, scheduled together with the asm statements,
 * and the registers are coloured from the variables (declaration order picks them; wave 49
 * reproduced all three byte for byte that way, while plain C gives other schedules).
 * fn_803DAD58 keeps a copy that the optimiser removes from any asm statement (it coalesces the
 * mr into the load even on physical registers), so it is a function-level asm function.
 * Built with cflags_cri_mpv.  Status: Matching. */
#include "CRI/c4.h"

/* Chroma, half a pixel both ways: each output byte is the rounded mean of four neighbours. */
void fn_803DA83C(register MpvMcArgs *a) {
    register u32 *d;
    register s32 stride;
    register u8 *s;
    register u8 *t;
    register u32 x0, x7, x8, x9, x10, x11, x12, x31, x30, x29, x28, x27;
    s32 i;

    stride = a->stride;
    s = a->src;
    t = a->src2;
    d = (u32 *)a->coef;
    for (i = 0; i < 8; i++) {
        asm {
                lbz x9, 0x0(s)
                lbz x0, 0x0(t)
                dcbt t, stride
                lbz x10, 0x1(s)
                lbz x7, 0x1(t)
                add x0, x10, x0
                lbz x31, 0x2(s)
                add x8, x0, x7
                lbz x11, 0x2(t)
                addi x27, x8, 0x2
                add x0, x31, x7
                add x7, x0, x11
                lbz x28, 0x3(s)
                addi x30, x7, 0x2
                add x27, x9, x27
                add x30, x10, x30
                add x7, x28, x11
                rlwinm x11, x30, 14, 8, 15
                lbz x8, 0x3(t)
                lbz x29, 0x4(s)
                rlwimi x11, x27, 22, 0, 7
                add x7, x7, x8
                lbz x9, 0x4(t)
                add x8, x29, x8
                lbz x30, 0x5(s)
                add x10, x8, x9
                addi x7, x7, 0x2
                add x7, x31, x7
                lbz x12, 0x5(t)
                add x8, x30, x9
                lbz x0, 0x6(s)
                add x9, x8, x12
                lbz x31, 0x6(t)
                addi x8, x10, 0x2
                add x10, x0, x12
                addi x9, x9, 0x2
                lbz x12, 0x8(s)
                add x9, x29, x9
                lbz x29, 0x7(s)
                add x8, x28, x8
                add x10, x10, x31
                addi x27, x10, 0x2
                lbz x28, 0x7(t)
                add x10, x29, x31
                lbz x31, 0x8(t)
                add x12, x12, x28
                rlwimi x11, x7, 6, 16, 23
                add x10, x10, x28
                add x27, x30, x27
                add x12, x12, x31
                rlwimi x11, x8, 30, 24, 31
                addi x10, x10, 0x2
                rlwinm x7, x27, 14, 8, 15
                addi x12, x12, 0x2
                stw x11, 0x0(d)
                add x0, x0, x10
                rlwimi x7, x9, 22, 0, 7
                add x12, x29, x12
                add s, s, stride
                rlwimi x7, x0, 6, 16, 23
                add t, t, stride
                rlwimi x7, x12, 30, 24, 31
                stw x7, 0x4(d)
                addi d, d, 0x8
        }
    }
}

/* Half a pixel horizontally: the rounded mean of each byte and its right neighbour, four bytes
 * per word ((a & b) + ((a ^ b) & 0x01010101) + (((a ^ b) & 0xFEFEFEFE) >> 1)), by the
 * source's alignment (lwbrx fetches the high byte at an offset of 3). */
void fn_803DA96C(register MpvMcArgs *a) {
    register u32 *d;
    register u8 *s;
    register s32 stride;
    register u32 x0, x4, x5, x8, x9, x10;
    register u32 m, l;
    s32 i;

    s = a->src;
    d = (u32 *)a->coef;
    stride = a->stride;
    m = 0xFEFEFEFE;
    l = 0x01010101;
    switch ((u32)s & 3) {
    case 0:
        for (i = 0; i < 4; i++) {
            asm {
                dcbt s, stride
                lwz x4, 0x0(s)
                lwz x8, 0x4(s)
                lbz x9, 0x8(s)
                slwi x5, x4, 8
                rlwimi x5, x8, 8, 24, 31
                rlwimi x9, x8, 8, 0, 23
                xor x10, x4, x5
                add s, s, stride
                and x4, x4, x5
                xor x0, x8, x9
                and x5, x10, m
                and x10, x10, l
                and x8, x8, x9
                and x9, x0, m
                and x0, x0, l
                srwi x5, x5, 1
                add x4, x4, x10
                srwi x9, x9, 1
                add x4, x4, x5
                add x8, x8, x0
                stw x4, 0x0(d)
                add x8, x8, x9
                stw x8, 0x4(d)
                dcbt s, stride
                lwz x4, 0x0(s)
                lwz x8, 0x4(s)
                lbz x9, 0x8(s)
                slwi x5, x4, 8
                rlwimi x5, x8, 8, 24, 31
                rlwimi x9, x8, 8, 0, 23
                xor x10, x4, x5
                add s, s, stride
                and x4, x4, x5
                xor x0, x8, x9
                and x5, x10, m
                and x10, x10, l
                and x8, x8, x9
                and x9, x0, m
                and x0, x0, l
                srwi x5, x5, 1
                add x4, x4, x10
                srwi x9, x9, 1
                add x4, x4, x5
                add x8, x8, x0
                stw x4, 0x8(d)
                add x8, x8, x9
                stw x8, 0xc(d)
                addi d, d, 0x10
            }
        }
        break;
    case 1:
        s -= 1;
        for (i = 0; i < 4; i++) {
            asm {
                dcbt s, stride
                lwz x8, 0x4(s)
                lwz x5, 0x0(s)
                lhz x9, 0x8(s)
                srwi x4, x8, 24
                rlwimi x4, x5, 8, 0, 23
                rlwimi x5, x8, 0, 0, 15
                rotlwi x5, x5, 16
                rlwimi x9, x8, 16, 0, 15
                xor x10, x4, x5
                slwi x8, x8, 8
                rlwimi x8, x9, 24, 24, 31
                and x4, x4, x5
                and x5, x10, m
                and x10, x10, l
                xor x0, x8, x9
                and x8, x8, x9
                and x9, x0, m
                srwi x5, x5, 1
                add x4, x4, x10
                and x0, x0, l
                add x4, x4, x5
                srwi x9, x9, 1
                add x8, x8, x0
                stw x4, 0x0(d)
                add x8, x8, x9
                add s, s, stride
                stw x8, 0x4(d)
                dcbt s, stride
                lwz x8, 0x4(s)
                lhz x9, 0x8(s)
                lwz x5, 0x0(s)
                srwi x4, x8, 24
                rlwimi x9, x8, 16, 0, 15
                add s, s, stride
                rlwimi x4, x5, 8, 0, 23
                rlwimi x5, x8, 0, 0, 15
                rotlwi x5, x5, 16
                slwi x8, x8, 8
                xor x10, x4, x5
                rlwimi x8, x9, 24, 24, 31
                and x4, x4, x5
                and x5, x10, m
                and x10, x10, l
                xor x0, x8, x9
                and x8, x8, x9
                and x9, x0, m
                srwi x5, x5, 1
                add x4, x4, x10
                and x0, x0, l
                add x4, x4, x5
                srwi x9, x9, 1
                add x8, x8, x0
                stw x4, 0x8(d)
                add x8, x8, x9
                stw x8, 0xc(d)
                addi d, d, 0x10
            }
        }
        break;
    case 2:
        s -= 2;
        for (i = 0; i < 4; i++) {
            asm {
                dcbt s, stride
                lwz x4, 0x0(s)
                lwz x8, 0x4(s)
                slwi x5, x4, 24
                slwi x4, x4, 16
                lwz x0, 0x8(s)
                slwi x9, x8, 24
                rlwimi x5, x8, 24, 8, 31
                rlwimi x4, x8, 16, 16, 31
                xor x10, x4, x5
                slwi x8, x8, 16
                and x4, x4, x5
                rlwimi x9, x0, 24, 8, 31
                and x5, x10, m
                rlwimi x8, x0, 16, 16, 31
                and x10, x10, l
                add s, s, stride
                xor x0, x8, x9
                and x8, x8, x9
                and x9, x0, m
                srwi x5, x5, 1
                add x4, x4, x10
                and x0, x0, l
                add x4, x4, x5
                srwi x9, x9, 1
                add x8, x8, x0
                stw x4, 0x0(d)
                add x8, x8, x9
                stw x8, 0x4(d)
                dcbt s, stride
                lwz x4, 0x0(s)
                lwz x8, 0x4(s)
                slwi x5, x4, 24
                slwi x4, x4, 16
                lwz x0, 0x8(s)
                slwi x9, x8, 24
                rlwimi x5, x8, 24, 8, 31
                rlwimi x4, x8, 16, 16, 31
                xor x10, x4, x5
                slwi x8, x8, 16
                and x4, x4, x5
                rlwimi x9, x0, 24, 8, 31
                and x5, x10, m
                rlwimi x8, x0, 16, 16, 31
                and x10, x10, l
                add s, s, stride
                xor x0, x8, x9
                and x8, x8, x9
                and x9, x0, m
                srwi x5, x5, 1
                add x4, x4, x10
                and x0, x0, l
                add x4, x4, x5
                srwi x9, x9, 1
                add x8, x8, x0
                stw x4, 0x8(d)
                add x8, x8, x9
                stw x8, 0xc(d)
                addi d, d, 0x10
            }
        }
        break;
    case 3:
        s -= 3;
        for (i = 0; i < 4; i++) {
            asm {
                dcbt s, stride
                lwz x5, 0x4(s)
                lwbrx x4, 0, s
                rlwimi x4, x5, 24, 8, 31
                lwz x9, 0x8(s)
                xor x10, x4, x5
                slwi x8, x5, 24
                rlwimi x8, x9, 24, 8, 31
                and x4, x4, x5
                and x5, x10, m
                and x10, x10, l
                xor x0, x8, x9
                and x8, x8, x9
                and x9, x0, m
                srwi x5, x5, 1
                add x4, x4, x10
                and x0, x0, l
                add x4, x4, x5
                srwi x9, x9, 1
                add x8, x8, x0
                stw x4, 0x0(d)
                add x8, x8, x9
                add s, s, stride
                stw x8, 0x4(d)
                dcbt s, stride
                lwz x5, 0x4(s)
                lwbrx x4, 0, s
                rlwimi x4, x5, 24, 8, 31
                lwz x9, 0x8(s)
                xor x10, x4, x5
                slwi x8, x5, 24
                rlwimi x8, x9, 24, 8, 31
                and x4, x4, x5
                and x5, x10, m
                and x10, x10, l
                xor x0, x8, x9
                and x8, x8, x9
                and x9, x0, m
                srwi x5, x5, 1
                add x4, x4, x10
                and x0, x0, l
                add x4, x4, x5
                srwi x9, x9, 1
                add x8, x8, x0
                stw x4, 0x8(d)
                add x8, x8, x9
                add s, s, stride
                stw x8, 0xc(d)
                addi d, d, 0x10
            }
        }
        break;
    }
}

/* Half a pixel vertically: the rounded mean of the two source rows (src and src2), by the
 * alignment.  Hand-written assembly: see the file comment (the mr r28,r31 of the unaligned paths). */
asm void fn_803DAD58(MpvMcArgs *a) {
    nofralloc
    stwu     r1, -0x20(r1)
    stw      r31, 0x1c(r1)
    stw      r30, 0x18(r1)
    stw      r29, 0x14(r1)
    stw      r28, 0x10(r1)
    lwz      r5, 0x24(r3)
    lwz      r6, 0x28(r3)
    clrlwi   r7, r5, 30
    lwz      r4, 0x18(r3)
    cmpwi    r7, 0x2
    lwz      r0, 0x20(r3)
    beq      L_803DAF24
    bge      L_803DAD9C
    cmpwi    r7, 0x0
    beq      L_803DADA8
    bge      L_803DAE7C
    b        L_803DB070
L_803DAD9C:
    cmpwi    r7, 0x4
    bge      L_803DB070
    b        L_803DAFC8
L_803DADA8:
    lis      r8, 0x101
    lis      r7, 0xfeff
    li       r3, 0x4
    addi     r11, r8, 0x101
    subi     r10, r7, 0x102
    mtctr    r3
L_803DADC0:
    lwz      r8, 0x0(r5)
    lwz      r9, 0x0(r6)
    lwz      r28, 0x4(r5)
    add      r5, r5, r0
    lwz      r29, 0x4(r6)
    xor      r7, r8, r9
    and      r3, r7, r10
    and      r9, r8, r9
    xor      r12, r28, r29
    and      r8, r7, r11
    srwi     r3, r3, 1
    and      r7, r28, r29
    add      r8, r3, r8
    and      r3, r12, r10
    add      r9, r9, r8
    and      r8, r12, r11
    srwi     r3, r3, 1
    stw      r9, 0x0(r4)
    add      r3, r3, r8
    add      r6, r6, r0
    add      r3, r7, r3
    stw      r3, 0x4(r4)
    lwz      r8, 0x0(r5)
    lwz      r9, 0x0(r6)
    lwz      r28, 0x4(r5)
    add      r5, r5, r0
    lwz      r29, 0x4(r6)
    xor      r7, r8, r9
    and      r3, r7, r10
    and      r9, r8, r9
    xor      r12, r28, r29
    and      r8, r7, r11
    srwi     r3, r3, 1
    and      r7, r28, r29
    add      r8, r3, r8
    and      r3, r12, r10
    add      r9, r9, r8
    and      r8, r12, r11
    srwi     r3, r3, 1
    stw      r9, 0x8(r4)
    add      r3, r3, r8
    add      r6, r6, r0
    add      r3, r7, r3
    stw      r3, 0xc(r4)
    addi     r4, r4, 0x10
    bdnz     L_803DADC0
    b        L_803DB070
L_803DAE7C:
    lis      r8, 0x101
    lis      r7, 0xfeff
    li       r3, 0x8
    addi     r12, r8, 0x101
    subi     r10, r7, 0x102
    mtctr    r3
    subi     r5, r5, 0x1
    subi     r6, r6, 0x1
L_803DAE9C:
    lwz      r11, 0x4(r5)
    lwz      r30, 0x4(r6)
    lbz      r31, 0x8(r6)
    srwi     r3, r11, 24
    lwz      r7, 0x0(r5)
    srwi     r9, r30, 24
    lwz      r8, 0x0(r6)
    mr       r28, r31
    lbz      r29, 0x8(r5)
    rlwimi   r3, r7, 8, 0, 23
    rlwimi   r9, r8, 8, 0, 23
    rlwimi   r29, r11, 8, 0, 23
    xor      r8, r3, r9
    rlwimi   r28, r30, 8, 0, 23
    and      r7, r8, r10
    and      r9, r3, r9
    xor      r31, r29, r28
    and      r11, r8, r12
    srwi     r7, r7, 1
    add      r5, r5, r0
    and      r3, r31, r10
    and      r8, r31, r12
    add      r7, r7, r11
    add      r6, r6, r0
    add      r9, r9, r7
    srwi     r3, r3, 1
    and      r7, r29, r28
    stw      r9, 0x0(r4)
    add      r3, r3, r8
    add      r3, r7, r3
    stw      r3, 0x4(r4)
    addi     r4, r4, 0x8
    bdnz     L_803DAE9C
    b        L_803DB070
L_803DAF24:
    lis      r8, 0x101
    lis      r7, 0xfeff
    li       r3, 0x8
    addi     r12, r8, 0x101
    subi     r10, r7, 0x102
    mtctr    r3
    subi     r5, r5, 0x2
    subi     r6, r6, 0x2
L_803DAF44:
    lwz      r11, 0x4(r5)
    lwz      r30, 0x4(r6)
    lwz      r7, 0x0(r5)
    srwi     r3, r11, 16
    lhz      r29, 0x8(r5)
    srwi     r9, r30, 16
    lwz      r8, 0x0(r6)
    rlwimi   r3, r7, 16, 0, 15
    lhz      r28, 0x8(r6)
    rlwimi   r29, r11, 16, 0, 15
    rlwimi   r9, r8, 16, 0, 15
    rlwimi   r28, r30, 16, 0, 15
    xor      r8, r3, r9
    add      r5, r5, r0
    and      r7, r8, r10
    xor      r31, r29, r28
    and      r11, r8, r12
    and      r9, r3, r9
    srwi     r7, r7, 1
    and      r3, r31, r10
    add      r7, r7, r11
    and      r8, r31, r12
    add      r9, r9, r7
    srwi     r3, r3, 1
    and      r7, r29, r28
    stw      r9, 0x0(r4)
    add      r3, r3, r8
    add      r6, r6, r0
    add      r3, r7, r3
    stw      r3, 0x4(r4)
    addi     r4, r4, 0x8
    bdnz     L_803DAF44
    b        L_803DB070
L_803DAFC8:
    lis      r8, 0x101
    lis      r7, 0xfeff
    li       r3, 0x8
    addi     r12, r8, 0x101
    subi     r10, r7, 0x102
    mtctr    r3
    subi     r5, r5, 0x3
    subi     r6, r6, 0x3
L_803DAFE8:
    lwz      r31, 0x4(r5)
    lwz      r30, 0x4(r6)
    lwz      r11, 0x8(r5)
    srwi     r3, r31, 8
    lwz      r7, 0x0(r5)
    srwi     r8, r30, 8
    lwz      r9, 0x0(r6)
    srwi     r29, r11, 8
    lwz      r28, 0x8(r6)
    rlwimi   r3, r7, 24, 0, 7
    rlwimi   r8, r9, 24, 0, 7
    rlwimi   r29, r31, 24, 0, 7
    srwi     r28, r28, 8
    add      r5, r5, r0
    xor      r7, r3, r8
    and      r11, r3, r8
    and      r3, r7, r10
    rlwimi   r28, r30, 24, 0, 7
    and      r7, r7, r12
    add      r6, r6, r0
    srwi     r3, r3, 1
    xor      r8, r29, r28
    add      r9, r3, r7
    and      r7, r29, r28
    and      r3, r8, r10
    and      r8, r8, r12
    add      r9, r11, r9
    srwi     r3, r3, 1
    stw      r9, 0x0(r4)
    add      r3, r3, r8
    add      r3, r7, r3
    stw      r3, 0x4(r4)
    addi     r4, r4, 0x8
    bdnz     L_803DAFE8
L_803DB070:
    lwz      r31, 0x1c(r1)
    lwz      r30, 0x18(r1)
    lwz      r29, 0x14(r1)
    lwz      r28, 0x10(r1)
    addi     r1, r1, 0x20
    blr
}

/* Full pixel: copies the 8x8 block, by the alignment (doubles, words, halfwords or shifted words). */
void fn_803DB088(register MpvMcArgs *a) {
    register u8 *s;
    register u32 c0_r0, c0_r3, c0_r8;
    register f64 c0_f0, c0_f1, c0_f2, c0_f3, c0_f4, c0_f5, c0_f6, c0_f7;
    register u32 c1_r0, c1_r3, c1_r4, c1_r5, c1_r6, c1_r7, c1_r8;
    register u32 c2_r0, c2_r3, c2_r4, c2_r6, c2_r7, c2_r8;
    register u32 c3_r0, c3_r3, c3_r4, c3_r6, c3_r7, c3_r8, c3_r9, c3_r10;
    register u32 c4_r0, c4_r3, c4_r4, c4_r6, c4_r7, c4_r8, c4_r9, c4_r10, c4_r11;

    s = a->src;
    __dcbt(s, 0);
    switch ((u32)s & 7) {
    case 0:
        asm {
        @L803DB0B4:
            lwz c0_r0, 0x20(a)
            mr c0_r8, s
            lwz c0_r3, 0x18(a)
            lfdux c0_f1, c0_r8, c0_r0
            lfdux c0_f2, c0_r8, c0_r0
            lfdux c0_f3, c0_r8, c0_r0
            lfdux c0_f4, c0_r8, c0_r0
            lfdux c0_f5, c0_r8, c0_r0
            lfdux c0_f6, c0_r8, c0_r0
            lfd c0_f0, 0x0(s)
            lfdux c0_f7, c0_r8, c0_r0
            stfd c0_f0, 0x0(c0_r3)
            stfd c0_f1, 0x8(c0_r3)
            stfd c0_f2, 0x10(c0_r3)
            stfd c0_f3, 0x18(c0_r3)
            stfd c0_f4, 0x20(c0_r3)
            stfd c0_f5, 0x28(c0_r3)
            stfd c0_f6, 0x30(c0_r3)
            stfd c0_f7, 0x38(c0_r3)
        }
        break;
    case 4:
        asm {
        @L803DB104:
            lwz c1_r0, 0x20(a)
            mr c1_r4, s
            lwz c1_r3, 0x18(a)
            lwzux c1_r7, c1_r4, c1_r0
            lwz c1_r6, 0x0(s)
            lwz c1_r5, 0x4(s)
            lwz c1_r8, 0x4(c1_r4)
            stw c1_r6, 0x0(c1_r3)
            stw c1_r5, 0x4(c1_r3)
            lwzux c1_r6, c1_r4, c1_r0
            lwz c1_r5, 0x4(c1_r4)
            stw c1_r7, 0x8(c1_r3)
            stw c1_r8, 0xc(c1_r3)
            lwzux c1_r7, c1_r4, c1_r0
            lwz c1_r8, 0x4(c1_r4)
            stw c1_r6, 0x10(c1_r3)
            stw c1_r5, 0x14(c1_r3)
            lwzux c1_r6, c1_r4, c1_r0
            lwz c1_r5, 0x4(c1_r4)
            stw c1_r7, 0x18(c1_r3)
            stw c1_r8, 0x1c(c1_r3)
            lwzux c1_r7, c1_r4, c1_r0
            lwz c1_r8, 0x4(c1_r4)
            stw c1_r6, 0x20(c1_r3)
            stw c1_r5, 0x24(c1_r3)
            lwzux c1_r6, c1_r4, c1_r0
            lwz c1_r5, 0x4(c1_r4)
            stw c1_r7, 0x28(c1_r3)
            stw c1_r8, 0x2c(c1_r3)
            lwzux c1_r7, c1_r4, c1_r0
            lwz c1_r8, 0x4(c1_r4)
            stw c1_r6, 0x30(c1_r3)
            stw c1_r5, 0x34(c1_r3)
            stw c1_r7, 0x38(c1_r3)
            stw c1_r8, 0x3c(c1_r3)
        }
        break;
    case 2: case 6:
        asm {
        @L803DB194:
            lwz c2_r4, 0x20(a)
            mr c2_r6, s
            li c2_r0, 0x2
            lwz s, 0x18(a)
            clrrwi c2_r3, c2_r4, 1
            mtctr c2_r0
        @L803DB1AC:
            lhz c2_r4, 0x0(c2_r6)
            lwz c2_r7, 0x2(c2_r6)
            lhz c2_r8, 0x6(c2_r6)
            slwi c2_r4, c2_r4, 16
            rlwimi c2_r4, c2_r7, 16, 16, 31
            slwi c2_r0, c2_r7, 16
            stw c2_r4, 0x0(s)
            or c2_r8, c2_r0, c2_r8
            add c2_r6, c2_r6, c2_r3
            stw c2_r8, 0x4(s)
            lwz c2_r7, 0x2(c2_r6)
            lhz c2_r4, 0x0(c2_r6)
            lhz c2_r8, 0x6(c2_r6)
            slwi c2_r0, c2_r7, 16
            slwi c2_r4, c2_r4, 16
            add c2_r6, c2_r6, c2_r3
            rlwimi c2_r4, c2_r7, 16, 16, 31
            or c2_r8, c2_r0, c2_r8
            stw c2_r4, 0x8(s)
            stw c2_r8, 0xc(s)
            lwz c2_r7, 0x2(c2_r6)
            lhz c2_r4, 0x0(c2_r6)
            lhz c2_r8, 0x6(c2_r6)
            slwi c2_r0, c2_r7, 16
            slwi c2_r4, c2_r4, 16
            add c2_r6, c2_r6, c2_r3
            rlwimi c2_r4, c2_r7, 16, 16, 31
            or c2_r8, c2_r0, c2_r8
            stw c2_r4, 0x10(s)
            stw c2_r8, 0x14(s)
            lwz c2_r7, 0x2(c2_r6)
            lhz c2_r4, 0x0(c2_r6)
            lhz c2_r8, 0x6(c2_r6)
            slwi c2_r0, c2_r7, 16
            slwi c2_r4, c2_r4, 16
            add c2_r6, c2_r6, c2_r3
            rlwimi c2_r4, c2_r7, 16, 16, 31
            or c2_r8, c2_r0, c2_r8
            stw c2_r4, 0x18(s)
            stw c2_r8, 0x1c(s)
            addi s, s, 0x20
            bdnz @L803DB1AC
        }
        break;
    case 1: case 5:
        asm {
        @L803DB258:
            lwz c3_r0, 0x20(a)
            subi s, s, 0x1
            lwz c3_r4, 0x18(a)
            slwi c3_r3, c3_r0, 1
            dcbt s, c3_r0
            lwz c3_r6, 0x0(s)
            lwz c3_r7, 0x4(s)
            lbz c3_r8, 0x8(s)
            dcbt s, c3_r3
            slwi c3_r6, c3_r6, 8
            lwzux c3_r9, s, c3_r0
            rlwimi c3_r6, c3_r7, 8, 24, 31
            rlwimi c3_r8, c3_r7, 8, 0, 23
            lwz c3_r7, 0x4(s)
            lbz c3_r10, 0x8(s)
            stw c3_r6, 0x0(c3_r4)
            stw c3_r8, 0x4(c3_r4)
            dcbt s, c3_r3
            slwi c3_r9, c3_r9, 8
            lwzux c3_r6, s, c3_r0
            rlwimi c3_r9, c3_r7, 8, 24, 31
            rlwimi c3_r10, c3_r7, 8, 0, 23
            lwz c3_r7, 0x4(s)
            lbz c3_r8, 0x8(s)
            stw c3_r9, 0x8(c3_r4)
            stw c3_r10, 0xc(c3_r4)
            dcbt s, c3_r3
            slwi c3_r6, c3_r6, 8
            lwzux c3_r9, s, c3_r0
            rlwimi c3_r6, c3_r7, 8, 24, 31
            rlwimi c3_r8, c3_r7, 8, 0, 23
            lwz c3_r7, 0x4(s)
            lbz c3_r10, 0x8(s)
            stw c3_r6, 0x10(c3_r4)
            stw c3_r8, 0x14(c3_r4)
            dcbt s, c3_r3
            slwi c3_r9, c3_r9, 8
            lwzux c3_r6, s, c3_r0
            rlwimi c3_r9, c3_r7, 8, 24, 31
            rlwimi c3_r10, c3_r7, 8, 0, 23
            lwz c3_r7, 0x4(s)
            lbz c3_r8, 0x8(s)
            stw c3_r9, 0x18(c3_r4)
            stw c3_r10, 0x1c(c3_r4)
            dcbt s, c3_r3
            slwi c3_r6, c3_r6, 8
            lwzux c3_r9, s, c3_r0
            rlwimi c3_r6, c3_r7, 8, 24, 31
            rlwimi c3_r8, c3_r7, 8, 0, 23
            lwz c3_r7, 0x4(s)
            lbz c3_r10, 0x8(s)
            stw c3_r6, 0x20(c3_r4)
            stw c3_r8, 0x24(c3_r4)
            dcbt s, c3_r3
            slwi c3_r9, c3_r9, 8
            lwzux c3_r6, s, c3_r0
            rlwimi c3_r9, c3_r7, 8, 24, 31
            rlwimi c3_r10, c3_r7, 8, 0, 23
            lwz c3_r7, 0x4(s)
            slwi c3_r6, c3_r6, 8
            lbz c3_r8, 0x8(s)
            rlwimi c3_r6, c3_r7, 8, 24, 31
            rlwimi c3_r8, c3_r7, 8, 0, 23
            stw c3_r9, 0x28(c3_r4)
            stw c3_r10, 0x2c(c3_r4)
            lwzux c3_r9, s, c3_r0
            lwz c3_r7, 0x4(s)
            slwi c3_r9, c3_r9, 8
            lbz c3_r10, 0x8(s)
            rlwimi c3_r9, c3_r7, 8, 24, 31
            rlwimi c3_r10, c3_r7, 8, 0, 23
            stw c3_r6, 0x30(c3_r4)
            stw c3_r8, 0x34(c3_r4)
            stw c3_r9, 0x38(c3_r4)
            stw c3_r10, 0x3c(c3_r4)
        }
        break;
    case 3: case 7:
        asm {
        @L803DB388:
            lwz c4_r0, 0x20(a)
            subi s, s, 0x3
            lwz c4_r4, 0x18(a)
            slwi c4_r3, c4_r0, 1
            dcbt s, c4_r0
            lwz c4_r6, 0x0(s)
            lwz c4_r7, 0x4(s)
            lwz c4_r8, 0x8(s)
            dcbt s, c4_r3
            slwi c4_r6, c4_r6, 24
            lwzux c4_r9, s, c4_r0
            rlwimi c4_r6, c4_r7, 24, 8, 31
            srwi c4_r8, c4_r8, 8
            lwz c4_r10, 0x4(s)
            rlwimi c4_r8, c4_r7, 24, 0, 7
            lwz c4_r11, 0x8(s)
            stw c4_r6, 0x0(c4_r4)
            stw c4_r8, 0x4(c4_r4)
            dcbt s, c4_r3
            slwi c4_r9, c4_r9, 24
            lwzux c4_r6, s, c4_r0
            srwi c4_r11, c4_r11, 8
            rlwimi c4_r9, c4_r10, 24, 8, 31
            lwz c4_r7, 0x4(s)
            rlwimi c4_r11, c4_r10, 24, 0, 7
            lwz c4_r8, 0x8(s)
            stw c4_r9, 0x8(c4_r4)
            stw c4_r11, 0xc(c4_r4)
            dcbt s, c4_r3
            slwi c4_r6, c4_r6, 24
            lwzux c4_r9, s, c4_r0
            srwi c4_r8, c4_r8, 8
            rlwimi c4_r6, c4_r7, 24, 8, 31
            lwz c4_r10, 0x4(s)
            rlwimi c4_r8, c4_r7, 24, 0, 7
            lwz c4_r11, 0x8(s)
            stw c4_r6, 0x10(c4_r4)
            stw c4_r8, 0x14(c4_r4)
            dcbt s, c4_r0
            slwi c4_r9, c4_r9, 24
            lwzux c4_r6, s, c4_r0
            srwi c4_r11, c4_r11, 8
            rlwimi c4_r9, c4_r10, 24, 8, 31
            lwz c4_r7, 0x4(s)
            rlwimi c4_r11, c4_r10, 24, 0, 7
            lwz c4_r8, 0x8(s)
            stw c4_r9, 0x18(c4_r4)
            stw c4_r11, 0x1c(c4_r4)
            dcbt s, c4_r3
            slwi c4_r6, c4_r6, 24
            lwzux c4_r9, s, c4_r0
            srwi c4_r8, c4_r8, 8
            rlwimi c4_r6, c4_r7, 24, 8, 31
            lwz c4_r10, 0x4(s)
            rlwimi c4_r8, c4_r7, 24, 0, 7
            lwz c4_r11, 0x8(s)
            stw c4_r6, 0x20(c4_r4)
            stw c4_r8, 0x24(c4_r4)
            dcbt s, c4_r3
            slwi c4_r9, c4_r9, 24
            lwzux c4_r6, s, c4_r0
            srwi c4_r11, c4_r11, 8
            rlwimi c4_r9, c4_r10, 24, 8, 31
            lwz c4_r8, 0x8(s)
            rlwimi c4_r11, c4_r10, 24, 0, 7
            lwz c4_r7, 0x4(s)
            slwi c4_r6, c4_r6, 24
            srwi c4_r8, c4_r8, 8
            stw c4_r9, 0x28(c4_r4)
            rlwimi c4_r6, c4_r7, 24, 8, 31
            rlwimi c4_r8, c4_r7, 24, 0, 7
            stw c4_r11, 0x2c(c4_r4)
            lwzux c4_r9, s, c4_r0
            lwz c4_r11, 0x8(s)
            slwi c4_r9, c4_r9, 24
            lwz c4_r10, 0x4(s)
            srwi c4_r11, c4_r11, 8
            stw c4_r6, 0x30(c4_r4)
            rlwimi c4_r9, c4_r10, 24, 8, 31
            rlwimi c4_r11, c4_r10, 24, 0, 7
            stw c4_r8, 0x34(c4_r4)
            stw c4_r9, 0x38(c4_r4)
            stw c4_r11, 0x3c(c4_r4)
        }
        break;
    }
}
