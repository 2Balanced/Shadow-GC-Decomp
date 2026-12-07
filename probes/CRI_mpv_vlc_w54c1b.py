import importlib.util, os
spec = importlib.util.spec_from_file_location('a', os.path.join('probes', 'CRI_mpv_vlc_w54c1a.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
OLD, TAIL, FN = A.OLD, A.TAIL, A.FN
END = "        fn_80402208(lbl_805CA900, lbl_805CA308, 0x20);\n    }\n}\n"
D = [(FN, FN + "    u8 *p;\n")]
FORMS = {
 "p1": "        lbl_805CA8F0 = work + 0x280;\n        p = work + 0x300;\n",
 "p2": "        p = work + 0x300;\n        lbl_805CA8F0 = work + 0x280;\n",
 "p3": "        p = work + 0x300;\n        lbl_805CA8F0 = p - 0x80;\n",
 "p4": "        lbl_805CA8F0 = work + 0x280;\n        p = work;\n        p += 0x300;\n",
}
PR = {"pl": ["opt_propagation", "opt_lifetimes"], "pr": ["opt_propagation"], "cs": ["opt_common_subs"], "all": ["opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments"]}
REPL = {}
for fk, f in FORMS.items():
    for pk, ps in PR.items():
        REPL[fk + pk] = D + [(OLD, f + TAIL), (FN, "".join("#pragma %s off\n" % p for p in ps) + FN), (END, END + "".join("#pragma %s reset\n" % p for p in ps))]
SCORE = ["fn_803DE34C"]
