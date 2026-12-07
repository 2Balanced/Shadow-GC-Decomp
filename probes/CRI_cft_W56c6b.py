# Wave 56 (C6): fn_80409E1C's preheader (bases r11/r10/r9 in retail, r10/r9/r4 here). schedtrace:
# pass 0 picks the dead `i = 0` (LI, deleted later) into cycle 6's second slot, so the row
# offset's `li 0` goes after the 255.0 load and shares its base's register. Retail's li comes
# before the loads: forms that move the index's init out of the preheader or after the offsets'.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_80409E1C(Float32 (*tbl)[4]) {\n    Sint32 i;\n"
assert SRC.count(H) == 1
A = "    lbl_805E0410 = tbl;\n"
L = "    for (i = 0; i < 256; i++) {\n"
assert SRC.count(L) == 1
REPL = {
    "early": [(H + A, H + "    i = 0;\n" + A), (L, "    for (; i < 256; i++) {\n")],
    "mid": [(L, "    i = 0;\n    for (; i < 256; i++) {\n")],
    "afterA": [(H + A, H + A + "    i = 0;\n"), (L, "    for (; i < 256; i++) {\n")],
    "decl": [(H, "void fn_80409E1C(Float32 (*tbl)[4]) {\n    Sint32 i = 0;\n"), (L, "    for (; i < 256; i++) {\n")],
    "u32": [(H, "void fn_80409E1C(Float32 (*tbl)[4]) {\n    Uint32 i;\n")],
    "dw": [(L, "    i = 0;\n    do {\n"), ("        lbl_805E0408[i][3] = lbl_805E03E4[8] * ((Float32)lbl_805E0414[i] - 128.0f);\n    }\n}\n",
            "        lbl_805E0408[i][3] = lbl_805E03E4[8] * ((Float32)lbl_805E0414[i] - 128.0f);\n    } while (++i < 256);\n}\n")],
}
SCORE = ["fn_80409E1C"]
_a = SRC.index("void fn_80409E1C(Float32 (*tbl)[4]) {\n")
_e = SRC.index("\n}\n", _a) + 3
_F = SRC[_a:_e]
for _p in ["opt_propagation", "opt_common_subs", "opt_loop_invariants", "opt_strength_reduction", "opt_lifetimes", "opt_dead_assignments"]:
    REPL["pr_" + _p] = [(_F, "#pragma %s off\n" % _p + _F + "#pragma %s reset\n" % _p)]
    REPL["prE_" + _p] = REPL["early"] + [(_F.replace(H + A, H + "    i = 0;\n" + A).replace(L, "    for (; i < 256; i++) {\n"), "#pragma %s off\n" % _p + _F.replace(H + A, H + "    i = 0;\n" + A).replace(L, "    for (; i < 256; i++) {\n") + "#pragma %s reset\n" % _p)]
