# Wave 58 C1: p = work + k with the offset k in a variable (opt_propagation off keeps it a register):
# add propagation folds an ADD only into uses whose immediate is zero, so p is kept.
import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w58c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, tail, d, pr, A280, FN, END = A.OLD, A.tail, A.d, A.pr, A.A280, A.FN, A.END
DK = [(FN, FN + "    u8 *p;\n    s32 k;\n")]
REPL = {}
for pk, ps in {"np": [], "pr": ["opt_propagation"], "pl": ["opt_propagation", "opt_lifetimes"], "pd": ["opt_propagation", "opt_dead_assignments"]}.items():
    REPL["k1_" + pk] = DK + [(OLD, A280 + "        k = 0x300;\n        p = work + k;\n" + tail("p"))] + pr(ps)
    REPL["k0_" + pk] = DK + [(OLD, "        k = 0x300;\n" + A280 + "        p = work + k;\n" + tail("p"))] + pr(ps)
    REPL["kt_" + pk] = DK + [("    if (work != NULL) {\n", "    k = 0x300;\n    if (work != NULL) {\n"), (OLD, A280 + "        p = work + k;\n" + tail("p"))] + pr(ps)
SCORE = ["fn_803DE34C"]
