"""Wave 44 (w5): fn_804A09D0 round 2: the round-1 shapes under scoped optimizer pragmas, alone and in pairs."""
import os, itertools
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RpMatFX_W44e.py")).read())
SH = dict(REPL)
SH["base"] = []
SIG = "void *fn_804A09D0(void *dstObject, const void *srcObject, s32 offset, s32 size) {"
P = {"cse": ("opt_common_subs", "off"), "licm": ("opt_loop_invariants", "off"), "life": ("opt_lifetimes", "off"),
     "prop": ("opt_propagation", "off"), "ptr": ("opt_pointer_analysis", "on"), "sr": ("opt_strength_reduction", "off"),
     "dead": ("opt_dead_assignments", "off")}
REPL = {}
combos = [(k,) for k in P] + list(itertools.combinations(list(P), 2))
for sk in ("base", "flag_blk", "off_blk", "idx", "dst_top", "int_i"):
    for c in combos:
        pre = "".join("#pragma %s %s\n" % P[k] for k in c)
        post = "".join("#pragma %s reset\n" % P[k][0] for k in c)
        REPL[sk + "_" + "+".join(c)] = SH[sk] + [(SIG, pre + SIG), ("    return dstObject;\n}\n", "    return dstObject;\n}\n" + post)]
