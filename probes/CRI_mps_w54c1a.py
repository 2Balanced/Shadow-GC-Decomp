B = "    mps_InitHn(mps_work->hn, n);\n"
FN = "int fn_803D4F90(int n, MpsWork *work) {\n"
END = "    fn_803D4B20();\n    return 0;\n}\n"
def ee(c, decl="", ret="return;"):
    return [(FN, FN + decl), (B, "    if (%s) {\n        mps_InitHn(mps_work->hn, n);\n    } else {\n        %s\n    }\n" % (c, ret))]
def pr(r, ps):
    return r + [(FN, "".join("#pragma %s off\n" % p for p in ps) + FN), (END, END + "".join("#pragma %s reset\n" % p for p in ps))]
REPL = {}
base = {
 "k1": ee("ok", "    int ok = 1;\n"),
 "k2": ee("ok != 0", "    int ok;\n", ) ,
 "k3": ee("ok", "    int ok = 1;\n", "return 0;"),
 "k4": ee("n >= 0 || n < 0"),
 "k5": ee("(n | 1) != 0"),
 "k6": ee("(n & 0) == 0"),
 "k7": ee("work == work"),
 "k8": ee("ok", "    const int ok = 1;\n"),
}
base["k2"] = [(FN, FN + "    int ok;\n"), ("    mps_version = mps_build;\n", "    ok = 1;\n    mps_version = mps_build;\n"), (B, "    if (ok != 0) {\n        mps_InitHn(mps_work->hn, n);\n    } else {\n        return;\n    }\n")]
for k, r in base.items():
    REPL[k] = r
    REPL[k + "P"] = pr(r, ["opt_propagation"])
    REPL[k + "A"] = pr(r, ["opt_propagation", "opt_dead_assignments", "opt_dead_code"])
SCORE = ["fn_803D4F90"]
