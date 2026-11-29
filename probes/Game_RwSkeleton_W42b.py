"""Wave 42: fn_80051850 case 13 through an inline wrapper (retail: subfe into r0, then mr r3,r0)."""
SCORE = ["fn_80051850"]
A = "            return fn_80051598(param) != 0;\n"
F = "extern \"C\" int fn_80051850(int event, void *param) {\n"
def W(defn, call):
    return [(F, defn + "\n" + F), (A, "            return " + call + ";\n")]
REPL = {
  "inl_int_tern": W("inline int StartRw(void *p) { return fn_80051598(p) ? 1 : 0; }", "StartRw(param)"),
  "inl_int_ne": W("inline int StartRw(void *p) { return fn_80051598(p) != 0; }", "StartRw(param)"),
  "inl_bool_ne": W("inline bool StartRw(void *p) { return fn_80051598(p) != 0; }", "StartRw(param)"),
  "inl_bool_ne_tern": W("inline bool StartRw(void *p) { return fn_80051598(p) != 0; }", "StartRw(param) ? 1 : 0"),
  "inl_int_tern_tern": W("inline int StartRw(void *p) { return fn_80051598(p) ? 1 : 0; }", "StartRw(param) ? 1 : 0"),
  "inl_int_plain_tern": W("inline int StartRw(void *p) { return fn_80051598(p); }", "StartRw(param) ? 1 : 0"),
  "inl_int_plain_ne": W("inline int StartRw(void *p) { return fn_80051598(p); }", "StartRw(param) != 0"),
  "inl_int_ifret": W("inline int StartRw(void *p) { if (fn_80051598(p)) { return 1; } return 0; }", "StartRw(param)"),
  "inl_int_local": W("inline int StartRw(void *p) { int ok = fn_80051598(p) ? 1 : 0; return ok; }", "StartRw(param)"),
  "inl_int_local_ne": W("inline int StartRw(void *p) { int ok = fn_80051598(p) != 0; return ok; }", "StartRw(param)"),
}
