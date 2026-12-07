import importlib.util, os
spec = importlib.util.spec_from_file_location('w', os.path.join('probes', 'CRI_mpv_vlc_w53c1a.py'))
W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)
A280, C280 = W.A280, W.C280
NEWP = W.NEW.replace("work - ", "p - ")
FN = "void fn_803DE34C(u8 *work) {\n"
D = FN + "    u8 *p;\n"
END = "\n/* The decoder's own check at MPV_Init"
def pr(on, off):
    return [(FN, on + D), (END, off + END)]
base = [(W.OLD, NEWP), (A280 + C280, A280 + "        p = work + 0x300;\n" + C280)]
REPL = {}
for k, a, b in (("ol1", "#pragma optimization_level 1\n", "#pragma optimization_level reset\n"),
                ("ol2", "#pragma optimization_level 2\n", "#pragma optimization_level reset\n"),
                ("ol3", "#pragma optimization_level 3\n", "#pragma optimization_level reset\n"),
                ("all", "#pragma opt_propagation off\n#pragma opt_common_subs off\n#pragma opt_lifetimes off\n#pragma opt_dead_assignments off\n", "#pragma opt_propagation reset\n#pragma opt_common_subs reset\n#pragma opt_lifetimes reset\n#pragma opt_dead_assignments reset\n"),
                ("str", "#pragma opt_strength_reduction off\n", "#pragma opt_strength_reduction reset\n"),
                ("glo", "#pragma global_optimizer off\n", "#pragma global_optimizer reset\n"),
                ("lt", "#pragma opt_lifetimes off\n", "#pragma opt_lifetimes reset\n"),
                ("pa", "#pragma opt_pointer_analysis on\n", "#pragma opt_pointer_analysis reset\n"),
                ):
    REPL[k] = base + pr(a, b)
SCORE = ["fn_803DE34C"]
