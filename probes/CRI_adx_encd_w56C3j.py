"""Wave 56 (C3): fn_803BEA78 on w56C3h l6/l7: n and the channel counter as later webs of their
variables (colsim: both numbered above the reader's second loop counter)."""
import os, importlib.util
SCORE = ["fn_803BEA78"]
def _load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + ".py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
_h = _load("CRI_adx_encd_w56C3h")
TOP = "        if (sjo->vtbl->f24(sjo, 0) / 18 / enc->nch <= 0) {\n            break;\n        }\n"
V = {
 "x1": [(TOP, "        n = sjo->vtbl->f24(sjo, 0) / 18 / enc->nch;\n        if (n <= 0) {\n            break;\n        }\n")],
 "x2": [(TOP, "        i = sjo->vtbl->f24(sjo, 0) / 18 / enc->nch;\n        if (i <= 0) {\n            break;\n        }\n")],
 "x3": [(TOP, "        i = sjo->vtbl->f24(sjo, 0) / 18;\n        n = i / enc->nch;\n        if (n <= 0) {\n            break;\n        }\n")],
 "x4": [(TOP, "        n = sjo->vtbl->f24(sjo, 0) / 18;\n        i = n / enc->nch;\n        if (i <= 0) {\n            break;\n        }\n")],
 "x5": [(TOP, "        n = sjo->vtbl->f24(sjo, 0) / 18;\n        n = n / enc->nch;\n        if (n <= 0) {\n            break;\n        }\n")],
 "x6": [(TOP, "        i = sjo->vtbl->f24(sjo, 0) / 18;\n        i = i / enc->nch;\n        if (i <= 0) {\n            break;\n        }\n")],
}
REPL = {}
for b in ("l6", "l7"):
    for k, v in V.items():
        REPL[b + k] = _h.REPL[b] + v
