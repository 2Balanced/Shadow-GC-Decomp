# Wave 58 C1: p stored to a local array (a store of p blocks add propagation; the array => register
# transform may turn the stack slot into a register afterwards).
import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w58c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, tail, d, A280, FN, END = A.OLD, A.tail, A.d, A.A280, A.FN, A.END
D = [(FN, FN + "    u8 *p;\n    u8 *t[2];\n")]
REPL = {
    "a1": D + [(OLD, A280 + "        p = work + 0x300;\n        t[0] = p;\n" + tail("p"))],
    "a2": D + [(OLD, A280 + "        t[0] = work + 0x300;\n        p = t[0];\n" + tail("p"))],
    "a3": D + [(OLD, A280 + "        t[0] = work + 0x300;\n" + tail("t[0]"))],
    "a4": D + [(OLD, A280 + "        p = work + 0x300;\n        t[0] = p;\n        t[1] = t[0];\n" + tail("p"))],
}
SCORE = ["fn_803DE34C"]
