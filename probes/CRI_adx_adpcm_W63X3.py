"""adx_adpcm wave 63 (X3): compiler-version and flag sweep (tools/versweep.py), no source change.
Question: was the unit built with another GC version or other flags?  Its open functions
(fn_803C4ADC 25 rows, fn_803C4D3C 39) differ from retail in register colours only.

Commands (one process each; tables in build/t/vs_adx_*.tsv):
  python tools/versweep.py -u CRI/adx_adpcm -j 24                                 # 20 versions x 61 one-axis sets
  python tools/versweep.py -u CRI/adx_adpcm --grid O,fp,lmw,sched,opt \\
      --values "O=-O4,s|-O3|-O3,p|-O2|-O2,p" --values "fp=off" --values "lmw=off" \\
      --values "opt=nopeephole|nolifetimes|noprop|nocse|nodead|noloop|nostrength"   # 576 sets x 20 versions
  python tools/versweep.py -u CRI/adx_adpcm -p CRI_adx_adpcm_W62C3b:direct,dir_ord -p CRI_adx_adpcm_W62C3:direct
  (and the grid on dir_ord and W62C3 direct with -V 1.3,1.3.2,2.0,2.7 --novariant-src)
This table only makes the sweep re-runnable through pprobe/versweep (REPL "base" = src)."""
SCORE = ["fn_803C4ADC", "fn_803C4D3C"]
REPL = {"base": []}

# RESULTS (wave 63).  Rows per function, the unit's own flags (cflags_cri_adx) per version:
#   version          total  803C4A78  803C4ADC  803C4D3C  803C502C
#   1.0 1.1 1.2.5     466     11       141/159   158/192   156/137   (1.2.5n alike; 1.1p1 490)
#   1.3 ... 2.7        64      0        25/152    39/188     0/85    (1.3, 1.3.2, 1.3.2r, 2.0, 2.0p1, 2.5,
#                                                                     2.6, 2.7: one object)
#   3.0a3 ... 3.0a5.2 329     12       104/145   160/183    53/79    (all seven 3.0 builds alike)
# Retail saves from r19 / r18 and has no stack slots in the two decoders; every 1.3-2.7 compile of the
# configured set has the same frames, so only colours differ.
# One axis at a time on GC/2.7 (unit rows; 803C4ADC/803C4D3C; matched of 2): identical to the
# configured build (64; 25/39; 2): -O4,p, every -inline value (the unit has nothing to inline),
#   fp on/off, proc gekko/750, lmw=on, sched=on, opt=nodeadcode, opt=nostrength, opt=speed, every
#   -str value, pool=off, -sym on, -common on, -char unsigned, -enum min, -Cpp_exceptions on,
#   -align array, -model other.
#   sdata=8 78 (the dispatcher's global, 14 rows); opt=nolifetimes 104 (40/64); lmw=off 114 (44/53);
#   opt=noloop 181; -O4,s/-O4/opt=space 206 (29/177); opt=nodeadstore/nodead 208; opt=nocse/noprop
#   224; proc=603e 258, generic 265 (another scheduling model); sched=off 325; opt=nopeephole 347;
#   -O1 435; -O3,p 448; -O3 453; -O2 476; -O2,p 514.
# Grid (11,520 compiles, 389 distinct objects): no HIT; the best for both decoders is the configured
#   set (25, 39); every group again lists 1.3-2.7 together.
# Leads: W62C3b dir_ord (fn_803C4D3C 45) and direct (121), W62C3 direct (fn_803C4ADC 31): their best is
#   the configured set in every version and set (direct's fn_803C4D3C 58 under opt=nodeadstore, with
#   the mono decoder lost).  No HIT.
# Conclusion: GC/1.3 to 2.7 (all eight builds) compile this unit identically, under every set swept;
# no version or flag moves a colour.  Nothing applied to configure.py.
