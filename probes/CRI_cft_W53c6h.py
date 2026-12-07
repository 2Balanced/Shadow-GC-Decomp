D = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl)"
REPL = {}
for nm, sig in [("ccc", "void fn_8040A0E0(const CftDst *dst, const CftArg *arg, const Uint8 *tbl)"),
                ("cc", "void fn_8040A0E0(const CftDst *dst, const CftArg *arg, Uint8 *tbl)"),
                ("cd", "void fn_8040A0E0(const CftDst *dst, CftArg *arg, Uint8 *tbl)"),
                ("ca", "void fn_8040A0E0(CftDst *dst, const CftArg *arg, Uint8 *tbl)"),
                ("ct", "void fn_8040A0E0(CftDst *dst, CftArg *arg, const Uint8 *tbl)")]:
    REPL[nm] = [(D + ";", sig + ";"), (D + " {", sig + " {")]
SCORE = ["fn_8040A0E0"]
