"""Wave 56 (R3): fn_80493C84: the constant arm from a narrow local (a conversion the back end folds late?)."""
SCORE = ["fn_80493C84"]
T = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
D = "        RwInt32 used;\n"
REPL = {}
for ty in ("RwUInt8", "RwInt8", "RwUInt16", "RwInt16", "RwReal"):
    REPL["v_" + ty] = [(D, D + "        " + ty + " two = 2;\n"), (T, "        used = (lbl_805F164C->gx.aa != 0) ? two : format;\n")]
    REPL["c_" + ty] = [(T, "        used = (lbl_805F164C->gx.aa != 0) ? (" + ty + ")2 : format;\n")]
REPL["fwd"] = [(T, "        used = (lbl_805F164C->gx.aa != 0) ? lbl_805F15EC - 40 : format;\n")]
