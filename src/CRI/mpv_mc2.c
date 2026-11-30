/* CRI MPV: the second set of motion-compensation routines, 0x803DFA6C..0x803E0CB4 (range c4,
 * wave 45).  fn_803DFA6C fills the two tables of motion-compensation routines (lbl_805CA940 with
 * the routines of mpv_mc.c, lbl_805CA920 with this file's); the four routines after it copy or
 * average a predicted block (.data: the jump table of fn_803E0654's switch).  The next file
 * starts at fn_803E0CB4 (range c5), whose .rodata begins on an 8-byte boundary after this range's.
 * Built with cflags_cri_mpv.  Status: NonMatching (fn_803DFAF8, fn_803DFD24, fn_803E0194 and
 * fn_803E0654 are not written yet). */
#include "CRI/c4.h"

void fn_803DB088(void);
void fn_803DA96C(void);
void fn_803DAD58(void);
void fn_803DA83C(void);
void fn_803E0654(void);
void fn_803DFD24(void);
void fn_803E0194(void);
void fn_803DFAF8(void);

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
