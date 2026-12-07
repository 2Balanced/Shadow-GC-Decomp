import importlib.util, os
spec = importlib.util.spec_from_file_location("b", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_sfd_mpv_w53c2b.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
SCORE = ["fn_803F3564"]
ANCH = b.ANCH
NX = "const SfdTrnIf lbl_805186D0 = {\n"
REPL = {}
V = dict(b.V)
V["f"] = """        mpv = w->mpv;
        d = info->data;
        hn->tm.tc3c = info->tc;
        rec.data = d;
        rec.len = info->len;
"""
for k, body in V.items():
    for pr in ["opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_dead_assignments"]:
        anch = ANCH + ("    u8 *d;\n" if k == "f" else "")
        REPL[k + pr[4:8]] = [(ANCH, b.INL + "#pragma %s off\n" % pr + anch), (b.OLD, body), (NX, "#pragma %s reset\n" % pr + NX)]
