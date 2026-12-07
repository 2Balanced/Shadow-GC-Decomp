"""Wave 56 (C3): fn_803BEA78 on w56C3h l6 (sji an inline local of the reader): the function's
declaration orders (colsim: n and the channel counter numbered above total and sjo)."""
import os, importlib.util, itertools
SCORE = ["fn_803BEA78"]
def _load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + ".py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
_h = _load("CRI_adx_encd_w56C3h")
REPL = {}
FL = "    s32 total = 0;\n    SJ sjo = enc->sjo;\n    s16 *buf[2];\n    s32 n;\n    s32 i;\n"
TY = {"t": "s32 total = 0", "s": "SJ sjo = enc->sjo", "n": "s32 n", "i": "s32 i", "b": "s16 *buf[2]"}
for base in ("l6", "l7"):
    B = _h.REPL[base]
    for perm in itertools.permutations("tsni"):
        for bpos in (0, 2, 4):
            o = list(perm); o.insert(bpos, "b")
            REPL["%s_%s_%d" % (base, "".join(perm), bpos)] = B + [(FL, "".join("    %s;\n" % TY[v] for v in o))]
