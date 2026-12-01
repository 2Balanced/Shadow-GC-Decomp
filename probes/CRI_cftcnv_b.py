import sys
sys.path.insert(0, 'probes')
import CRI_cftcnv as m
SYMBOLS = {}
BODIES = {}
src = open('src/CRI/cftcnv.c', 'rb').read().decode().replace('\r\n', '\n')
i0 = src.index("/* Builds the YCbCr coefficient tables. */")
OLD = src[i0:]
REPL = {}
for nm, body in list(m.D.items()) + [("orig", OLD[OLD.index("{")+1:OLD.rindex("}")])]:
    REPL["u_" + nm] = [(OLD, "#pragma opt_unroll_loops off\nvoid fn_80409D20(void) {\n" + body.strip("\n") + "\n}\n#pragma opt_unroll_loops reset\n")]
    REPL["uc_" + nm] = [(OLD, "#pragma opt_unroll_loops off\n#pragma opt_common_subs off\nvoid fn_80409D20(void) {\n" + body.strip("\n") + "\n}\n#pragma opt_common_subs reset\n#pragma opt_unroll_loops reset\n")]
SCORE = ["fn_80409D20"]
