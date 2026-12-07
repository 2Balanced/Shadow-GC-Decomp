D = "void fn_8040A30C(CftDst *dst, CftArg *arg)"
REPL = {}
for nm, sig in [("cc", "void fn_8040A30C(const CftDst *dst, const CftArg *arg)"),
                ("cd", "void fn_8040A30C(const CftDst *dst, CftArg *arg)"),
                ("ca", "void fn_8040A30C(CftDst *dst, const CftArg *arg)")]:
    REPL[nm] = [(D + ";", sig + ";"), (D + " {", sig + " {")]
SCORE = ["fn_8040A30C"]
