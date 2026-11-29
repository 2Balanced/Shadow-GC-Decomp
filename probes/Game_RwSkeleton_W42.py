"""Wave 42: fn_80051850 case 13 (retail: addic/subfe into r0, then mr r3,r0)."""
SCORE = ["fn_80051850"]
A = "            return fn_80051598(param) != 0;\n"
ENUM = "extern \"C\" int fn_80051850(int event, void *param) {\n"
REPL = {
  "bool_local_ret": [(A, "        {\n            bool ok = fn_80051598(param);\n            return ok;\n        }\n")],
  "bool_local_tern": [(A, "        {\n            bool ok = fn_80051598(param);\n            return ok ? 1 : 0;\n        }\n")],
  "int_local_tern2": [(A, "        {\n            int ok = fn_80051598(param) ? 1 : 0;\n            return ok ? 1 : 0;\n        }\n")],
  "result_assign_break": [(A, "            result = fn_80051598(param) != 0;\n            break;\n")],
  "result_assign_tern_break": [(A, "            result = fn_80051598(param) ? 1 : 0;\n            break;\n")],
  "bool_ret_cast_int": [(A, "            return (int)(bool)fn_80051598(param);\n")],
  "not_not": [(A, "            return !!fn_80051598(param);\n")],
  "u8_local": [(A, "        {\n            u8 ok = fn_80051598(param) != 0;\n            return ok;\n        }\n")],
  "tern_ne": [(A, "            return (fn_80051598(param) != 0) ? 1 : 0;\n")],
  "tern_bool_cast": [(A, "            return (bool)fn_80051598(param) ? 1 : 0;\n")],
  "long_cast": [(A, "            return (long)(fn_80051598(param) != 0);\n")],
  "uint_cast": [(A, "            return (unsigned int)(fn_80051598(param) != 0);\n")],
  "enum_tern": [(ENUM, "enum UnkRsEventStatus { kRsEventError, kRsEventProcessed, kRsEventNotProcessed };\nextern \"C\" int fn_80051850(int event, void *param) {\n"), (A, "            return fn_80051598(param) ? kRsEventProcessed : kRsEventError;\n")],
  "enum_var": [(ENUM, "enum UnkRsEventStatus { kRsEventError, kRsEventProcessed, kRsEventNotProcessed };\nextern \"C\" int fn_80051850(int event, void *param) {\n"), (A, "        {\n            UnkRsEventStatus s = (UnkRsEventStatus)(fn_80051598(param) != 0);\n            return s;\n        }\n")],
}
