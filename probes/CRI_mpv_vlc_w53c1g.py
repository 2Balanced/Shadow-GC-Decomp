import importlib.util, os
spec = importlib.util.spec_from_file_location('w', os.path.join('probes', 'CRI_mpv_vlc_w53c1a.py'))
W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)
A280, C280 = W.A280, W.C280
NEWP = W.NEW.replace("work - ", "p - ")
FN = "/* Builds the VLC tables"
SIG = "void fn_803DE34C(u8 *work) {\n"
D = SIG + "    u8 *p;\n"
def v(decl, code):
    return [(W.OLD, NEWP), (A280 + C280, A280 + code + C280), (SIG, D), (FN, decl + FN)]
REPL = {
 "k1": v("static const s32 kVlcTail = 0x300;\n\n", "        p = work + kVlcTail;\n"),
 "k2": v("const s32 kVlcTail = 0x300;\n\n", "        p = work + kVlcTail;\n"),
 "k3": v("static const u32 kVlcTail = 0x300;\n\n", "        p = work + kVlcTail;\n"),
 "k4": v("static s32 kVlcTail = 0x300;\n\n", "        p = work + kVlcTail;\n"),
}
SCORE = ["fn_803DE34C"]
