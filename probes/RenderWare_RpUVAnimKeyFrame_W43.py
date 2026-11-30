r'''RenderWare/RpUVAnimKeyFrame.c (wave 43): fn_8045345C (mul-recip): the determinant test's operand
order and form (retail compares the determinant with 0.0f as fcmpu det, zero).'''
OLD = "    if (determinant != 0.0f) {\n"
REPL = {
    "zero_first": [(OLD, "    if (0.0f != determinant) {\n")],
    "eq_else": [(OLD, "    if (determinant == 0.0f) {\n    } else {\n")],
    "not_eq": [(OLD, "    if (!(determinant == 0.0f)) {\n")],
    "bool": [(OLD, "    if (determinant) {\n")],
}
SCORE = ["fn_8045345C"]
