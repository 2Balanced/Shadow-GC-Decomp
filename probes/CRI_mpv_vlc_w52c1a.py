import importlib.util, os
def _load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join('probes', n + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
W = _load('CRI_mpv_vlc_w51c2a')
OLD = W.OLD
N2 = W.NEW.replace("        P = work + 0x300;\n", "").replace("P", "p")
L280 = "        lbl_805CA8F0 = p - 0x80;\n        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);\n"
REST = N2.replace(L280, "")
A280 = "        lbl_805CA8F0 = work + 0x280;\n        fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);\n"
def ind(s):
    return "".join("    " + l + "\n" for l in s.rstrip("\n").split("\n"))
REPL = {
 "cb1": [(OLD, A280 + "        {\n            u8 *const p = work + 0x300;\n" + ind(REST) + "        }\n")],
 "cb2": [(OLD, "        {\n            u8 *const p = work + 0x300;\n" + ind(A280 + REST) + "        }\n")],
 "cb3": [(OLD, A280 + "        {\n            u8 *p = work + 0x300;\n" + ind(REST) + "        }\n")],
 "cb4": [(OLD, "        {\n            u8 *p = work + 0x300;\n" + ind(A280 + REST) + "        }\n")],
 "cb5": [(OLD, "        {\n            u8 *const p = work + 0x300;\n" + ind(N2) + "        }\n")],
 "cq1": [(OLD, "        {\n            u8 *q = work + 0x280;\n            u8 *p = q + 0x80;\n            lbl_805CA8F0 = q;\n            fn_80402208(lbl_805CA8F0, lbl_805C9D48, 0x20);\n" + ind(REST) + "        }\n")],
 "cq2": [(OLD, "        {\n            u8 *p = (u8 *)((u32 *)(work + 0x280) + 0x20);\n" + ind(A280 + REST) + "        }\n")],
}
SCORE = ["fn_803DE34C"]
