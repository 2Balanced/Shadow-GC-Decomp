/* CRI MPV: picture and slice scanning, 0x803D72D4..0x803D7940 (range c4, wave 45).
 * fn_803D72D4 and fn_803D7654 (called by Sofdec's demultiplexer, fn_803F4D04) check the slice
 * header behind a first-slice start code and walk its first macroblock address increment with the
 * VLC table in .data (lbl_80569028), then search on for the next picture, sequence or group start
 * code (fn_803D7038, class mask 0xCC).  The start of the file is where the start-code search
 * (mpv_sc.c) ends; its end is the error setter fn_803D7940, which the next file (mpv_err.c)
 * expands into fn_803D79C8.  The cut between this file and mpv_sc.c is the least certain of the
 * range: nothing of mpv_sc.c is small enough to have been expanded here, so the two could also be
 * one file.  .data: the VLC table.
 * Built with cflags_cri_mpv.  Status: NonMatching (neither function is written yet; they use the
 * peek-and-skip form of the bit reader of mpv_api.c's fn_803D7EC4). */
#include "CRI/c4.h"
