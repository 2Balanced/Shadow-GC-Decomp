"""Wave 51 (R1): fn_8044DD1C: the best orders of W51R1d under other pragma sets."""
import itertools, os
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RpSkinGameCube_W51R1d.py")).read())
SCORE = ["fn_8044DD1C"]
PRE = "#pragma opt_strength_reduction off\n#pragma opt_propagation off\n"
POST = "#pragma opt_strength_reduction reset\n#pragma opt_propagation reset\n"
SIG = "void fn_8044DD1C(R2Skin *skin, u32 meshIndex, s32 normals) {"
END = "            bone++;\n        }\n    }\n}\n"
PR = ["opt_common_subs", "opt_lifetimes", "opt_loop_invariants", "opt_dead_assignments", "opt_dead_code"]
SETS = []
for n in (1, 2):
    for c in itertools.combinations(PR, n):
        SETS.append(c)
NEW = {}
for name in ["a_j6", "a_j7", "f8_j1_b7", "f8_j1_b8", "f8_j2_b7"]:
    for c in SETS:
        pre = "".join("#pragma %s off\n" % p for p in c)
        post = "".join("#pragma %s reset\n" % p for p in c)
        NEW[name + "+" + "+".join(x[4:] for x in c)] = REPL[name] + [(PRE + SIG, PRE + pre + SIG), (END + POST, END + POST + post)]
    NEW[name + "+noprop"] = REPL[name] + [(PRE, "#pragma opt_strength_reduction off\n"), (POST, "#pragma opt_strength_reduction reset\n")]
REPL = NEW
