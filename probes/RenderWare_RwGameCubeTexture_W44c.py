"""Wave 44 (w5): fn_80499C38: the default texture read once for the variable and the call
(retail loads it into r3 and copies it to r31)."""
SCORE = ["fn_80499C38"]
O = "        texture = (RwDlTexture *)lbl_805F1664;\n        fn_8049714C(texture, lbl_805F1660, 0);\n"
REPL = {
    "arg_global": [(O, "        texture = (RwDlTexture *)lbl_805F1664;\n        fn_8049714C(lbl_805F1664, lbl_805F1660, 0);\n")],
    "arg_assign": [(O, "        fn_8049714C(texture = (RwDlTexture *)lbl_805F1664, lbl_805F1660, 0);\n")],
    "base": [],
}
