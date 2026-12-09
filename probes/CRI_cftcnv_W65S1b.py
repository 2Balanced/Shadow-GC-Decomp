"""cftcnv wave 65 (S1), round b: fn_804091B4 (switched from fn_8040977C after C5 matched it).
Route: the scheduling side of C8's allocation blocker.  Base: W64C8a's vy_k (all-variable model
v_cl, optimizewithasm on, the block body as `asm volatile` with its three opening loads as C, y
declared first, the dead multiply chain kk = ys * 3 / kd = kk * 3): retail's seven round-0
spills, all seven homes, stmw r15 and 370 instructions, 212 rows (the colours)."""
import os
_W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W64C8a.py")
_g = {"__file__": _W}
exec(open(_W, encoding="utf-8").read(), _g)
F, PRAG, rep = _g["F"], _g["PRAG"], _g["rep"]
SCORE = ["fn_804091B4"]
VYK = _g["REPL"]["vy_k"]
REPL = {"base": [], "vy_k": VYK}

# Results (pprobe, fn_804091B4): base (wt38/int's src form) 131 rows, 365 of 370 instructions;
# vy_k 212 rows, 370 instructions (the colours).  Continued in probes/CRI_cftcnv_W65S1c.py.
