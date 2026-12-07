"""Wave 53 (R1): fn_8049C1E0 after size02 (19 rows): scoped optimizer pragmas, alone and in pairs."""
import itertools
SCORE = ["fn_8049C1E0"]
HEAD = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {\n"
TAIL = "fail:\n    fn_8049BA30(pipeline, pipeline);\n    return NULL;\n}\n"
PR = ["opt_common_subs off", "opt_loop_invariants off", "opt_lifetimes off", "opt_dead_assignments off",
      "opt_propagation off", "opt_pointer_analysis on", "opt_strength_reduction off", "opt_dead_code off"]
def P(names):
    pre = "".join("#pragma %s\n" % n for n in names)
    post = "".join("#pragma %s reset\n" % n.split()[0] for n in names)
    return [(HEAD, pre + HEAD), (TAIL, TAIL + post)]
REPL = {}
for n in PR:
    REPL[n.split()[0]] = P([n])
for a, b in itertools.combinations(PR, 2):
    REPL[a.split()[0] + "+" + b.split()[0]] = P([a, b])
