"""Wave 44: fn_80051850 with two variables, as a small test unit showed (build/t): the status of
the two handlers in one variable (`es`) that the default case and the else branch hand on, and the
result of each case in another. GC/2.7 then cannot put case 13's comparison in r3."""
SCORE = ["fn_80051850"]
SRC = open("src/Game/RwSkeleton.cpp", encoding="utf-8").read()
s = SRC.index("extern \"C\" int fn_80051850(int event, void *param) {")
e = SRC.index("extern \"C\" void fn_80051830(char *path)")
OLD = SRC[s:e]
def fn(tail, default="        default:\n            result = es;\n            break;\n", c13="result = fn_80051598(param) ? 1 : 0;", decl="int result;"):
    return """extern "C" int fn_80051850(int event, void *param) {
    %s
    int es = fn_80050EBC(event, param);
    if (es != 2) {
        return es;
    }
    es = fn_80048E90(event, param);
    if (event == 21) {
        lbl_80575CF0.m_quit = 1;
    }
    if (es == 2) {
        switch (event) {
        case 15:
            result = fn_80050F00(s_defaultVideoMode) ? 1 : 0;
            break;
        case 1:
            fn_80051850(2, param);
            result = 1;
            break;
        case 28: {
            int processed;
            if (strcmp((const char *)param, "-vms") == 0) {
                s_defaultVideoMode = 0;
                processed = 1;
            } else {
                processed = 0;
            }
            result = processed ? 1 : 0;
            break;
        }
        case 3:
            result = 1;
            break;
        case 10:
            result = 1;
            break;
        case 14:
            Terminate();
            result = 1;
            break;
        case 13:
            %s
            break;
        case 17:
            fn_80050F08();
            result = 1;
            break;
        case 16:
            result = Initialize() ? 1 : 0;
            break;
%s        }
%s}

""" % (decl, c13, default, tail)
T1 = "    } else {\n        result = es;\n    }\n    return result;\n"
T2 = "        return result;\n    }\n    return es;\n"
REPL = {
  "es_both": [(OLD, fn(T1))],
  "es_both_ret": [(OLD, fn(T2, "        default:\n            return es;\n"))],
  "es_both_ne": [(OLD, fn(T1, c13="result = fn_80051598(param) != 0;"))],
  "es13b": [(OLD, fn(T1, c13="es = fn_80051598(param) ? 1 : 0;\n            result = es;"))],
}
