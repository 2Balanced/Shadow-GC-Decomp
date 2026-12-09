"""cftcnv wave 63 (X3): compiler-version and flag sweep (tools/versweep.py), no source change.
Question: was the unit built with another GC version or other flags?  Retail's fn_804091B4 and
fn_8040977C save from r15 (stmw r15) and spill one value more than GC/2.7 does here (7 and 6 stack
slots below the save area; ours r14 with 6 and 5).

Commands (one process each; tables in build/t/vs_cftcnv_*.tsv):
  python tools/versweep.py -u CRI/cftcnv -j 24                                   # 20 versions x 61 one-axis sets
  python tools/versweep.py -u CRI/cftcnv --grid O,fp,lmw,sched,opt \\
      --values "O=-O4,s|-O3|-O3,p|-O2|-O2,p" --values "fp=off" --values "lmw=off" \\
      --values "opt=nopeephole|nolifetimes|noprop|nocse|nodead|noloop|nostrength"   # 576 sets x 20 versions
  python tools/versweep.py -u CRI/cftcnv -p CRI_cftcnv_W62C5a:l48,sh_mid_s -p CRI_cftcnv_W62C8a:g14e,g14e_only
  (and the same grid on the leads with -V 1.3.2,2.0,2.5,2.6,2.7 --novariant-src)
  python tools/versweep.py -u CRI/cftcnv -V 2.7 -s base -p CRI_cftcnv_W60C5b    # per-function pragmas
This table only makes the sweep re-runnable through pprobe/versweep (REPL "base" = src)."""
SCORE = ["fn_804091B4", "fn_8040977C"]
REPL = {"base": []}

# RESULTS (wave 63).  Cells: rows/instructions r<first saved GPR> <slots below the save area>.
# The unit's own flags (cflags_cri_sf) per version; retail: fn_804091B4 370 ins r15 7 slots,
# fn_8040977C 322 ins r15 6 slots.
#   version  total  80408680  80408740  80408BB8  80408F2C  804091B4      8040977C      80409C84  80409D20
#   1.0      1561   38        355       329       280       194/345 r14 7 223/300 r14 6 25        117   (1.1, 1.2.5 alike;
#   1.1p1    1646   37        355       355       290       197/345 r14 7 271/300 r14 6 24        117    1.2.5n 1560)
#   1.3       983    0        327       198       102       133/365 r14 6 163/319 r14 5  5         55
#   1.3.2     303    0          0         0         0       133/365 r14 6 165/319 r14 5  5          0
#   1.3.2r    839    0        192       154       141       133/365 r14 6 165/319 r14 5  5         49
#   2.0       298    0          0         0         0       133/365 r14 6 165/319 r14 5  0          0   (2.5, 2.6, 2.7 identical)
#   2.0p1     980    0        327       198       102       133/365 r14 6 165/319 r14 5  0         55
#   3.0a3*   1203    3        331       319       136       142/370 r14 6 182/326 r14 5  1         89   (all seven 3.0 builds
#                                                                                                         identical)
# So only GC/2.0, 2.5, 2.6 and 2.7 give 6/8; 1.3.2 loses fn_80409C84 to its old prologue order (the
# stw r0/r31 saves before the const parameter's load, 5 rows); 3.0 saves the GPRs through a call of
# the runtime's _savegpr_14 (retail: stmw; also with -use_lmw_stmw on); 1.0-1.2.5n compile the asm
# functions to 300-345 instructions.  The two open functions score alike in 1.3.2-2.7 (1.3:
# fn_8040977C 163).
# One axis at a time on GC/2.7 (rows of the unit; fn_804091B4 / fn_8040977C; matched functions):
#   O=-O4,p, inline auto/noauto/on/all/level=5, fp=on, proc=gekko, lmw=on, sched=on, opt=nodeadcode,
#   opt=noloop, opt=speed, every -str variant, -sym on, -common on, -char unsigned, -enum min,
#   -Cpp_exceptions on, -model other: identical to the configured build (298; 133 / 165; 6/8).
#   -align array 299 (fn_80408680 1 row); lmw=off 309 (138/371, 171/325: saves through _savegpr_14);
#   opt=nodeadstore/nodead 320; opt=nolifetimes 330; inline deferred 364 (.bss order); opt=noprop 410;
#   sdata=8 506; opt=nopeephole 528; opt=nocse 564; fp=off 595; inline=off 740 (cft_clip called);
#   -O4,s / -O4 / opt=space 747 (fn_8040977C 161); opt=nostrength 825; pool=off 862; sched=off 1023
#   (fn_804091B4 131: its entry block comes out unscheduled, retail's is scheduled); -O3 1143 (131 /
#   172); -O3,p 1027; -O2 1252; -O2,p 1208 (130/371 / 199); -O1 1522.  proc 750/603e/generic: build
#   error "illegal instruction for this processor" (the paired-single asm) in 1.0-2.7; -volatileasm,
#   -ipa, -lang c99 exist only in 3.0; every version accepts every -opt sub-option above.
# Grid (11,520 compiles, 1,378 distinct objects): no HIT.  Frames seen for fn_804091B4: r14 6 slots
#   (8,640 compiles, 365..395 instructions, best 125 rows by -O2,p + -opt nopeephole on 1.3.2 with all
#   six matched functions lost), r14 8 (2,160, 1.0-1.2.5n), r14 7 (720, 1.0-1.2.5n).  fn_8040977C:
#   r14 5 (8,220, best 161 by -O4,s), r14 7/6 (1.0-1.2.5n), r14 4 (3.0 with -O2).  No compile of the
#   current source saves from r15.
# Leads (one axis at a time on all versions, and the grid on 1.3.2-2.7): W62C5a sh_mid_s's 36 rows
#   (fn_8040977C) are the best of every set (next 39 with deferred inlining in 1.3.2/1.3.2r, 41 with
#   -opt nopeephole; -O4,s 245); l48 48 likewise.  W62C8a g14e (extern Sint32 cft_r14 asm("r14"))
#   and g14e_only are the only sources whose frames are retail's: r15 7 / r15 6 in 714 and 806 of
#   their 838 compiles (1.3 to 3.0a5.2; 1.0-1.2.5n reject the asm("r14") declaration), r15 6 or
#   r15 5 in the rest (-O4,s, sdata=8).  Best fn_804091B4: g14e 229 (-O4,s, 4 matched lost; 233
#   configured), g14e_only 124 (-O2,p nopeephole, 6 lost; 130 configured); fn_8040977C 152 (1.3) to
#   154.  No HIT.
# Per-function pragmas on the current source (W60C5b's table, GC/2.7): prop, cse, li, lt, dc, da, sr,
#   pa 298 (no change); peep 299; sch 303 (fn_804091B4 131, unscheduled entry); osz 294 (fn_8040977C
#   161); ol2 326; ol1 351; ol0 build error.  Frames unchanged (r14 6 / r14 5) in every one.
# Conclusion: neither another compiler version nor any flag explains the extra spill and stmw r15;
# the unit is GC/2.0-2.7 with cflags_cri_sf.  Nothing applied to configure.py.
