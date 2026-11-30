# Wave 44: the DVD read (fn_8047AC10): the optimizer pragmas, alone and in pairs, over W44b's
# t1_r1_c1 (retail's instructions; position and length words in other volatile registers).
import itertools, importlib.util, os
def _load(n):
    p = os.path.join(os.path.dirname(__file__), n + ".py")
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load("RenderWare_RtFSystDVD_W44"); _b = _load("RenderWare_RtFSystDVD_W44b")
SCORE = ["fn_8047AC10"]
HEAD = "u32 fn_8047AC10(RtFile *file, void *buffer, u32 size) {"
TAIL = "/* Writing is not supported on the DVD. */"
BASE = [(_m.TOLD, _b.T["t1"]), (_m.ROLD, _b.R["r1"]), (_b.COLD, _b.C["c1"])]
PR = {"cse": ("opt_common_subs", "off"), "licm": ("opt_loop_invariants", "off"), "life": ("opt_lifetimes", "off"),
      "prop": ("opt_propagation", "off"), "ptr": ("opt_pointer_analysis", "on"), "sr": ("opt_strength_reduction", "off"),
      "dead": ("opt_dead_assignments", "off"), "dc": ("opt_dead_code", "off"), "peep": ("peephole", "off"), "sched": ("scheduling", "off")}
REPL = {"base": BASE}
for n in (1, 2):
    for combo in itertools.combinations(PR, n):
        pre = "".join("#pragma %s %s\n" % PR[k] for k in combo)
        post = "".join("#pragma %s reset\n" % PR[k][0] for k in combo)
        REPL["+".join(combo)] = BASE + [(HEAD, pre + HEAD), (TAIL, post + TAIL)]
