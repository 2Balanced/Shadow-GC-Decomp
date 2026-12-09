"""cftcnv wave 65 (S1), round a: fn_8040977C from C5's wave 64 lead l3 (probes/CRI_cftcnv_W64C5a.py,
11 rows: retail's whole allocation; left: the entry block's pass-1 order and the preheader's table
order).  Route: scheduler first (tools/schedsim.py on l3's compiled input)."""
import os
_h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W64C5a.py")
_ns = {"__file__": _h}
exec(open(_h, encoding="utf-8").read(), _ns)
F, tx, L3 = _ns["F"], _ns["tx"], _ns["L3"]
SCORE = ["fn_8040977C"]
REPL = {"l3": [(F, L3)]}
