"""Wave 60 (C3): fn_803C4ADC, direct-index form: colsim needs the table address one neighbour
fewer, and the only neighbour it could lose while the others keep theirs is a history pointer's
restored value (v35/v37, live at the block end and after the loop): restored after the loop
instead, histL would be live at the entry and after the loop only, where the address is dead.
Placed there plainly the front end folds `hL = histL ... histL = hL` (W60C3b: both nodes go);
these keep the restore with optimizer pragmas scoped to the function."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_adpcm_W60C3b.py"), encoding="utf-8").read())
def P(text, pr):
    return "".join("#pragma %s off\n" % p for p in pr) + text + "".join("#pragma %s reset\n" % p for p in pr)
REPL = {"base": [(OFN, OFN)]}
PRS = {"np": ("opt_propagation",), "lt": ("opt_lifetimes",), "da": ("opt_dead_assignments",),
       "nplt": ("opt_propagation", "opt_lifetimes"), "npda": ("opt_propagation", "opt_dead_assignments"),
       "cs": ("opt_common_subs",), "npcs": ("opt_propagation", "opt_common_subs")}
for nm, o in (("cur", B), ("both", O1)):
    for w in ("L", "R"):
        for pk, pr in PRS.items():
            REPL["aft%s_%s_%s" % (w, nm, pk)] = [(OFN, P(make(o, "direct", None, after(w)), pr))]
    for pk, pr in PRS.items():
        REPL["d_%s_%s" % (nm, pk)] = [(OFN, P(make(o, "direct", None), pr))]
# RESULTS (wave 60): all worse than without the pragmas; best d_cur_lt 46.
