import itertools
D = "    unsigned char *ytbl;\n    unsigned long *ztbl;\n    long i;\n    ztbl = out + 0x100;\n"
decl = ["    unsigned char *ytbl;\n", "    unsigned long *ztbl;\n", "    long i;\n"]
REPL = {}
for n, p in enumerate(itertools.permutations(decl)):
    REPL["perm%d" % n] = [(D, "".join(p) + "    ztbl = out + 0x100;\n")]
REPL["xtra_int"] = [(D, D.replace("    long i;\n", "    long i;\n    long k;\n").replace("ztbl = out + 0x100;\n", "ztbl = out + 0x100;\n    k = 0;\n"))]
REPL["i_int"] = [(D, D.replace("    long i;\n", "    int i;\n"))]
REPL["sep_i"] = [("    for (i = 16; i <= 235; i++) {\n        ytbl[i] = (i - 16) * 1.164f;\n    }\n",
                  "    {\n        long k;\n        for (k = 16; k <= 235; k++) {\n            ytbl[k] = (k - 16) * 1.164f;\n        }\n    }\n")]
REPL["init"] = [(D, "    unsigned long *ztbl = out + 0x100;\n    unsigned char *ytbl = (unsigned char *)(ztbl + 0x100);\n    long i;\n"),
                ("    ytbl = (unsigned char *)(ztbl + 0x100);\n", "")]
SCORE = ["fn_803D1C04"]
