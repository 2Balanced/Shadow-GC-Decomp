"""Wave 54 (R3): fn_8047E990: named squares, the diagonal term an expression."""
exec(open("probes/RenderWare_RwMatrix_W54R3e.py").read().split("REPL = {}")[0])
RET = "    return rightError + upError + atError + posError;\n"
NS = """    RwV3d sq;
    f32 rightError;
    f32 upError;
    f32 atError;
    f32 posError;

    sq.y = matrix->right.y * matrix->right.y;
    sq.z = matrix->right.z * matrix->right.z;
    rightError = (matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + sq.y + sq.z;
    sq.x = matrix->up.x * matrix->up.x;
    sq.z = matrix->up.z * matrix->up.z;
    upError = sq.x + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f) + sq.z;
    sq.x = matrix->at.x * matrix->at.x;
    sq.y = matrix->at.y * matrix->at.y;
    atError = sq.x + sq.y + (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f);
    posError = R5LengthSq(&matrix->pos);
"""
NV = NS.replace("    RwV3d sq;\n", "    f32 sx;\n    f32 sy;\n    f32 sz;\n").replace("sq.x", "sx").replace("sq.y", "sy").replace("sq.z", "sz")
B = {"ns": NS + RET, "nv": NV + RET}
REPL = {}
for n, e in B.items():
    REPL[n + "_if"] = [(FN, body(e) + FN), (BLK, IFB)]
    REPL[n + "_chk"] = [(FN, body(e) + FN), (BLK, CHK + "        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n")]
    REPL[n + "_and"] = [(FN, body(e) + FN), (BLK, IFB2)]
INNER = NS.replace("    RwV3d sq;\n", "").replace("    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n\n", "")
INNER = "".join("    " + l + "\n" for l in INNER.rstrip("\n").split("\n"))
REPL["ns_inpl"] = [(BLK, CHK + "        RwV3d sq;\n        f32 rightError;\n        f32 upError;\n        f32 atError;\n        f32 posError;\n\n" + INNER + "        if (tolerance->z >= rightError + upError + atError + posError) {\n            isIdentity = 1;\n        }\n    }\n")]
REPL["ns_inpl_and"] = [(BLK, "    if (isNormal && isOrthogonal) {\n        RwV3d sq;\n        f32 rightError;\n        f32 upError;\n        f32 atError;\n        f32 posError;\n\n" + INNER + "        if (tolerance->z >= rightError + upError + atError + posError) {\n            isIdentity = 1;\n        }\n    }\n")]
