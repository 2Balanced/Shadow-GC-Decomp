# Wave 58 C1: p = c ? q : q with q a variable: code generation may evaluate one arm ahead of the
# branch (as it does for constant arms), two definitions reach p's uses at add propagation, and
# value numbering 2 drops the repeated arm afterwards.
import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w58c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, tail, d, pr, A280, FN, END = A.OLD, A.tail, A.d, A.pr, A.A280, A.FN, A.END
REPL = {}
for k, c in {"w": "work", "q": "q", "g": "lbl_805CA8F0"}.items():
    REPL["v1_" + k] = d("p", "q") + [(OLD, A280 + "        q = work + 0x300;\n        p = %s ? q : q;\n" % c + tail("p"))]
    REPL["v0_" + k] = d("p", "q") + [(OLD, "        q = work + 0x300;\n" + A280 + "        p = %s ? q : q;\n" % c + tail("p"))]
    REPL["vw_" + k] = d("p") + [(OLD, A280 + "        p = %s ? work : work;\n        p += 0x300;\n" % c + tail("p"))]
SCORE = ["fn_803DE34C"]
