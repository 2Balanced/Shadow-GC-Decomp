# Wave 58 C1: a dead expression statement that uses p (wave 57 S1: the front end keeps it, the back
# end deletes it late), so that add propagation finds a use it cannot fold and keeps p.
import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w58c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, tail, d, A280, FN, END = A.OLD, A.tail, A.d, A.A280, A.FN, A.END
REPL = {}
for k, e in {"mul": "(u32)p * 3;", "shl": "(u32)p << 2;", "xor": "(u32)p ^ 1;", "add": "(u32)p + (u32)work;",
             "sub": "p - work;", "cmp": "p == work;", "neg": "-(s32)p;", "and": "(u32)p & 3;"}.items():
    REPL["d_" + k] = d("p") + [(OLD, A280 + "        p = work + 0x300;\n        " + e + "\n" + tail("p"))]
SCORE = ["fn_803DE34C"]
