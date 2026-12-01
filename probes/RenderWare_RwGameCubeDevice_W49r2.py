"""Wave 49 (r2): fn_80493C84 - the 2 arm hidden from the front end's constant-arm preload."""
SCORE = ["fn_80493C84"]
U = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
D = "        RwInt32 used;\n"
REPL = {
    "constloc": [(D, "        RwInt32 used;\n        const RwInt32 two = 2;\n"), (U, "        used = (lbl_805F164C->gx.aa != 0) ? two : format;\n")],
    "loc": [(D, "        RwInt32 used;\n        RwInt32 two = 2;\n"), (U, "        used = (lbl_805F164C->gx.aa != 0) ? two : format;\n")],
    "loc_first": [(D, "        RwInt32 two = 2;\n        RwInt32 used;\n"), (U, "        used = (lbl_805F164C->gx.aa != 0) ? two : format;\n")],
    "shift": [(U, "        used = (lbl_805F164C->gx.aa != 0) ? (1 << 1) : format;\n")],
    "fmtcast": [(U, "        used = (lbl_805F164C->gx.aa != 0) ? 2 : (RwInt32)(RwUInt32)format;\n")],
    "tern_tern": [(U, "        used = (lbl_805F164C->gx.aa != 0) ? 2 : (format ? format : 0);\n")],
    "sdl": [(U, "        used = (sDlRenderMode.gx.aa != 0) ? 2 : format;\n")],
    "modeaa": [(U, "        used = (mode->gx.aa != 0) ? 2 : format;\n")],
}
