# Wave 58 C1: p defined by a conditional expression with equal arms: two definitions reach the
# uses at add propagation (so p is kept), and the arms are merged afterwards.
import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w58c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, tail, d, pr, A280, FN, END = A.OLD, A.tail, A.d, A.pr, A.A280, A.FN, A.END
REPL = {}
for k, c in {"w": "work", "wn": "work != NULL", "g": "lbl_805CA8F0", "e": "lbl_805CA8E0"}.items():
    REPL["t1_" + k] = d("p") + [(OLD, A280 + "        p = %s ? work + 0x300 : work + 0x300;\n" % c + tail("p"))]
    REPL["t0_" + k] = d("p") + [(OLD, "        p = %s ? work + 0x300 : work + 0x300;\n" % c + A280 + tail("p"))]
SCORE = ["fn_803DE34C"]
