"""Wave 44 (w5): fn_80493C84: spellings whose result is a temporary made while the code is
generated (retail's r5 is allocated ahead of the structure copy's registers, as a ternary's is)."""
SCORE = ["fn_80493C84"]
OLD = """        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;
"""
def v(s):
    return [(OLD, s)]
REPL = {
    "tern_eq": v("        used = (lbl_805F164C->gx.aa == 0) ? format : 2;\n"),
    "tern_eq_u8": v("        used = ((u8)lbl_805F164C->gx.aa == 0) ? format : 2;\n"),
    "tern_not": v("        used = (!lbl_805F164C->gx.aa) ? format : 2;\n"),
    "tern_nn": v("        used = !(lbl_805F164C->gx.aa != 0) ? format : 2;\n"),
    "tern_bare": v("        used = lbl_805F164C->gx.aa ? 2 : format;\n"),
    "tern_comma": v("        used = (lbl_805F164C->gx.aa != 0) ? (used = format, 2) : format;\n"),
    "tern_in_tern": v("        used = format;\n        used = (lbl_805F164C->gx.aa != 0) ? 2 : used;\n"),
    "tern_self": v("        used = format;\n        used = (lbl_805F164C->gx.aa == 0) ? used : 2;\n"),
    "and": v("        used = format;\n        (lbl_805F164C->gx.aa != 0) && (used = 2);\n"),
    "or": v("        used = format;\n        (lbl_805F164C->gx.aa == 0) || (used = 2);\n"),
    "tern_stmt": v("        used = format;\n        (lbl_805F164C->gx.aa != 0) ? (used = 2) : 0;\n"),
    "tern_stmt2": v("        (lbl_805F164C->gx.aa != 0) ? (used = 2) : (used = format);\n"),
    "tern_stmt3": v("        (lbl_805F164C->gx.aa == 0) ? (used = format) : (used = 2);\n"),
    "tern_long": v("        used = (lbl_805F164C->gx.aa != 0) ? 2L : format;\n"),
    "tern_fmt2": v("        used = (lbl_805F164C->gx.aa != 0) ? 2 : (format + 0);\n"),
    "do_while": v("        used = format;\n        do {\n            if (lbl_805F164C->gx.aa != 0) used = 2;\n        } while (0);\n"),
}
