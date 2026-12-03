"""Wave 51 (M1): fn_8041DBD4, which NULL-matrix wrapper carries the effect."""
R = "if (z) { RotZM(0, z); } if (y) { RotYM(0, y); } if (x) { RotXM(0, x); }"
U1 = "                    UnitM(0);\n                " + R
U2 = "                UnitM(0);\n                " + R
TOP = "fn_8040B6F8(TopMatrix());"
REPL = {
    "macro_both": [(U1, U1.replace(R, "ROTATE_ZYX(x, y, z);")), (U2, U2.replace(R, "ROTATE_ZYX(x, y, z);"))],
    "unit1_only": [(U2, U2.replace("UnitM(0);", TOP))],
    "unit2_only": [(U1, U1.replace("UnitM(0);", TOP))],
    "unit2_only_macro1": [(U1, U1.replace("UnitM(0);", TOP).replace(R, "ROTATE_ZYX(x, y, z);"))],
    "rot1_macro": [(U1, U1.replace(R, "ROTATE_ZYX(x, y, z);"))],
    "rot2_macro": [(U2, U2.replace(R, "ROTATE_ZYX(x, y, z);"))],
}
SCORE = ["fn_8041DBD4"]
