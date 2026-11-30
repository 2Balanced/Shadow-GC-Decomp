"""Wave 43 (w5): fn_80493C84, the antialiasing format choice."""
SCORE = ["fn_80493C84"]
OLD = """        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;
        lbl_805F15E4 = used;
        lbl_805F15E8 = used;
"""
SW = "        switch (format) {\n        case 0:\n        case 1:\n            sDlVideoModes[3].depth = 24;"
REPL = {
    "parm": [(OLD, """        if (lbl_805F164C->gx.aa != 0) format = 2;
        lbl_805F15E4 = format;
        lbl_805F15E8 = format;
"""), ("        RwInt32 used;\n        sDlRenderMode = *mode;", "        RwInt32 used = format;\n        sDlRenderMode = *mode;"),
        (SW, SW.replace("switch (format)", "switch (used)"))],
    "parm2": [(OLD, """        if (lbl_805F164C->gx.aa != 0) {
            format = 2;
        }
        lbl_805F15E4 = format;
        lbl_805F15E8 = format;
"""), ("        RwInt32 used;\n        sDlRenderMode = *mode;", "        RwInt32 used;\n        used = format;\n        sDlRenderMode = *mode;"),
        (SW, SW.replace("switch (format)", "switch (used)"))],
    "u32": [(OLD, """        used = format;
        if (lbl_805F164C->gx.aa != 0) used = 2;
        lbl_805F15E4 = used;
        lbl_805F15E8 = used;
"""), ("        RwInt32 used;\n", "        RwUInt32 used;\n")],
    "glob": [(OLD, """        lbl_805F15E4 = format;
        if (lbl_805F164C->gx.aa != 0) lbl_805F15E4 = 2;
        lbl_805F15E8 = lbl_805F15E4;
""")],
    "cast": [(OLD, """        used = (RwInt32)((lbl_805F164C->gx.aa != 0) ? 2 : format);
        lbl_805F15E4 = used;
        lbl_805F15E8 = used;
""")],
    "neg": [(OLD, """        used = !lbl_805F164C->gx.aa ? format : 2;
        lbl_805F15E4 = used;
        lbl_805F15E8 = used;
""")],
}
