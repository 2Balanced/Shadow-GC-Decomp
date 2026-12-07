"""Wave 54 (R3): fn_80493C84, ternary arms that are not constants at the frontend."""
SCORE = ["fn_80493C84"]
OLD = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
AA = "lbl_805F164C->gx.aa"
V = {
 "subself": "        used = (%s != 0) ? (format - format) + 2 : format;\n" % AA,
 "xorself": "        used = (%s != 0) ? (format ^ format) + 2 : format;\n" % AA,
 "mul0": "        used = (%s != 0) ? format * 0 + 2 : format;\n" % AA,
 "and0": "        used = (%s != 0) ? (format & 0) | 2 : format;\n" % AA,
 "sub_neg": "        used = (%s != 0) ? 2 - (format - format) : format;\n" % AA,
 "inv_sub": "        used = (%s == 0) ? format : (format - format) + 2;\n" % AA,
 "if_sub": "        used = format;\n        if (%s != 0) used = (format - format) + 2;\n" % AA,
 "if_used_sub": "        used = format;\n        if (%s != 0) used = (used - used) + 2;\n" % AA,
 "t_used_sub": "        used = format;\n        used = (%s != 0) ? (used - used) + 2 : used;\n" % AA,
 "shl": "        used = (%s != 0) ? (1 << 1) : format;\n" % AA,
 "cmpaa": "        used = ((%s) ? 1 : 0) ? 2 : format;\n" % AA,
 "fmtpl": "        used = (%s != 0) ? 2 : format + 0;\n" % AA,
 "andm": "        used = (%s != 0) ? (format | 2) & 2 : format;\n" % AA,
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
