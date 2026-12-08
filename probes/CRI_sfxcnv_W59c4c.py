# Wave 59 (C4): fn_803CFF44's r29/r31 swap: dead assignments (opt_dead_assignments off) to the
# parameters, in the caller after the expansions (cost only) and inside ExecCnvByCbFunc (the
# inline's parameter written: does it split or coalesce?).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import CRI_sfxcnv_W59c4a as A
SRC = A.SRC
CB = "    if (hn->cnv_func != 0) {\n        hn->cnv_func(&src, dst, &prm);\n    }\n}\n"
UD = "    if (ret == 1) {\n        prm.updown = 1;\n"
C101 = "    case 0x101:\n        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 0);\n        break;\n"
C31 = "    case 0x31:\n        sfxcnv_UpdateTable(hn, frm, 2);\n        sfxcnv_ExecCnvByCbFunc(hn, frm, dst, 1);\n        break;\n"
for s in (CB, UD, C101, C31):
    assert SRC.count(s) == 1, s
D = A.prag("opt_dead_assignments")
REPL = {}
REPL["frm_end"] = D + [(CB, CB[:-2] + "    frm = 0;\n}\n")]
REPL["frm_ud"] = D + [(UD, "    frm = 0;\n" + UD)]
REPL["hn_end"] = D + [(CB, CB[:-2] + "    hn = 0;\n}\n")]
REPL["frm_cb"] = D + [(CB, "    if (hn->cnv_func != 0) {\n        frm = 0;\n        hn->cnv_func(&src, dst, &prm);\n    }\n}\n")]
REPL["frm_ud_nod"] = [(UD, "    frm = 0;\n" + UD)]
REPL["c_frm101"] = D + [(C101, C101.replace("        break;", "        frm = 0;\n        break;"))]
REPL["c_frm2"] = D + [(C101, C101.replace("        break;", "        frm = 0;\n        break;")),
                      (C31, C31.replace("        break;", "        frm = 0;\n        break;"))]
SCORE = ["fn_803CFF44"]
