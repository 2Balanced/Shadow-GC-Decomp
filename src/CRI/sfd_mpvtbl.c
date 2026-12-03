/* CRI Sofdec SFD: the frame rate and drop-frame tables of the video (MPV) module, .rodata
 * 0x80518708-0x80518770 (wave 51). Only CRI/sfd_mpv.c reads them (fn_803F567C, fn_803F5858,
 * fn_803F6A70), but always through their own addresses: GC/2.7 reaches .rodata objects of its own
 * unit through a pooled base once a function uses three of them, as fn_803F567C does, and retail
 * does not, so the tables were compiled apart from the module. Their place between that module's
 * .rodata and CRI/sfd_hn.c's, with four bytes of padding behind them, is a file of its own. The
 * file name is invented; no code. */
#include <dolphin/types.h>

/* Frames per second by frame rate index (the drop-frame rates count 30). */
const s32 lbl_80518708[9] = {0, 24, 24, 25, 30, 30, 50, 60, 60};

/* Frame counts of a drop-frame time code at 29.97 and 59.94 frames per second: an hour, ten
 * minutes, the first minute of ten and the others, a second, a nominal second, the minutes per
 * group and the frames dropped each minute (SfdMpvDf in CRI/sfd_mpv.c). */
const s32 lbl_8051872C[8] = {0x1A574, 0x463E, 0x708, 0x706, 0x1C, 0x1E, 0xA, 2};
const s32 lbl_8051874C[8] = {0x34AE8, 0x8C7C, 0xE10, 0xE0C, 0x38, 0x3C, 0xA, 4};
