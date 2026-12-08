# Wave 58 C1: p = work + 0x300 after the 0x280 store, with back-end pragmas scoped to fn_803DE34C.
import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w58c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, tail, d, A280, FN, END = A.OLD, A.tail, A.d, A.A280, A.FN, A.END
def prv(ps):
    return [(FN, "".join("#pragma %s\n" % p for p in ps) + FN), (END, END + "".join("#pragma %s reset\n" % p.split()[0] for p in ps))]
P1 = d("p") + [(OLD, A280 + "        p = work + 0x300;\n" + tail("p"))]
REPL = {}
for k, ps in {"go": ["global_optimizer off"], "ph": ["peephole off"], "sr": ["opt_strength_reduction off"],
              "li": ["opt_loop_invariants off"], "ul": ["opt_unroll_loops off"], "sc": ["scheduling off"],
              "go_cs": ["global_optimizer off", "opt_common_subs on"]}.items():
    REPL["p1_" + k] = P1 + prv(ps)
SCORE = ["fn_803DE34C"]
