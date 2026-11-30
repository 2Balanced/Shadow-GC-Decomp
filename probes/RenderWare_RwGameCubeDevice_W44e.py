"""Wave 44 (w5): fn_80493C84 round 5: a ternary whose 2 is not a plain integer constant when the
conditional is generated (the constant arm is what GC/2.7 evaluates ahead of the branch)."""
SCORE = ["fn_80493C84"]
OLD = """        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;
"""
def v(s, extra=()):
    return [(OLD, s)] + list(extra)
D = ("        RwInt32 used;\n", "        RwInt32 used;\n        RwInt32 two;\n")
REPL = {
    "comma_a": v("        used = (lbl_805F164C->gx.aa != 0) ? (format, 2) : format;\n"),
    "comma_b": v("        used = (lbl_805F164C->gx.aa == 0) ? format : (format, 2);\n"),
    "comma_c": v("        used = (lbl_805F164C->gx.aa != 0) ? (0, 2) : format;\n"),
    "comma_d": v("        used = (lbl_805F164C->gx.aa == 0) ? (format, format) : 2;\n"),
    "asg_a": v("        used = (lbl_805F164C->gx.aa != 0) ? (two = 2) : format;\n", [D]),
    "asg_b": v("        used = (lbl_805F164C->gx.aa == 0) ? format : (two = 2);\n", [D]),
    "asg_c": v("        used = (lbl_805F164C->gx.aa != 0) ? (used = 2) : format;\n"),
    "asg_d": v("        used = (lbl_805F164C->gx.aa == 0) ? format : (used = 2);\n"),
    "asg_e": v("        used = (lbl_805F164C->gx.aa == 0) ? (used = format) : 2;\n"),
    "asg_f": v("        used = (lbl_805F164C->gx.aa != 0) ? 2 : (used = format);\n"),
    "nest_a": v("        used = (lbl_805F164C->gx.aa != 0) ? (format == 2 ? format : 2) : format;\n"),
    "var_a": v("        two = 2;\n        used = (lbl_805F164C->gx.aa != 0) ? two : format;\n", [D]),
    "var_b": v("        two = 2;\n        used = (lbl_805F164C->gx.aa == 0) ? format : two;\n", [D]),
    "u8two": v("        used = (lbl_805F164C->gx.aa != 0) ? (u8)2 : format;\n"),
    "s16fmt": v("        used = (lbl_805F164C->gx.aa != 0) ? 2 : (RwInt32)(u32)format;\n"),
    "or2": v("        used = (lbl_805F164C->gx.aa != 0) ? (format & 0 | 2) : format;\n"),
}
