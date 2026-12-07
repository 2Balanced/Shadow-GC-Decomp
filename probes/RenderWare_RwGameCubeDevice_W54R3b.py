"""Wave 54 (R3): fn_80493C84, the parameter itself overwritten (switch on a saved copy)."""
SCORE = ["fn_80493C84"]
OLDD = "        RwInt32 used;\n"
OLD = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n"
OLDS = "        switch (format) {\n        case 0:\n        case 1:\n            sDlVideoModes"
NEWS = "        switch (used) {\n        case 0:\n        case 1:\n            sDlVideoModes"
AA = "lbl_805F164C->gx.aa"
REPL = {
 "p_if": [(OLDD, "        RwInt32 used = format;\n"), (OLD, "        if (%s != 0) format = 2;\n        lbl_805F15E4 = format;\n        lbl_805F15E8 = format;\n" % AA), (OLDS, NEWS)],
 "p_if2": [(OLDD, "        RwInt32 used;\n"), (OLD, "        used = format;\n        if (%s != 0) format = 2;\n        lbl_805F15E4 = format;\n        lbl_805F15E8 = format;\n" % AA), (OLDS, NEWS)],
 "p_tern": [(OLDD, "        RwInt32 used = format;\n"), (OLD, "        format = (%s != 0) ? 2 : format;\n        lbl_805F15E4 = format;\n        lbl_805F15E8 = format;\n" % AA), (OLDS, NEWS)],
 "p_if_top": [(OLDD, "        RwInt32 used;\n"), ("    if (mode != NULL) {\n        RwInt32 used;\n", "    RwInt32 used = format;\n    if (mode != NULL) {\n"), (OLD, "        if (%s != 0) format = 2;\n        lbl_805F15E4 = format;\n        lbl_805F15E8 = format;\n" % AA), (OLDS, NEWS)],
}
