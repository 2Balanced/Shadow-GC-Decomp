"""cftcnv wave 62 (C5), round c: fn_8040977C, the two non-contrived pieces of W62C5a's sh_mid_s
(36 rows on the loops48 lead) tried on src's plausible form (165 rows): the five table pointers set
in the row loop between ystr and ystr2 (LICM hoists them back to the preheader; one reload of the
pool base for all five, as retail), and the cpw * 2 step written first as a shift in an integer add
(GC/2.7 keeps the written operand order there: retail's add rD, step, v)."""
import os
_h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W62C5a.py")
_ns = {"__file__": _h}
exec(open(_h, encoding="utf-8").read(), _ns)
F, tx, TAB, T_S, PV, SH = _ns["F"], _ns["tx"], _ns["TAB"], _ns["T_S"], _ns["PV"], _ns["SH"]
SCORE = ["fn_8040977C"]
ROW = "    for (; y < bh; y++) {\n        ystr = ypw * 4;\n        ystr2 = ypw * 8;\n"
TABROW = tx(F, [(TAB, ""), (ROW, "    for (; y < bh; y++) {\n        ystr = ypw * 4;\n" + T_S + "        ystr2 = ypw * 8;\n")])
REPL = {
    "base": [],
    "p_tab": [(F, TABROW)],
    "p_sh": [(F, tx(F, [(PV, SH)]))],
    "p_tab_sh": [(F, tx(TABROW, [(PV, SH)]))],
}
# Results (rows of fn_8040977C, pprobe): base 165, p_tab 165, p_sh 165, p_tab_sh 165 (the code
# changes, the row count does not; on the plain form the register assignment is the limit).
