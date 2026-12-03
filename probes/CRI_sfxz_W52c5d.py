L0 = "    for (i = 0; i < 9; i++) {\n        tbl[i] = 0;\n    }\n"
REPL = {}
for t in ["long", "int", "unsigned long", "unsigned int", "short", "unsigned short", "signed char"]:
    for sn, st in [("plain", "tbl[k] = 0;"), ("lp", "((long *)tbl)[k] = 0;"), ("ip", "((int *)tbl)[k] = 0;"),
                   ("uip", "((unsigned int *)tbl)[k] = 0;"), ("0U", "tbl[k] = 0U;"), ("0L", "tbl[k] = 0L;"),
                   ("vp", "((void **)tbl)[k] = 0;"), ("cp", "((char **)tbl)[k] = 0;")]:
        REPL[t.replace(" ", "_") + "_" + sn] = [(L0, "    {\n        %s k;\n        for (k = 0; k < 9; k++) {\n            %s\n        }\n    }\n" % (t, st))]
SCORE = ["fn_803D22F4"]
