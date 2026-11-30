"""Wave 44 (w5): fn_80493C84 round 4: the format's variable made after the structure copy (a block
of its own behind the copy, or an inline function's parameter)."""
SCORE = ["fn_80493C84"]
OLD = """        RwInt32 used;
        sDlRenderMode = *mode;
        lbl_805F164C = &sDlRenderMode;
        lbl_805F15EC = 0x2A;
"""
A = OLD + """        /* Retail moves the format into r5 first and loads the 2 behind the test; a ternary (any
         * spelling, or an inline function) loads the 2 first (3 rows), while `used = format;
         * if (aa) used = 2;` swaps the address and copy registers of the mode copy above (39
         * rows). Probes: probes/Game_RwCpp56_R9.py; wave 42 (probes/RenderWare_RwGameCubeDevice_W42.py)
         * added the tested flag in a local, chained stores, other copy spellings and inline
         * helpers with an if: the same two outcomes. */
        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;
        lbl_805F15E4 = used;
        lbl_805F15E8 = used;
"""
COPY = "        sDlRenderMode = *mode;\n        lbl_805F164C = &sDlRenderMode;\n        lbl_805F15EC = 0x2A;\n"
SIG = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {"
REPL = {
    "block": [(A, COPY + """        {
            RwInt32 used = format;
            if (lbl_805F164C->gx.aa != 0) used = 2;
            lbl_805F15E4 = used;
            lbl_805F15E8 = used;
        }
""")],
    "block2": [(A, COPY + """        {
            RwInt32 used;
            used = format;
            if (lbl_805F164C->gx.aa != 0) {
                used = 2;
            }
            lbl_805F15E4 = used;
            lbl_805F15E8 = used;
        }
""")],
    "inlv": [(A, COPY + "        DlSetFrameFormat(format);\n"), (SIG, """static inline void DlSetFrameFormat(RwInt32 format) {
    if (lbl_805F164C->gx.aa != 0) format = 2;
    lbl_805F15E4 = format;
    lbl_805F15E8 = format;
}

""" + SIG)],
    "inlv2": [(A, COPY + "        DlSetFrameFormat(format);\n"), (SIG, """static inline void DlSetFrameFormat(RwInt32 format) {
    RwInt32 used = format;
    if (lbl_805F164C->gx.aa != 0) used = 2;
    lbl_805F15E4 = used;
    lbl_805F15E8 = used;
}

""" + SIG)],
    "inlr": [(A, COPY + "        used = DlFrameFormat(format);\n        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n"), ("        RwInt32 used;\n        sDlRenderMode", "        RwInt32 used;\n\n        sDlRenderMode"), (SIG, """static inline RwInt32 DlFrameFormat(RwInt32 format) {
    if (lbl_805F164C->gx.aa != 0) format = 2;
    return format;
}

""" + SIG)],
}
