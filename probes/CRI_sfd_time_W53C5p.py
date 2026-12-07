SCORE = ["fn_803FC4F0"]
OLD = "        } else if (fn_804021BC(t, unit, hn->f_0FFC, lib->f_190[10]) != 0) {\n"
REPL = {
 "a": [(OLD, OLD.replace("hn->f_0FFC", "*(s32 *)((u8 *)hn + 0xFFC)"))],
 "b": [(OLD, OLD.replace("hn->f_0FFC", "*(volatile s32 *)&hn->f_0FFC"))],
 "c": [(OLD, OLD.replace("hn->f_0FFC", "((SfdHn *)hn)->f_0FFC"))],
 "d": [("        } else if (hn->f_0FFC < 0) {\n", "        } else if (*(s32 *)((u8 *)hn + 0xFFC) < 0) {\n")],
 "e": [("        } else if (hn->f_0FFC < 0) {\n", "        } else if ((u32)hn->f_0FFC >> 31) {\n")],
 "f": [("        } else if (hn->f_0FFC < 0) {\n", "        } else if (hn->f_0FFC < 0 && (hn->f_0FFC = 0, 1)) {\n"), ("            hn->f_0FFC = 0;\n            res = 1;\n        } else if (fn_804021BC", "            res = 1;\n        } else if (fn_804021BC")],
}
SCORE = ["fn_803FC4F0", "fn_803FC728"]
for k in list(REPL):
    REPL[k] = REPL[k] + REPL[k]
