"""Wave 57 (R5): on H_RUAp2 (retail's schedule): what keeps the error's sum ahead of the tolerance load."""
SCORE = ["fn_8047E990"]
exec(open("probes/RenderWare_RwMatrix_W57R5g.py", encoding="utf-8").read().split("# GRID")[0])
BASE = H + [(IDOLD, body("ptr", "blk", "four", "sq", "ex"))]
RET4 = "    return rightError + upError + atError + posError;\n"
CMP = "        if (tolerance->z >= R5IdentityError(matrix)) {\n"
REPL = {
 "B1": BASE,
 "B2": BASE + [(RET4, "    error = rightError + upError + atError + posError;\n    return error;\n"), ("    f32 posError;\n", "    f32 posError;\n    f32 error;\n")],
 "B3": BASE + [(CMP, "        f32 error = R5IdentityError(matrix);\n\n        if (tolerance->z >= error) {\n")],
 "B6": BASE + [(CMP, "        if (R5IdentityError(matrix) <= tolerance->z) {\n")],
 "B8": BASE + [(CMP, "        if (!(tolerance->z < R5IdentityError(matrix))) {\n")],
 "B9": BASE + [(RET4, "    return (rightError + upError + atError) + posError;\n")],
 "B10": BASE + [("    RwBool isIdentity = 0;\n    RwBool check = isNormal && isOrthogonal;\n\n    if (check) {\n" + CMP,
                 "    RwBool isIdentity = 0;\n    RwBool check = isNormal && isOrthogonal;\n    f32 error;\n\n    if (check) {\n        error = R5IdentityError(matrix);\n        if (tolerance->z >= error) {\n")],
 "B11": BASE + [("    f32 posError;\n", "    f32 posError;\n    f32 error;\n"), (RET4, "    error = rightError;\n    error += upError;\n    error += atError;\n    error += posError;\n    return error;\n")],
}
DE = ("    f32 posError;\n", "    f32 posError;\n    f32 error;\n")
REPL["B12"] = BASE + [DE, (RET4, "    error = rightError + upError;\n    error += atError;\n    error += posError;\n    return error;\n")]
REPL["B13"] = BASE + [DE, (RET4, "    error = rightError + upError + atError;\n    error += posError;\n    return error;\n")]
REPL["B14"] = BASE + [DE, (RET4, "    error = rightError + upError + atError + posError;\n    return error;\n")]
REPL["B15"] = BASE + [DE, (RET4, "    error = rightError;\n    error = error + upError;\n    error = error + atError;\n    error = error + posError;\n    return error;\n")]
