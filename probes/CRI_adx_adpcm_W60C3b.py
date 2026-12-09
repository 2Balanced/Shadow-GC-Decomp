"""Wave 60 (C3): fn_803C4ADC, direct-index form (W60C3): the history pointers' restores placed
where the table address is dead (after the block loop), so the restored histL/histR value is no
longer a neighbour of the address (colsim: the address needs exactly one neighbour fewer)."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_adpcm_W60C3.py"), encoding="utf-8").read())
RL = "        histL = hL;\n"
RR = "        histR = hR;\n"
FIN = "    histL[0] = s1L;\n"
def after(which):
    def f(rest):
        add = ""
        for w in which:
            rest = rest.replace({"L": RL, "R": RR}[w], "", 1)
            add += {"L": "    histL = hL;\n", "R": "    histR = hR;\n"}[w]
        return rest.replace(FIN, add + FIN, 1)
    return f
def moved(rest):
    # restore histL at the top of the block loop instead of its end
    rest = rest.replace(RL, "", 1)
    return rest.replace("    for (i = 0; i < nblk; i++) {\n", "    for (i = 0; i < nblk; i++) {\n        histL = hL;\n", 1)
REPL = {"base": [(OFN, OFN)]}
for nm, o in (("cur", B), ("both", O1)):
    for w in ("L", "R", "LR"):
        REPL["aft%s_%s" % (w, nm)] = [(OFN, make(o, "direct", None, after(w)))]
    REPL["topL_%s" % nm] = [(OFN, make(o, "direct", None, moved))]
# RESULTS (wave 60): all 127-186 rows (fn_803C4ADC 28 at the time): the restore after the loop or at the block top
# is folded by the front end.
