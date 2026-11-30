"""Wave 46 (r1): fn_80493C84, the format copied ahead of the antialiasing test."""
SCORE = ["fn_80493C84"]
U = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
REPL = {
 "if": [(U, "        used = format;\n        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n")],
}
H = """        RwInt32 used;
        sDlRenderMode = *mode;
"""
IF = "        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n"
REPL["first"] = [(H, "        RwInt32 used = format;\n        sDlRenderMode = *mode;\n"), (U, IF)]
REPL["first2"] = [(H, "        RwInt32 used;\n        used = format;\n        sDlRenderMode = *mode;\n"), (U, IF)]
REPL["first3"] = [(H, "        RwInt32 used = format;\n        sDlRenderMode = *mode;\n"), (U, "        if (sDlRenderMode.gx.aa != 0) {\n            used = 2;\n        }\n")]
REPL["first4"] = [(H, "        RwInt32 used = format;\n        sDlRenderMode = *mode;\n"), (U, "        if (lbl_805F164C->gx.aa) used = 2;\n")]
REPL = {}
REPL["ifelse"] = [(U, "        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        } else {\n            used = format;\n        }\n")]
REPL["ifelse2"] = [(U, "        if (lbl_805F164C->gx.aa == 0) {\n            used = format;\n        } else {\n            used = 2;\n        }\n")]
REPL["neg"] = [(U, "        used = (lbl_805F164C->gx.aa == 0) ? format : 2;\n")]
REPL["stores"] = [(U + "        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n", "        if (lbl_805F164C->gx.aa != 0) {\n            lbl_805F15E4 = 2;\n            lbl_805F15E8 = 2;\n        } else {\n            lbl_805F15E4 = format;\n            lbl_805F15E8 = format;\n        }\n")]
REPL["stores2"] = [(U + "        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n", "        lbl_805F15E8 = lbl_805F15E4 = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n")]
REPL["or"] = [(U, "        used = format;\n        lbl_805F164C->gx.aa && (used = 2);\n")]
