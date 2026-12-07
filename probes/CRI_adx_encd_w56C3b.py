"""Wave 56 (C3): per-function '#pragma optimization_level N' (agent C5's lever) on adx_encd's open
functions, alone and with the w56C3 forms of fn_803BEA78."""
import os, importlib.util
SCORE = ["fn_803BEA78", "fn_803BF188"]
_sp = importlib.util.spec_from_file_location("w56", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_encd_w56C3.py"))
_w = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_w)
FA = "s32 fn_803BEA78(AdxEncObj *enc) {\n"
FAE = "    } while (enc->f30 < enc->f3c);\n    return total;\n}\n"
FB = "s32 fn_803BF188(AdxEncObj *enc, s32 ch) {\n"
FBE = "        src++;\n    }\n    return 0;\n}\n"
def lv(start, end, n):
    return [(start, "#pragma optimization_level %d\n" % n + start), (end, end + "#pragma optimization_level reset\n")]
REPL = {"base": []}
for n in (0, 1, 2, 3):
    REPL["A%d" % n] = lv(FA, FAE, n)
    REPL["B%d" % n] = lv(FB, FBE, n)
    for k in ("w", "w2a_b2", "w2d_b2", "w2a"):
        REPL["A%d_%s" % (n, k)] = _w.REPL[k] + lv(FA, FAE, n)
