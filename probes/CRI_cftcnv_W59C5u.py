"""cftcnv wave 59 (C5): on W59C5s's model order: retail keeps skip * 16 as a value of its own
(slwi 4, then slwi 2 for the byte step) and copies arg->f00 into out0 (mr r31,r9)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_cftcnv_W59C5s as S
SCORE = ["fn_8040977C"]
F2 = S.variant(S.MODEL + S.GQ)[0][1]


def v(*pairs):
    f = F2
    for o, n in pairs:
        assert o in f, o
        f = f.replace(o, n, 1)
    return [(S.F, f)]


SK = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;\n"
SK16 = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n"
STEP = "        out0 += skip * 16;\n        out1 += skip * 16;\n"
STEP1 = "        out0 += skip;\n        out1 += skip;\n"
O0 = "    out0 = arg->f00;\n"
O1 = "    out1 = out0 + 8;\n"
REPL = {"base": [], "m": v()}
REPL["sk16"] = v((SK, SK16), (STEP, STEP1))
REPL["sk_mul"] = v((SK, SK + "    skip *= 16;\n"), (STEP, STEP1))
REPL["sk_var"] = v(("    Sint32 bw, bh, x, skip;\n", "    Sint32 bw, bh, x, skip, ostep;\n"), (O1, O1 + "    ostep = skip * 16;\n"), (STEP, "        out0 += ostep;\n        out1 += ostep;\n"))
REPL["o_tmp"] = v(("    Sint32 bw, bh, x, skip;\n", "    Sint32 bw, bh, x, skip;\n    Uint32 *out;\n"), (O0, "    out = arg->f00;\n    out0 = out;\n"), (O1, "    out1 = out + 8;\n"))
REPL["o_chain"] = v((O0, ""), (O1, "    out1 = (out0 = arg->f00) + 8;\n"))
REPL["sk16_otmp"] = v((SK, SK16), (STEP, STEP1), ("    Sint32 bw, bh, x, skip;\n", "    Sint32 bw, bh, x, skip;\n    Uint32 *out;\n"), (O0, "    out = arg->f00;\n    out0 = out;\n"), (O1, "    out1 = out + 8;\n"))
