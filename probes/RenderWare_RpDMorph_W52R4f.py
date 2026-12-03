"""Wave 52 (R4): fn_80443A74, the normal loop inline with the run counter (and point/k) passed by
value from the caller (wave 51: a by-value parameter counter also gives the copied zero)."""
import itertools, os
SCORE = ["fn_80443A74"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RenderWare_RpDMorph_W52R4e.py")).read().split("REPL = {")[0])
REPL = {"cur": []}
PS.update({"r": "u32 run", "p": "u32 point", "k": "u32 k"})
for extra, inits in (("r", "    u32 point = run;\n    u32 k = 0;\n"), ("r", "    u32 k = 0;\n    u32 point = run;\n"),
                     ("rk", "    u32 point = run;\n"), ("kr", "    u32 point = run;\n"), ("rp", "    u32 k = 0;\n"),
                     ("rpk", ""), ("kpr", ""), ("pr", "    u32 k = 0;\n")):
    for pos in ("front", "back"):
        pp = (extra + "ndtf") if pos == "front" else ("ndtf" + extra)
        args = ", ".join("0" if c in "rpk" else AS[c] for c in pp)
        fn = "static inline void DMorphRunsN(%s) {\n%s%s}\n\n" % (", ".join(PS[c] for c in pp), inits, BODY)
        REPL["%s_%s_%d" % (extra, pos, len(REPL))] = [(FN, fn + FN.replace(BLK, CALL % args))]
