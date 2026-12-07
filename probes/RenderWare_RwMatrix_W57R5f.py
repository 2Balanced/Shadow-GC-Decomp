"""Wave 57 (R5): fn_8047E990's identity error through R5Dot on difference vectors (H base)."""
SCORE = ["fn_8047E990"]
exec(open("probes/RenderWare_RwMatrix_W57R5e.py", encoding="utf-8").read().split("REPL = {}")[0])
D = "    RwV3d d;\n"
def dv(base, k):
    return "".join("    d.%s = matrix->%s.%s%s;\n" % (c, base, c, " - 1.0f" if c == k else "") for c in "xyz")
ER2 = {
 "G1": ident(D + "    f32 error;\n\n" + dv("right", "x") + "    error = R5Dot(&d, &d);\n" + dv("up", "y") + "    error += R5Dot(&d, &d);\n" + dv("at", "z") + "    error += R5Dot(&d, &d);\n    error += R5Dot(&matrix->pos, &matrix->pos);\n    return error;\n"),
 "G2": ident(D + "    f32 rightError;\n    f32 upError;\n    f32 atError;\n\n" + dv("right", "x") + "    rightError = R5Dot(&d, &d);\n" + dv("up", "y") + "    upError = R5Dot(&d, &d);\n" + dv("at", "z") + "    atError = R5Dot(&d, &d);\n    return rightError + upError + atError + R5Dot(&matrix->pos, &matrix->pos);\n"),
 "G3": ident(D + "    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n\n" + dv("right", "x") + "    rightError = R5Dot(&d, &d);\n" + dv("up", "y") + "    upError = R5Dot(&d, &d);\n" + dv("at", "z") + "    atError = R5Dot(&d, &d);\n    posError = R5Dot(&matrix->pos, &matrix->pos);\n    return rightError + upError + atError + posError;\n"),
 "G4": ident("    RwV3d r;\n    RwV3d u;\n    RwV3d a;\n\n" + dv("right", "x").replace("d.", "r.") + dv("up", "y").replace("d.", "u.") + dv("at", "z").replace("d.", "a.") + "    return R5Dot(&r, &r) + R5Dot(&u, &u) + R5Dot(&a, &a) + R5Dot(&matrix->pos, &matrix->pos);\n"),
}
REPL = {}
for fn, fr in FL.items():
    for en, eb in ER2.items():
        REPL[fn + en] = H + [(IDOLD, eb)] + fr
