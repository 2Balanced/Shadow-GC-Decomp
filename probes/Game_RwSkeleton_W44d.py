"""Wave 44: fn_80051850 with two variables (see _W44c): which cases assign the result and break,
and which return, decides where GC/2.7 leaves the comparison in r0 and moves it."""
SCORE = ["fn_80051850"]
SRC = open("src/Game/RwSkeleton.cpp", encoding="utf-8").read()
s = SRC.index("extern \"C\" int fn_80051850(int event, void *param) {")
e = SRC.index("extern \"C\" void fn_80051830(char *path)")
OLD = SRC[s:e]
CASES = [
  ("15", "", "fn_80050F00(s_defaultVideoMode) ? 1 : 0"),
  ("1", "            fn_80051850(2, param);\n", "1"),
  ("28", "            int processed;\n            if (strcmp((const char *)param, \"-vms\") == 0) {\n                s_defaultVideoMode = 0;\n                processed = 1;\n            } else {\n                processed = 0;\n            }\n", "processed ? 1 : 0"),
  ("3", "", "1"),
  ("10", "", "1"),
  ("14", "            Terminate();\n", "1"),
  ("13", "", "fn_80051598(param) ? 1 : 0"),
  ("17", "            fn_80050F08();\n", "1"),
  ("16", "", "Initialize() ? 1 : 0"),
]
def fn(brk, tail, default, c13=None):
    out = """extern "C" int fn_80051850(int event, void *param) {
    int result;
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
"""
    for n, pre, val in CASES:
        out += "        case %s: {\n%s" % (n, pre)
        if n == "13" and c13:
            out += c13
        elif n in brk:
            out += "            result = %s;\n            break;\n" % val
        else:
            out += "            return %s;\n" % val
        out += "        }\n"
    out += default + "        }\n" + tail + "}\n\n"
    return out
ALL = [c[0] for c in CASES]
T1 = "    } else {\n        result = es;\n    }\n    return result;\n"
T2 = "        return result;\n    }\n    return es;\n"
D1 = "        default:\n            result = es;\n            break;\n"
D2 = "        default:\n            return es;\n"
REPL = {
  "only13": [(OLD, fn(["13"], T1, D1))],
  "only13_t2": [(OLD, fn(["13"], T2, D2))],
  "all_but15": [(OLD, fn([c for c in ALL if c != "15"], T1, D1))],
  "all_but15_t2": [(OLD, fn([c for c in ALL if c != "15"], T2, D2))],
  "calls3": [(OLD, fn(["15", "13", "16"], T1, D1))],
  "c13_16": [(OLD, fn(["13", "16"], T1, D1))],
  "c13_16_28": [(OLD, fn(["13", "16", "28"], T1, D1))],
  "all_es13": [(OLD, fn(ALL, T1, D1, "            es = fn_80051598(param) ? 1 : 0;\n            result = es;\n            break;\n"))],
  "ret_es13": [(OLD, fn([], T1, D1, "            es = fn_80051598(param) ? 1 : 0;\n            result = es;\n            break;\n"))],
  "ret_es13_ret": [(OLD, fn([], T2, D2, "            es = fn_80051598(param) ? 1 : 0;\n            return es;\n"))],
}
