"""Wave 54 (R3): fn_8047E990: identity error bodies x placements."""
exec(open("probes/RenderWare_RwMatrix_W54R3e.py").read().split("REPL = {}")[0])
CUR = OLDI.replace("        ", "    ")
P_LS = "    posError = R5LengthSq(&matrix->pos);\n"
CUR_LS = CUR.split("    posError =")[0] + P_LS
DECL4 = "    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n\n"
RET = "    return rightError + upError + atError + posError;\n"
VD = V.split("    posError = R5Dot")[0]
VLS = VD + P_LS + RET
VLEN = V.replace("R5Dot(&d, &d)", "R5LengthSq(&d)").split("    posError = R5Dot")[0] + P_LS + RET
BODIES_ = {"cur": DECL4 + CUR + RET, "curls": DECL4 + CUR_LS + RET, "vls": VLS, "vlen": VLEN}
REPL = {}
for n, e in BODIES_.items():
    REPL[n + "_if"] = [(FN, body(e) + FN), (BLK, IFB)]
    REPL[n + "_chk"] = [(FN, body(e) + FN), (BLK, CHK + "        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n")]
# in place
REPL["inpl_curls"] = [(OLDI, OLDI.split("        posError =")[0] + "        posError = R5LengthSq(&matrix->pos);\n")]
