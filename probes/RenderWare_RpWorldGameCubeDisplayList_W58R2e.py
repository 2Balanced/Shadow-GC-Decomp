"""Wave 58 (R2): file-level optimizer pragmas on the W58R2d inl_for source (fn_8046DA24 register-blind 0,
@631): which keep the other three functions' code and what they do to the @N count (retail @566)."""
SCORE = ["fn_8046D8C8", "fn_8046E3E0", "fn_8046E594"]
src = open("build/t/inl_for.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
INC = '#include "Game/rw/r4.h"\n'
REPL = {"base": [(orig, src)]}
for p in ("opt_lifetimes off", "opt_propagation off", "opt_common_subs off", "opt_loop_invariants off",
          "opt_dead_assignments off", "opt_strength_reduction off", "opt_unroll_loops off", "opt_pointer_analysis on",
          "opt_lifetimes on", "opt_dead_code off"):
    REPL[p.replace(" ", "_")] = [(orig, src.replace(INC, INC + "#pragma %s\n" % p))]
