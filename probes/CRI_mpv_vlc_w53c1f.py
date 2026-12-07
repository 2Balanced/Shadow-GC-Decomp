import importlib.util, os
spec = importlib.util.spec_from_file_location('w', os.path.join('probes', 'CRI_mpv_vlc_w53c1a.py'))
W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)
A280, C280 = W.A280, W.C280
NEWP = W.NEW.replace("work - ", "p - ")
FN = "void fn_803DE34C(u8 *work) {\n"
D = FN + "    u8 *p;\n"
def v(code, after=False):
    return [(W.OLD, NEWP), (A280 + C280, (A280 + code + C280) if not after else (A280 + C280 + code)), (FN, D)]
REPL = {
 "m1": v("        p = (work != NULL) ? work + 0x300 : NULL;\n"),
 "m2": v("        p = NULL;\n        if (work != NULL) {\n            p = work + 0x300;\n        }\n"),
 "m3": v("        p = work + 0x300;\n        if (work == NULL) {\n            p = NULL;\n        }\n"),
 "m4": v("        p = (work != NULL) ? work + 0x300 : work;\n"),
 "m5": v("        p = (work == NULL) ? NULL : work + 0x300;\n"),
 "m6": v("        p = (work != NULL) ? work + 0x300 : NULL;\n", True),
}
SCORE = ["fn_803DE34C"]
