"""Wave 55 (agent G4): EffectShimmerRW3::Draw: optimizer pragmas on the predeclared-floats source
(distance's local is merged into the call-result copy, which colsim says retail does not do)."""
SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
HEAD = "#pragma pool_data on\nvoid EffectShimmerRW3::Draw() {"


def pr(*names):
    return [(HEAD, "#pragma pool_data on\n" + "".join("#pragma %s\n" % n for n in names) + "void EffectShimmerRW3::Draw() {")]


REPL = {"base": [], "prop_off": pr("opt_propagation off"), "lt_off": pr("opt_lifetimes off"),
        "cse_off": pr("opt_common_subs off"), "dead_off": pr("opt_dead_assignments off"),
        "li_off": pr("opt_loop_invariants off"), "pa_on": pr("opt_pointer_analysis on")}
