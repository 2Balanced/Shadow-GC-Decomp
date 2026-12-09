"""Wave 60 (C3): fn_803C4ADC, direct-index form: colsim's second solution (W60C3 notes) is one
history pointer with a single node live through the whole function (no partial restored value)
plus `add` numbered above the declared locals.  These give one history pointer a single node:
the copy/restore pair dropped for it and the final stores stepping it."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_adpcm_W60C3b.py"), encoding="utf-8").read())
def P(text, pr):
    return "".join("#pragma %s off\n" % p for p in pr) + text + "".join("#pragma %s reset\n" % p for p in pr)
def single(w, how):
    h = "h" + w
    hist = "hist" + w
    def f(rest):
        rest = rest.replace("        %s = %s;\n" % (hist, h), "", 1)
        if how == "step":
            s1, s2 = ("s1L", "s2L") if w == "L" else ("s1R", "s2R")
            rest = rest.replace("    %s[0] = %s;\n    %s[1] = %s;\n" % (hist, s1, hist, s2),
                                "    *%s++ = %s;\n    *%s = %s;\n" % (hist, s1, hist, s2), 1)
        return rest
    return f
REPL = {"base": [(OFN, OFN)]}
for nm, o in (("cur", B), ("both", O1)):
    for w in ("L", "R"):
        o2 = [n for n in o if n != "h" + w]
        for how in ("step", "none"):
            for pk, pr in (("", ()), ("da", ("opt_dead_assignments",)), ("np", ("opt_propagation",))):
                REPL["%s%s_%s%s" % (how, w, nm, pk)] = [(OFN, P(make(o2, "direct", None, single(w, how)), pr))]
# RESULTS (wave 60): 142+ rows, 151 instructions (one node per history pointer drops an instruction).
