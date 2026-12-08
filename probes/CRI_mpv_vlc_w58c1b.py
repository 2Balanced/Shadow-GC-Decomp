# Wave 58 C1: plain p = work + 0x300 forms, for passtrace (build/t) of the back end's IR.
import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w58c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, tail, d, pr, A280 = A.OLD, A.tail, A.d, A.pr, A.A280
REPL = {
    "p1": d("p") + [(OLD, A280 + "        p = work + 0x300;\n" + tail("p"))],
    "p0": d("p") + [(OLD, "        p = work + 0x300;\n" + A280 + tail("p"))],
}
SCORE = ["fn_803DE34C"]
