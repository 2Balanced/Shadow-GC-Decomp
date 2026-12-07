import importlib.util, os
spec = importlib.util.spec_from_file_location('w', os.path.join('probes', 'CRI_mpv_vlc_w53c1a.py'))
W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)
A280, C280 = W.A280, W.C280
NEWP = W.NEW.replace("work - ", "p - ")
FN = "void fn_803DE34C(u8 *work) {\n"
D = FN + "    u8 *p;\n"
REPL = {
 "q1": [(W.OLD, NEWP), (A280 + C280, A280 + "        p = work += 0x300;\n" + C280), (FN, D)],
 "q2": [(W.OLD, W.NEW), (A280 + C280, A280 + "        p = work += 0x300;\n" + C280), (FN, D)],
 "q3": [(W.OLD, NEWP), (A280 + C280, A280 + C280 + "        p = work += 0x300;\n"), (FN, D)],
 "q4": [(W.OLD, NEWP), (A280 + C280, "        p = work;\n        lbl_805CA8F0 = p + 0x280;\n        p = work += 0x300;\n" + C280), (FN, D)],
 "q5": [(W.OLD, NEWP), (A280 + C280, "        lbl_805CA8F0 = (p = work += 0x300) - 0x80;\n" + C280), (FN, D)],
 "q6": [(W.OLD, NEWP), (A280 + C280, A280 + "        p = (work += 0x300);\n" + C280), (FN, D)],
}
SCORE = ["fn_803DE34C"]
