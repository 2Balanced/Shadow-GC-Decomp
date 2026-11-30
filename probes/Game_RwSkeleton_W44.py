"""Wave 44: fn_80051850 case 13 (retail: subfe into r0, then mr r3,r0). The callee fn_80051598 is
the only one of the three tested callees defined in this unit, so its declaration is varied: its
return type, static/inline, and the handler's own return type."""
SCORE = ["fn_80051850", "fn_80051598"]
D = "int fn_80051598(void *params);\n"
F = "extern \"C\" int fn_80051598(void *params) {\n"
A = "            return fn_80051598(param) != 0;\n"
H = "extern \"C\" int fn_80051850(int event, void *param) {\n"
HD = "int fn_80051850(int event, void *param);\n"
T = "            return fn_80051598(param) ? 1 : 0;\n"
def R(t):
    return [(D, t + " fn_80051598(void *params);\n"), (F, "extern \"C\" " + t + " fn_80051598(void *params) {\n")]
REPL = {
  "long_ne": R("long"),
  "long_tern": R("long") + [(A, T)],
  "ulong_tern": R("unsigned long") + [(A, T)],
  "uint_tern": R("unsigned int") + [(A, T)],
  "uint_ne": R("unsigned int"),
  "short_tern": R("short") + [(A, T)],
  "inline_tern": [(D, "inline int fn_80051598(void *params);\n"), (F, "extern \"C\" inline int fn_80051598(void *params) {\n"), (A, T)],
  "inline_ne": [(D, "inline int fn_80051598(void *params);\n"), (F, "extern \"C\" inline int fn_80051598(void *params) {\n")],
  "hlong_tern": [(H, "extern \"C\" long fn_80051850(int event, void *param) {\n"), (HD, "long fn_80051850(int event, void *param);\n"), (A, T)],
  "hlong_long_tern": R("long") + [(H, "extern \"C\" long fn_80051850(int event, void *param) {\n"), (HD, "long fn_80051850(int event, void *param);\n"), (A, T)],
  "tern_long_consts": [(A, "            return fn_80051598(param) ? 1L : 0L;\n")],
  "tern_u_consts": [(A, "            return fn_80051598(param) ? 1u : 0u;\n")],
  "ne_long_zero": R("long") + [(A, "            return fn_80051598(param) != 0L;\n")],
}
