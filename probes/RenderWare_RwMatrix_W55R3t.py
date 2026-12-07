"""Wave 55 (R3): fn_8047E990's head: its own inline copy of the normal-error measure (retail
numbers the up axis's sum above the right axis's partial sum, colsim)."""
SCORE = ["fn_8047E990", "fn_8047E7A8"]
FN = "RwMatrix *fn_8047E990(RwMatrix *matrix, const RwV3d *tolerance) {\n"
CALL = "    isNormal = tolerance->x >= fn_8047E7A8(matrix);\n"
NEWCALL = "    isNormal = tolerance->x >= R5NormalError(matrix);\n"
H = "static inline f32 R5NormalError(const RwMatrix *matrix) {\n    f32 rightError;\n    f32 upError;\n    f32 atError;\n\n"
T = "    return rightError * rightError + upError * upError + atError * atError;\n}\n\n"
LS = lambda a: "    %sError = R5LengthSq(&matrix->%s) - 1.0f;\n" % (a, a)
def inpl(a, k):
    if k == 1:
        return "    {\n        RwV3d sq;\n\n        sq.x = matrix->%s.x * matrix->%s.x;\n        sq.y = matrix->%s.y * matrix->%s.y;\n        sq.z = matrix->%s.z * matrix->%s.z;\n        %sError = sq.x + sq.y + sq.z - 1.0f;\n    }\n" % ((a,) * 7)
    if k == 2:
        return "    %sError = R5LengthSq(&matrix->%s);\n    %sError -= 1.0f;\n" % (a, a, a)
    if k == 3:
        return "    %sError = R5LengthSq(&matrix->%s);\n    %sError = %sError - 1.0f;\n" % (a, a, a, a)
    if k == 4:
        return "    {\n        f32 sx = matrix->%s.x * matrix->%s.x;\n        f32 sy = matrix->%s.y * matrix->%s.y;\n        f32 sz = matrix->%s.z * matrix->%s.z;\n\n        %sError = sx + sy + sz - 1.0f;\n    }\n" % ((a,) * 7)
REPL = {"n0": [(FN, H + LS("right") + LS("up") + LS("at") + T + FN), (CALL, NEWCALL)]}
for k in (1, 2, 3, 4):
    for which in ("u", "r", "a", "ru", "ua", "rua"):
        parts = []
        for a, c in (("right", "r"), ("up", "u"), ("at", "a")):
            parts.append(inpl(a, k) if c in which else LS(a))
        REPL["n%d_%s" % (k, which)] = [(FN, H + "".join(parts) + T + FN), (CALL, NEWCALL)]
