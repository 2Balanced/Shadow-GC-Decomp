"""Wave 42: fn_80051850 case 13 with RenderWare's start declared returning bool."""
SCORE = ["fn_80051850", "fn_80051598"]
D = "int fn_80051598(void *params);\n"
F = "extern \"C\" int fn_80051598(void *params) {\n"
A = "            return fn_80051598(param) != 0;\n"
B = [(D, "bool fn_80051598(void *params);\n"), (F, "extern \"C\" bool fn_80051598(void *params) {\n")]
REPL = {
  "b_ne": B,
  "b_plain": B + [(A, "            return fn_80051598(param);\n")],
  "b_tern": B + [(A, "            return fn_80051598(param) ? 1 : 0;\n")],
  "b_int": B + [(A, "            return (int)fn_80051598(param);\n")],
}
