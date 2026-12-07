"""Wave 57 (R5): @N calibration of identity-error bodies inside R5IsIdentity (H base)."""
SCORE = ["fn_8047E990"]
exec(open("probes/RenderWare_RwMatrix_W57R5j.py", encoding="utf-8").read().split("# JGRID")[0])
B = {
 "e0": "    return matrix->pos.x;\n",
 "e1": "    return R5Dot(&matrix->pos, &matrix->pos);\n",
 "e2": "    return R5Dot(&matrix->right, &matrix->right) + R5Dot(&matrix->up, &matrix->up) + R5Dot(&matrix->at, &matrix->at) + R5Dot(&matrix->pos, &matrix->pos);\n",
 "e3": "    f32 x = matrix->pos.x;\n\n    return x * x;\n",
 "e4": "    return matrix->pos.x * matrix->pos.x;\n",
 "e5": "    return (matrix->pos.x - 1.0f) * (matrix->pos.x - 1.0f);\n",
 "e6": "    f32 x;\n\n    x = matrix->pos.x;\n    return x * x;\n",
 "e7": "    f32 x;\n    f32 y;\n\n    x = matrix->pos.x;\n    y = matrix->pos.y;\n    return x * x + y * y;\n",
 "e8": "    f32 x;\n\n    x = matrix->pos.x;\n    x = x * x;\n    return x;\n",
 "e9": "    f32 e;\n\n    e = matrix->pos.x;\n    e += matrix->pos.y;\n    return e;\n",
 "e10": "    return matrix->pos.x + matrix->pos.y;\n",
 "e11": "    return matrix->pos.x * matrix->pos.y;\n",
}
REPL = {}
for n, b in B.items():
    REPL["l_" + n] = H + [(IDOLD, ident(b))]
