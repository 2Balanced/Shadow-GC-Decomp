"""Wave 47 (r2): fn_804A6CDC/fn_804A6E34 - v1/v2 as second webs of their variables (the lever that
closed RpInterpolatorGameCube: only a variable's later web gets a temporary coalesced into it)."""
SCORE = ["fn_804A6CDC", "fn_804A6E34"]
H8 = "    u32 v0 = INDEX(i);\n    u8 v2;\n    u8 v1;\n\n    if (i < 2) {\n"
REPL = {
 "a": [(H8, "    u32 v0;\n    u8 v2;\n    u8 v1;\n\n    v1 = INDEX(i);\n    v0 = v1;\n    if (i < 2) {\n")],
 "b": [(H8, "    u32 v0;\n    u8 v2;\n    u8 v1;\n\n    v2 = INDEX(i);\n    v0 = v2;\n    if (i < 2) {\n")],
 "c": [(H8, "    u32 v0;\n    u8 v2;\n    u8 v1;\n\n    v1 = INDEX(i);\n    v2 = v1;\n    v0 = v2;\n    if (i < 2) {\n")],
 "d": [(H8, "    u32 v0;\n    u8 v2;\n    u8 v1;\n\n    v2 = INDEX(i);\n    v1 = v2;\n    v0 = v1;\n    if (i < 2) {\n")],
}
for k in list(REPL):
    REPL[k + "_d"] = REPL[k] + [("    u8 v2;\n    u8 v1;\n", "    u8 v1;\n    u8 v2;\n")]
