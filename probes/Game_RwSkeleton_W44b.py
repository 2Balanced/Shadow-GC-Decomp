"""Wave 44: fn_80051850 case 13 (retail: subfe into r0, then mr r3,r0): shapes that keep the call's
result alive past the comparison or go through an assignment, alone and under each optimizer
pragma scoped to the function."""
SCORE = ["fn_80051850"]
A = "            return fn_80051598(param) != 0;\n"
H = "extern \"C\" int fn_80051850(int event, void *param) {\n"
N = "extern \"C\" void fn_80051830(char *path) {\n"
S = {
  "assign_ret": "            return result = fn_80051598(param) ? 1 : 0;\n",
  "assign_in_cond": "        {\n            int r;\n            return (r = fn_80051598(param)) ? 1 : 0;\n        }\n",
  "local_tern": "        {\n            int ok = fn_80051598(param) ? 1 : 0;\n            return ok;\n        }\n",
  "local_then_res": "        {\n            int ok = fn_80051598(param);\n            result = ok ? 1 : 0;\n            return result;\n        }\n",
  "if_one_else_r": "        {\n            int ok = fn_80051598(param);\n            if (ok) {\n                return 1;\n            }\n            return ok;\n        }\n",
  "and_one": "            return (fn_80051598(param) ? 1 : 0) & 1;\n",
  "neg_neg": "            return -(fn_80051598(param) ? -1 : 0);\n",
  "comma": "            return (fn_80051598(param) ? 1 : 0, result = fn_80051598(param) ? 1 : 0);\n",
  "eq_false": "            return (fn_80051598(param) == 0) ? 0 : 1;\n",
  "nested": "            return (fn_80051598(param) ? 1 : 0) ? 1 : 0;\n",
  "ugt": "            return (unsigned int)fn_80051598(param) > 0u ? 1 : 0;\n",
}
REPL = {}
for k, v in S.items():
    REPL[k] = [(A, v)]
for k in ("local_tern", "local_then_res", "assign_ret", "assign_in_cond"):
    for p in ("opt_propagation", "opt_lifetimes", "opt_dead_assignments", "opt_common_subs"):
        REPL[k + "_" + p[4:8]] = [(A, S[k]), (H, "#pragma %s off\n" % p + H), (N, "#pragma %s reset\n" % p + N)]
