import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w54c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, TAIL, FN = A.OLD, A.TAIL, A.FN
D = [(FN, FN + "    u8 *p;\n")]
T1 = TAIL.split("        lbl_805CA8EC")[0]
T2 = "        lbl_805CA8EC" + TAIL.split("        lbl_805CA8EC", 1)[1]
REPL = {
 "j1": D + [(OLD, "        lbl_805CA8F0 = work + 0x280;\n        p = work + 0x300;\n" + T1 + "    }\n    if (work != NULL) {\n" + T2)],
 "j2": D + [(OLD, "        lbl_805CA8F0 = work + 0x280;\n        p = work + 0x300;\n" + T1 + "    }\n    if (work) {\n" + T2)],
 "j3": D + [(OLD, "        p = work + 0x300;\n        lbl_805CA8F0 = work + 0x280;\n" + T1 + "    }\n    if (work != NULL) {\n" + T2)],
 "j4": D + [(OLD, "        lbl_805CA8F0 = work + 0x280;\n        p = work + 0x300;\n" + T1 + "    }\n    if (p != NULL) {\n" + T2)],
 "j5": D + [(OLD, "        lbl_805CA8F0 = work + 0x280;\n        p = work + 0x300;\n" + T1 + "    } else {\n        return;\n    }\n    {\n" + T2)],
}
SCORE = ["fn_803DE34C"]
