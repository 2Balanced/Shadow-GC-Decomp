"""Wave 54 (R3): fn_8047E990: plain per-axis sums."""
exec(open("probes/RenderWare_RwMatrix_W54R3e.py").read().split("REPL = {}")[0])
DECL4 = "    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n\n"
RET = "    return rightError + upError + atError + posError;\n"
AX = """    rightError = (matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + matrix->right.y * matrix->right.y + matrix->right.z * matrix->right.z;
    upError = matrix->up.x * matrix->up.x + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f) + matrix->up.z * matrix->up.z;
    atError = matrix->at.x * matrix->at.x + matrix->at.y * matrix->at.y + (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f);
"""
PP = "    posError = matrix->pos.x * matrix->pos.x + matrix->pos.y * matrix->pos.y + matrix->pos.z * matrix->pos.z;\n"
PL = "    posError = R5LengthSq(&matrix->pos);\n"
B = {"pp": DECL4 + AX + PP + RET, "pl": DECL4 + AX + PL + RET}
REPL = {}
for n, e in B.items():
    REPL[n + "_if"] = [(FN, body(e) + FN), (BLK, IFB)]
    REPL[n + "_chk"] = [(FN, body(e) + FN), (BLK, CHK + "        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n")]
    REPL[n + "_and"] = [(FN, body(e) + FN), (BLK, IFB2)]
    inner = e.replace(RET, "").replace("\n    ", "\n        ")
    REPL[n + "_inpl"] = [(BLK, CHK + "    " + inner.lstrip(" ").replace("    f32", "        f32", 1) + "        if (tolerance->z >= rightError + upError + atError + posError) {\n            isIdentity = 1;\n        }\n    }\n")]
