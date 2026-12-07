"""Wave 53 (R3): fn_80493C84, more ternary/if shapes."""
SCORE = ["fn_80493C84"]
OLD = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
AA = "lbl_805F164C->gx.aa"
V = {
 "t_used": "        used = format;\n        used = (%s != 0) ? 2 : used;\n" % AA,
 "t_neg": "        used = !(%s != 0) ? format : 2;\n" % AA,
 "if_else": "        if (%s == 0) {\n            used = format;\n        } else {\n            used = 2;\n        }\n" % AA,
 "if_else2": "        if (%s != 0) {\n            used = 2;\n        } else {\n            used = format;\n        }\n" % AA,
 "or": "        used = format;\n        if (%s) used = 2;\n" % AA,
 "goto": "        used = format;\n        if (%s == 0) goto done;\n        used = 2;\n    done:\n" % AA,
 "mul": "        used = (%s != 0) ? 2 : format + 0;\n" % AA,
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
