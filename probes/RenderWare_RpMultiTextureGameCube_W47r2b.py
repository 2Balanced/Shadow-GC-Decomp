"""Wave 47 (r2): fn_804A6CDC/fn_804A6E34 - register/volatile spellings of v1/v2."""
SCORE = ["fn_804A6CDC"]
D = "    u8 v2;\n    u8 v1;\n"
REPL = {
 "reg": [(D, "    register u8 v2;\n    register u8 v1;\n")],
 "reg_d": [(D, "    register u8 v1;\n    register u8 v2;\n")],
 "regv0": [("    u32 v0 = INDEX(i);\n", "    register u32 v0 = INDEX(i);\n")],
 "ptr": [("#define INDEX(k) (indices[stride * (k)])\n    u32 v0", "#define INDEX(k) (*(indices + stride * (k)))\n    u32 v0")],
}
