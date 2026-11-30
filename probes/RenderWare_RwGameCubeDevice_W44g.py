"""Wave 44 (w5): fn_80493C84 round 7: where `used = format` stands among the copy's statements.
Retail's registers (lis r5 dead before `mr r5,r4`; copy words r7/r6, address r8) say the format's
variable is live across the copy's loads but not across the address's `lis`."""
SCORE = ["fn_80493C84"]
OLD = """        sDlRenderMode = *mode;
        lbl_805F164C = &sDlRenderMode;
        lbl_805F15EC = 0x2A;
"""
T = """        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;
"""
IF = "        if (lbl_805F164C->gx.aa != 0) used = 2;\n"
D = ("        RwInt32 used;\n", "        RwInt32 used;\n        RwDlRenderMode *dst;\n")
REPL = {
    "a": [(OLD, "        lbl_805F164C = &sDlRenderMode;\n        used = format;\n        *lbl_805F164C = *mode;\n        lbl_805F15EC = 0x2A;\n"), (T, IF)],
    "b": [(OLD, "        dst = &sDlRenderMode;\n        used = format;\n        *dst = *mode;\n        lbl_805F164C = dst;\n        lbl_805F15EC = 0x2A;\n"), (T, IF), D],
    "c": [(OLD, "        used = format;\n        sDlRenderMode = *mode;\n        lbl_805F164C = &sDlRenderMode;\n        lbl_805F15EC = 0x2A;\n"), (T, IF)],
    "d": [(OLD, "        sDlRenderMode = *mode;\n        used = format;\n        lbl_805F164C = &sDlRenderMode;\n        lbl_805F15EC = 0x2A;\n"), (T, IF)],
    "e": [(OLD, "        sDlRenderMode = *mode;\n        lbl_805F164C = &sDlRenderMode;\n        used = format;\n        lbl_805F15EC = 0x2A;\n"), (T, IF)],
    "f": [(OLD, "        dst = &sDlRenderMode;\n        used = format;\n        *dst = *mode;\n        lbl_805F164C = dst;\n        lbl_805F15EC = 0x2A;\n"), (T, "        if (dst->gx.aa != 0) used = 2;\n"), D],
    "g": [(OLD, "        lbl_805F15EC = 0x2A;\n        used = format;\n        sDlRenderMode = *mode;\n        lbl_805F164C = &sDlRenderMode;\n"), (T, IF)],
    "h": [(OLD, "        dst = &sDlRenderMode;\n        *dst = *mode;\n        lbl_805F164C = dst;\n        lbl_805F15EC = 0x2A;\n        used = format;\n"), (T, "        if (dst->gx.aa != 0) used = 2;\n"), D],
    "i": [(OLD, "        dst = &sDlRenderMode;\n        *dst = *mode;\n        lbl_805F164C = dst;\n        lbl_805F15EC = 0x2A;\n"), (T, "        used = (dst->gx.aa != 0) ? 2 : format;\n"), D],
}
