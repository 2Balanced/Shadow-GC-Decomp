L0 = "    for (i = 0; i < 9; i++) {\n        tbl[i] = 0;\n    }\n"
def blk(t):
    return [(L0, "    {\n        %s k;\n        for (k = 0; k < 9; k++) {\n            tbl[k] = 0;\n        }\n    }\n" % t)]
REPL = {t.replace(" ", "_"): blk(t) for t in ["short", "char", "signed char", "unsigned char", "unsigned short", "long", "int", "unsigned long", "unsigned int", "long long"]}
SCORE = ["fn_803D22F4"]
