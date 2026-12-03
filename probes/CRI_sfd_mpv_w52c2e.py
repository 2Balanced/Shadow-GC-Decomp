SCORE = ["fn_803F47F4"]
REPL = {}
A = """        f = 0;
        tc = tc0->v;
"""
REPL["e1"] = [(A, "        tc = tc0->v;\n        f = 0;\n")]
REPL["e2"] = [(A, "        s32 g = 0;\n        tc = tc0->v;\n"), ("            f = 1;\n            break;\n        case 3:\n            f = 1;", "            g = 1;\n            break;\n        case 3:\n            g = 1;"), ("        if (f == 0 && hn->xA1C", "        if (g == 0 && hn->xA1C")]
REPL["e3"] = [(A, "        SfdMpvTc *q = tc0;\n        f = 0;\n        tc = q->v;\n")]
REPL["e4"] = [(A, "        f = 0;\n        tc = (tc0)->v;\n"), ("    SfdMpvTc *tc0;\n", "    SfdMpvTc *tc0;\n    SfdMpvTc *dummy;\n")]
REPL["e5"] = [("        if (f == 0 && hn->xA1C != 0) {", "        if (!f && hn->xA1C != 0) {")]
REPL["e6"] = [("        if (f == 0 && hn->xA1C != 0) {\n            tc.tref = 0;\n        }", "        if (f == 0) {\n            if (hn->xA1C != 0) {\n                tc.tref = 0;\n            }\n        }")]
