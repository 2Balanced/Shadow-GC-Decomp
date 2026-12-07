import importlib.util, os
spec = importlib.util.spec_from_file_location('w', os.path.join('probes', 'CRI_mpv_vlc_w53c1a.py'))
W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)
A280, C280 = W.A280, W.C280
NEWP = W.NEW.replace("work - ", "p - ")
FN = "void fn_803DE34C(u8 *work) {\n"
D = FN + "    u8 *p;\n"
END = "\n/* The decoder's own check at MPV_Init"
LT = [(END, "#pragma opt_lifetimes reset\n" + END)]
REPL = {
 "l1": [(W.OLD, W.NEW), (A280 + C280, A280 + "        work += 0x300;\n" + C280), (FN, "#pragma opt_lifetimes off\n" + FN)] + LT,
 "l2": [(W.OLD, W.NEW), (A280 + C280, A280 + C280 + "        work += 0x300;\n"), (FN, "#pragma opt_lifetimes off\n" + FN)] + LT,
 "l3": [(W.OLD, NEWP), (A280 + C280, A280 + "        p = work + 0x300;\n        work = p;\n" + C280), (FN, "#pragma opt_lifetimes off\n" + D)] + LT,
 "l4": [(W.OLD, NEWP), (A280 + C280, A280 + "        p = work + 0x300;\n" + C280 + "        work = 0;\n"), (FN, "#pragma opt_lifetimes off\n" + D)] + LT,
 "l5": [(W.OLD, NEWP), (A280 + C280, A280 + "        p = work + 0x300;\n" + C280 + "        work = p;\n"), (FN, "#pragma opt_lifetimes off\n" + D)] + LT,
 "l6": [(W.OLD, NEWP), (A280 + C280, A280 + "        p = work + 0x300;\n        work = 0;\n" + C280), (FN, D)],
}
SCORE = ["fn_803DE34C"]
