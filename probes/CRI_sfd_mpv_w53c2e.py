import importlib.util, os
spec = importlib.util.spec_from_file_location("b", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_sfd_mpv_w53c2b.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
SCORE = ["fn_803F3564"]
ANCH = b.ANCH
NX = "const SfdTrnIf lbl_805186D0 = {\n"
GOLD = "    info = SfdMpvGetFrmInfo(hn, w);\n"
G = {
 "e1": """    if (hn->frm == NULL) {
        info = NULL;
    } else if (w->x088 > 0) {
        info = NULL;
    } else {
        info = &hn->frm->info;
    }
""",
 "e2": """    info = NULL;
    if (hn->frm != NULL && w->x088 <= 0) {
        info = &hn->frm->info;
    }
""",
}
TK = {
 "X": "        mpv = w->mpv;\n        SfdMpvTakeX(hn, info, &rec);\n",
 "l": b.V["l"],
 "o": b.OLD,
}
REPL = {}
for g, gi in G.items():
    for t, tk in TK.items():
        for pr in ["opt_propagation", None]:
            pre = ("#pragma %s off\n" % pr) if pr else ""
            post = ("#pragma %s reset\n" % pr) if pr else ""
            REPL[g + t + ("p" if pr else "")] = [(ANCH, b.INL + pre + ANCH), (b.OLD, tk), (NX, post + NX), (GOLD, gi)]
