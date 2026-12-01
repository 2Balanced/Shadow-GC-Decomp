SCORE = ["fn_803FF678"]
A = "void fn_803FF678(SfdTst *tst) {"
B = "            log->start = log->cur;\n        }\n    }\n}\n"
REPL = {}
for p, v in (("opt_propagation", "off"), ("opt_common_subs", "off"), ("opt_dead_assignments", "off"), ("opt_lifetimes", "off"), ("opt_loop_invariants", "off")):
    REPL[p] = [(A, "#pragma %s %s\n" % (p, v) + A), (B, B + "#pragma %s reset\n" % p)]
REPL["chk"] = [("        if (log->buf != NULL) {\n            memset(log->buf, 0", "        char *buf;\n\n        if ((buf = log->buf) != NULL) {\n            memset(buf, 0")]
REPL["chk"][0] = ("                     \"movave_1st, movave_2nd,  adxt_stat \n\n\";\n\n        if (log->buf != NULL) {\n            memset(log->buf, 0", "                     \"movave_1st, movave_2nd,  adxt_stat \n\n\";\n        char *buf;\n\n        if ((buf = log->buf) != NULL) {\n            memset(buf, 0")
