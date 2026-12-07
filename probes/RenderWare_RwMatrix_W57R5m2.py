"""Wave 57 (R5): the identity error written in fn_8047E990 itself (no inline), H base: what is shared."""
SCORE = ["fn_8047E990"]
exec(open("probes/RenderWare_RwMatrix_W57R5k.py", encoding="utf-8").read().split("# KGRID")[0])
EXPR = {
 "c1": "(matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + matrix->right.y * matrix->right.y + matrix->right.z * matrix->right.z + (matrix->up.x * matrix->up.x + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f) + matrix->up.z * matrix->up.z) + (matrix->at.x * matrix->at.x + matrix->at.y * matrix->at.y + (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f)) + (matrix->pos.x * matrix->pos.x + matrix->pos.y * matrix->pos.y + matrix->pos.z * matrix->pos.z)",
}
REPL = {}
for n, e in EXPR.items():
    REPL["m_F5" + n] = H + caller(PRE0, "    isIdentity = 0;\n    if (isNormal && isOrthogonal) {\n        if (tolerance->z >= %s) {\n            isIdentity = 1;\n        }\n    }\n" % e)
    REPL["m_F2" + n] = H + caller(PRE, "    isIdentity = 0;\n    check = isNormal && isOrthogonal;\n    if (check) {\n        if (tolerance->z >= %s) {\n            isIdentity = 1;\n        }\n    }\n" % e)
