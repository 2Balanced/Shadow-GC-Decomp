"""Wave 56 (C3): fn_803BEA78: optimizer pragmas round the function on the original, the kept-sji
and the GetHist forms."""
import os, importlib.util
SCORE = ["fn_803BEA78"]
def _load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + ".py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
_w = _load("CRI_adx_encd_w56C3"); _d = _load("CRI_adx_encd_w56C3d")
FA = "s32 fn_803BEA78(AdxEncObj *enc) {\n"
FAE = "    } while (enc->f30 < enc->f3c);\n    return total;\n}\n"
SJL = "    s32 total = 0;\n    SJ sjo = enc->sjo;\n"
CALL = "        if (adxenc_read(enc, enc->sji, buf, n) == 0) {\n"
BASES = {"o": [], "w": _w.REPL["w"], "g": _d.REPL["g1"], "ga": _d.REPL["g1a"],
         "s": [(SJL, SJL + "    SJ *sji;\n"), (CALL, "        sji = enc->sji;\n" + CALL.replace("enc->sji", "sji"))]}
PR = ["opt_propagation off", "opt_lifetimes off", "opt_common_subs off", "opt_loop_invariants off",
      "opt_strength_reduction off", "opt_dead_assignments off", "opt_propagation off|opt_lifetimes off"]
REPL = {}
for bk, b in BASES.items():
    REPL[bk] = b
    for j, p in enumerate(PR):
        ps = p.split("|")
        pre = "".join("#pragma %s\n" % q for q in ps)
        post = "".join("#pragma %s reset\n" % q.split()[0] for q in ps)
        REPL["%s_p%d" % (bk, j)] = b + [(FA, pre + FA), (FAE, FAE + post)]
