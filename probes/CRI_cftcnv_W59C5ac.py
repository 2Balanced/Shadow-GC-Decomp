"""cftcnv wave 59 (C5): on W59C5ab cur_gq_sk: retail keeps ypw as one value (srwi, then mulli and
two slwi); ours folds ystr/ystr2 into rlwinm of dst->f0C."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_cftcnv_W59C5ab as B
SCORE = ["fn_8040977C"]
F2 = B.REPL["cur_gq_sk"][0][1]


def v(*pairs):
    f = F2
    for o, n in pairs:
        assert o in f, o
        f = f.replace(o, n, 1)
    return [(B.F, f)]


YP = "    ypw = (Uint32)dst->f0C / 4;\n"
YS = "    ystr = ypw * 4;\n    ystr2 = ypw * 8;\n"
DL = "    Uint32 ypw, cpw;\n"
REPL = {"base": [], "cur": v()}
REPL["reg_ypw"] = v((DL, "    register Uint32 ypw;\n    Uint32 cpw;\n"))
REPL["reg_both"] = v((DL, "    register Uint32 ypw, cpw;\n"))
REPL["ys_after"] = v((YS, ""), (YP, YP + YS))
REPL["shift"] = v((YS, "    ystr = ypw << 2;\n    ystr2 = ypw << 3;\n"))
REPL["ys_first"] = v((YS, ""), ("    bw = (Sint32)dst->f0C / 4;\n", YP + YS + "    bw = (Sint32)dst->f0C / 4;\n"), (YP, ""))
REPL["ys_sz"] = v((YS, "    ystr = ypw * sizeof(Uint32);\n    ystr2 = ystr * 2;\n"))
REPL["ys2_from1"] = v((YS, "    ystr = ypw * 4;\n    ystr2 = ystr * 2;\n"))
