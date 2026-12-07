# Wave 57 (C6): baseline and per-function optimization_level on cft's open functions.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
FUN = {
 "e1c": ("void fn_80409E1C(Float32 (*tbl)[4]) {\n", "/* SFX's alpha conversion callback"),
 "0e0": ("void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n", "#pragma opt_dead_assignments off\n"),
 "630": ("void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n", "/* Finish. */"),
}
REPL = {"base": []}
for k, (a, e) in FUN.items():
    for lv in ("1", "2", "3"):
        REPL[k + "_" + lv] = [(a, "#pragma optimization_level %s\n" % lv + a), (e, "#pragma optimization_level reset\n" + e)]
SCORE = ["fn_80409E1C", "fn_8040A0E0", "fn_8040A630"]
