# Wave 59 (C4): fn_803CFF44's r29/r31 swap. `ret` of ExecCnvByCbFunc reused for the call results
# of the flip test (frm dead there in five expansions: a neighbour for hn and dst) and of the
# fn_803D102C test (hn, frm and dst live): a reused variable's later web is not forward substituted,
# so its copy from r3 may survive as a coalesced (never-pushed) node.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4a as A
SRC = A.SRC
FLIP = "    if (fn_803CFA24(hn) == 1) {\n"
SD = "    if (fn_803D102C() == 1) {\n        ret = 0;\n"
for s in (FLIP, SD):
    assert SRC.count(s) == 1, s
FLIPR = [(FLIP, "    ret = fn_803CFA24(hn);\n    if (ret == 1) {\n")]
SDR = [(SD, "    ret = fn_803D102C();\n    if (ret == 1) {\n        ret = 0;\n")]
REPL = {}
REPL["flipret"] = FLIPR
REPL["sdret"] = SDR
REPL["both"] = FLIPR + SDR
REPL["flipret_d"] = FLIPR + A.prag("opt_dead_assignments")
REPL["both_d"] = FLIPR + SDR + A.prag("opt_dead_assignments")
REPL["both_p"] = FLIPR + SDR + A.prag("opt_propagation")
SCORE = ["fn_803CFF44"]
