# Wave 58 C1: the offset as a conditional expression with equal constant arms (code generation
# evaluates one arm ahead of the branch; value numbering 2 drops the other).
import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w58c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, tail, d, pr, A280, FN, END = A.OLD, A.tail, A.d, A.pr, A.A280, A.FN, A.END
REPL = {}
for k, c in {"w": "work", "g": "lbl_805CA8F0", "e": "lbl_805CA8E0"}.items():
    REPL["o1_" + k] = d("p") + [(OLD, A280 + "        p = work + (%s ? 0x300 : 0x300);\n" % c + tail("p"))]
    REPL["o2_" + k] = d("p") + [(OLD, A280 + "        p = work + 0x300 + (%s ? 0 : 0);\n" % c + tail("p"))]
    REPL["o3_" + k] = d("p") + [(OLD, A280 + "        p = &work[%s ? 0x300 : 0x300];\n" % c + tail("p"))]
SCORE = ["fn_803DE34C"]
