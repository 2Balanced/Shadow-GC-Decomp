"""Wave 42: fn_80051850 case 13 as if/else assignments to a variable (retail: subfe into r0, then mr r3,r0)."""
SCORE = ["fn_80051850"]
A = "            return fn_80051598(param) != 0;\n"
REPL = {
  "ifelse_result": [(A, "            if (fn_80051598(param)) {\n                result = 1;\n            } else {\n                result = 0;\n            }\n            break;\n")],
  "default_then_if": [(A, "            result = 0;\n            if (fn_80051598(param)) {\n                result = 1;\n            }\n            break;\n")],
  "ifelse_local": [(A, "        {\n            int ok;\n            if (fn_80051598(param)) {\n                ok = 1;\n            } else {\n                ok = 0;\n            }\n            return ok;\n        }\n")],
  "default_local": [(A, "        {\n            int ok = 0;\n            if (fn_80051598(param)) {\n                ok = 1;\n            }\n            return ok;\n        }\n")],
  "ifelse_local_tern": [(A, "        {\n            int ok;\n            if (fn_80051598(param)) {\n                ok = 1;\n            } else {\n                ok = 0;\n            }\n            return ok ? 1 : 0;\n        }\n")],
  "ifelse_bool_local": [(A, "        {\n            bool ok;\n            if (fn_80051598(param)) {\n                ok = true;\n            } else {\n                ok = false;\n            }\n            return ok;\n        }\n")],
  "tern_local_ret": [(A, "        {\n            int ok = fn_80051598(param);\n            return ok ? 1 : 0;\n        }\n")],
  "ifret_else": [(A, "            if (fn_80051598(param)) {\n                return 1;\n            } else {\n                return 0;\n            }\n")],
  "ifret_zero_first": [(A, "            if (!fn_80051598(param)) {\n                return 0;\n            }\n            return 1;\n")],
}
