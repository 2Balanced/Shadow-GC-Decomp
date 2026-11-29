"""Wave 42: ParseEscape - optimizer pragmas around the function (retail reloads text[1] per pass)."""
SCORE = ["ParseEscape__Q37AdvReal9StaffRoll4FontFPCc"]
F = "const char *Font::ParseEscape(const char *text) {\n"
E = "    return p;\n}\n"
def P(*names):
    on = "".join("#pragma %s off\n" % n for n in names)
    off = "".join("#pragma %s reset\n" % n for n in names)
    return [(F, on + F), (E, E + off)]
REPL = {
  "ptr_off": P("opt_pointer_analysis"),
  "partial_off": P("opt_partial"),
  "lifetimes_off": P("opt_lifetimes"),
  "dead_assign_off": P("opt_dead_assignments"),
  "unroll_off": P("opt_unroll_loops"),
  "ptr_licm_off": P("opt_pointer_analysis", "opt_loop_invariants"),
  "partial_licm_off": P("opt_partial", "opt_loop_invariants"),
  "sr_licm_off": P("opt_strength_reduction", "opt_loop_invariants"),
}
