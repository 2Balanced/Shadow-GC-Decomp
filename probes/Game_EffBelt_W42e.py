"""Wave 42: EffBelt::Impl::Draw - optimizer pragmas (retail loads g before b and y before z)."""
SCORE = ["Draw__Q34Test7EffBelt4ImplFv"]
F = "void EffBelt::Impl::Draw() {\n"
E = "        RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend);\n    }\n}\n"
def P(*names):
    on = "".join("#pragma %s off\n" % n for n in names)
    off = "".join("#pragma %s reset\n" % n for n in names)
    return [(F, on + F), (E, E + off)]
REPL = {
  "ptr_off": P("opt_pointer_analysis"),
  "prop_off": P("opt_propagation"),
  "cse_off": P("opt_common_subs"),
  "lifetimes_off": P("opt_lifetimes"),
  "sched_off": [(F, "#pragma scheduling off\n" + F), (E, E + "#pragma scheduling reset\n")],
  "peep_off": [(F, "#pragma peephole off\n" + F), (E, E + "#pragma peephole reset\n")],
}
