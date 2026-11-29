"""Wave 42: ArkCannon::Aim. Retail stores the angle straight from the double result (stfs f1) and
compares a rounded copy (frsp f4); the step is f0, 45.0f f3."""
SCORE = ["Aim__9ArkCannonFQ25boost21shared_ptr<8CharInfo>f"]
_F = ("double fn_8040F8FC(const Vec3f *a, const Vec3f *b);", "float fn_8040F8FC(const Vec3f *a, const Vec3f *b);")
A = "    float angle = fn_8040F8FC(&front, &direction);\n    float step = 45.0f * dt * (lbl_805FAD38 / 180.0f);\n"
T = "    if (angle < step) {\n        aimed = true;\n    }\n"
CALL = "    angle = fn_800704AC(angle, (float)step);\n"
REPL = {
    "f": [_F],
    "cast": [(A, A.replace("= fn_8040F8FC(", "= (float)fn_8040F8FC("))],
    "assign": [(A, "    float angle;\n    angle = fn_8040F8FC(&front, &direction);\n    float step = 45.0f * dt * (lbl_805FAD38 / 180.0f);\n")],
    "gt": [(T, "    if (step > angle) {\n        aimed = true;\n    }\n")],
    "dbl_cmp": [(A + T, "    double result = fn_8040F8FC(&front, &direction);\n    float angle = result;\n    float step = 45.0f * dt * (lbl_805FAD38 / 180.0f);\n    if ((float)result < step) {\n        aimed = true;\n    }\n")],
    "dbl_cmp2": [(A + T, "    double result = fn_8040F8FC(&front, &direction);\n    float step = 45.0f * dt * (lbl_805FAD38 / 180.0f);\n    float angle = result;\n    if ((float)result < step) {\n        aimed = true;\n    }\n")],
    "f_dbl_local": [_F, (A, "    float angle = fn_8040F8FC(&front, &direction);\n    double step = 45.0f * dt * (lbl_805FAD38 / 180.0f);\n")],
    "ref_angle": [(A, A), (CALL, "    const float &clamped = fn_800704AC(angle, (float)step);\n    angle = clamped;\n")],
    "cmp_tmp": [(A + T, A + "    float a = angle;\n    if (a < step) {\n        aimed = true;\n    }\n")],
    "aimed_expr": [(T, "    aimed = angle < step;\n")],
}
