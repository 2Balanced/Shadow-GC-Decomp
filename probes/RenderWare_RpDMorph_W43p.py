"""Wave 43, RenderWare/RpDMorph: optimizer pragmas scoped to one function (fn_80443A74, fn_80444088, fn_804443A0), each pragma alone and
the first five in pairs; best: opt_common_subs off 42->40 for fn_80443A74, opt_strength_reduction off 30->28 for fn_804443A0."""
import itertools
import re

SCORE = ['fn_80443A74', 'fn_80444088', 'fn_804443A0']
SRC = open("src/RenderWare/RpDMorph.c", newline="").read().replace("\r\n", "\n")
PRAGMAS = [("opt_common_subs", "off"), ("opt_loop_invariants", "off"), ("opt_lifetimes", "off"),
           ("opt_pointer_analysis", "on"), ("opt_propagation", "off"), ("opt_strength_reduction", "off"),
           ("opt_dead_assignments", "off"), ("opt_dead_code", "off"), ("scheduling", "off"),
           ("opt_unroll_loops", "off"), ("opt_vectorize_loops", "off")]
COMBOS = [(p,) for p in PRAGMAS] + list(itertools.combinations(PRAGMAS[:5], 2))
REPL = {}
for sym in SCORE:
    m = re.search(r"^[A-Za-z_][^\n;]*\b" + sym + r"\(([^)]*)\)\s*\{\n", SRC, re.M)
    if not m:
        continue
    body = SRC[m.start():SRC.index("\n}\n", m.end()) + 3]
    for combo in COMBOS:
        pre = "".join("#pragma %s %s\n" % pv for pv in combo)
        post = "".join("#pragma %s reset\n" % p for p, v in combo)
        name = sym[3:] + "_" + "_".join(p.replace("opt_", "")[:8] for p, v in combo)
        REPL[name] = [(body, pre + body + post)]
