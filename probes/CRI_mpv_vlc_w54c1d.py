import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w54c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, TAIL, FN = A.OLD, A.TAIL, A.FN
D = [(FN, FN + "    u8 *p;\n    u8 *q;\n")]
S280 = "        lbl_805CA8F0 = work + 0x280;\n"
REPL = {
 "q1": D + [(OLD, S280 + "        p = work + 0x300;\n        q = work + 0x300;\n" + TAIL)],
 "q2": D + [(OLD, "        p = work + 0x300;\n        q = work + 0x300;\n" + S280 + TAIL)],
 "q3": D + [(OLD, S280 + "        q = work + 0x300;\n        p = work + 0x300;\n" + TAIL)],
 "q4": D + [(OLD, S280 + "        p = work + 0x300;\n        q = p;\n" + TAIL)],
 "q5": D + [(OLD, S280 + "        p = work + 0x300;\n        (void)(work + 0x300);\n" + TAIL)],
 "q6": D + [(OLD, "        p = work + 0x300;\n        lbl_805CA8F0 = work + 0x280;\n        if (p == work + 0x300) {}\n" + TAIL)],
}
SCORE = ["fn_803DE34C"]
