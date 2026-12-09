"""cftcnv wave 62 (C5): fn_8040977C on W61C5h's loops48 (48 rows).  Base text = LOOPS48 (exec'd
from probes/CRI_cftcnv_W61C5h.py, so this table anchors on whatever src holds as long as W61C5h
can build loops48 from it).  First round: the cpw * 2 offset as a named byte offset written first
in an integer add (GC/2.7 puts a pointer operand first in pointer arithmetic and a leaf operand
before an expression; two leaves keep the written order: build/t tests)."""
import os
_h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W61C5h.py")
_ns = {"__file__": _h}
exec(open(_h, encoding="utf-8").read(), _ns)
F, L48 = _ns["F"], _ns["LOOPS48"]
SCORE = ["fn_8040977C"]
def tx(s, pairs):
    for o, n in pairs:
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    return s
PV = "        pv1 = v + cpw;\n        pu1 = u + cpw;\n"
PVCS = "        pv1 = (Uint16 *)(cs + (Uint32)v);\n        pu1 = (Uint16 *)(cs + (Uint32)u);\n"
LOC = "    Uint32 ypw, cpw;\n"
CPW = "    cpw = (Uint32)dst->f10 / 2;\n"
REPL = {"base": [], "l48": [(F, L48)]}
REPL["cs_pro"] = [(F, tx(L48, [(LOC, "    Uint32 ypw, cpw, cs;\n"), (CPW, CPW + "    cs = cpw * 2;\n"), (PV, PVCS)]))]
REPL["cs_loop"] = [(F, tx(L48, [(LOC, "    Uint32 ypw, cpw, cs;\n"), (PV, "        cs = cpw * 2;\n" + PVCS)]))]
REPL["cs_reg"] = [(F, tx(L48, [(LOC, "    Uint32 ypw, cpw;\n    register Uint32 cs;\n"), (PV, "        cs = cpw * 2;\n" + PVCS)]))]
REPL["cs_first"] = [(F, tx(L48, [(LOC, "    Uint32 cs, ypw, cpw;\n"), (CPW, CPW + "    cs = cpw * 2;\n"), (PV, PVCS)]))]
# GC/2.7 keeps the written order of an integer sum whose compound operand is a shift ((c << 1) + v
# adds the shift first); a multiply (c * 2, or the scaling of pointer arithmetic) goes right of a leaf
SH = "        pv1 = (Uint16 *)((cpw << 1) + (Uint32)v);\n        pu1 = (Uint16 *)((cpw << 1) + (Uint32)u);\n"
REPL["sh"] = [(F, tx(L48, [(PV, SH)]))]
SHB = "        pv1 = (Uint16 *)((Uint8 *)v + (cpw << 1));\n        pu1 = (Uint16 *)((Uint8 *)u + (cpw << 1));\n"
REPL["shb"] = [(F, tx(L48, [(PV, SHB)]))]
# Round 0 needs one more long-lived neighbour that does not survive as a register: a coalesced
# copy live everywhere (wave 57 G3: a loop-invariant value LICM matches with an outer value).
SHL = tx(L48, [(PV, SH)])
TAB = "    crr = lbl_805DEFA4;\n    crg = lbl_805DF3A4;\n    cbb = lbl_805DF7A4;\n    cbg = lbl_805DFBA4;\n    ytab = lbl_805DFFC0;\n"
ROW = "    for (; y < bh; y++) {\n        ystr = ypw * 4;\n        ystr2 = ypw * 8;\n"
REPL["sh_tabrow"] = [(F, tx(SHL, [(TAB, ""), (ROW, ROW + TAB.replace("    ", "        "))]))]
REPL["sh_tabrow0"] = [(F, tx(SHL, [(TAB, ""), (ROW, "    for (; y < bh; y++) {\n" + TAB.replace("    ", "        ") + "        ystr = ypw * 4;\n        ystr2 = ypw * 8;\n")]))]
# the tables set in the row loop between ystr and ystr2 (retail's pass-1 order: mulli, ystr, ytab,
# crr, cbb, crg, cbg, ystr2, cpw*4, cpw*2, skip*64; one reload of the pool base for all five)
T_R = "        ytab = lbl_805DFFC0;\n        crr = lbl_805DEFA4;\n        cbb = lbl_805DF7A4;\n        crg = lbl_805DF3A4;\n        cbg = lbl_805DFBA4;\n"
T_S = TAB.replace("    ", "        ")
def mid(tabs):
    return tx(SHL, [(TAB, ""), (ROW, "    for (; y < bh; y++) {\n        ystr = ypw * 4;\n" + tabs + "        ystr2 = ypw * 8;\n")])
REPL["sh_mid_r"] = [(F, mid(T_R))]
REPL["sh_mid_s"] = [(F, mid(T_S))]
# K = 28 in round 0 gives retail's six spills exactly (build/t/sim0.py --k28: any one register out
# of the allocator).  Retail's r15-r17 and r23-r25 appear only inside the asm body, so one of them
# can be named as the physical register (GC/2.7 takes a named register out of the allocator).
import re as _re
MS = mid(T_S)
def phys(s, names):
    for n in names:
        s = tx(s, [("    register Sint32 %s;\n" % n, "")])
        s = _re.sub(r"\b%s\b" % n, "r" + n[1:], s)
    return s
for _n in ("t15", "t16", "t17", "t23", "t24", "t25"):
    REPL["ms_" + _n] = [(F, phys(MS, [_n]))]
# Results (rows of fn_8040977C, pprobe; retail 322 instructions): base 165 (src), l48 48 (W61C5h
# loops48 re-applied by name), cs_pro 190, cs_loop 192, cs_reg 192, cs_first 190 (the named offset
# is a low-index local: r15, and srwi + slwi fold to clrrwi), sh 46 (retail's add operand order),
# shb 48, sh_tabrow 40, sh_tabrow0 43, sh_mid_r 38 (INVALID: ytab used first moves it to the front
# of the pooled .bss block), sh_mid_s 36 (BEST: retail's add order, one pool-base reload for all
# five tables, p in r9, li r29 one row off), ms_t15 182, ms_t16 182, ms_t17 182, ms_t23 181,
# ms_t24 185, ms_t25 181.  A named register leaves the allocator but every node keeps its degree
# (it becomes a physical neighbour), so round 0 spills the same five (build/t/simphys.py: no subset
# of the six named changes the spill set) and the colouring only shifts.  Retail's sixth spill
# (cpw * 4) is K = 28 in round 0 (build/t/sim0.py --k28); r1 edges (a stack local read in the loops)
# add degree but take no colour (build/t/simmem.py), and single r0 edges (rA uses) do not give it
# either (build/t/simr0.py).
