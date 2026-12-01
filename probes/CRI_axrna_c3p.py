SYMBOLS = {}
BODIES = {}
OLD = "    if (hn->nch == 2) {\n        fn_803CDBA0(hn, 0, -15);\n        fn_803CDBA0(hn, 1, 15);\n    } else {\n        fn_803CDBA0(hn, 0, 0);\n    }\n"
H1 = "static void axrna_init_pan(AxrnaHn *hn) {\n" + OLD + "}\n\n/* Create: one RNARES"
REPL = {}
REPL["help"] = [("/* Create: one RNARES", H1), (OLD, "    axrna_init_pan(hn);\n")]
H2 = "static void axrna_set_pan(AxrnaHn *hn, int ch, int pan) {\n    fn_803CDBA0(hn, ch, pan);\n}\n\n/* Create: one RNARES"
REPL["wrap"] = [("/* Create: one RNARES", H2), (OLD, OLD.replace("fn_803CDBA0", "axrna_set_pan"))]
REPL["vars"] = [(OLD, "    {\n        int l, r;\n        if (hn->nch == 2) {\n            l = -15;\n            r = 15;\n            fn_803CDBA0(hn, 0, l);\n            fn_803CDBA0(hn, 1, r);\n        } else {\n            fn_803CDBA0(hn, 0, 0);\n        }\n    }\n")]
SCORE = ["fn_803CEA60"]
