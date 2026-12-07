"""Wave 55 (R3): fn_8047E990: the up/at components as locals read above the identity test
(local CSE shares them with the measures' loads; right and pos are read in the block)."""
SCORE = ["fn_8047E990"]
BLK = """        rightError = (matrix->right.x - 1.0f) * (matrix->right.x - 1.0f) + matrix->right.y * matrix->right.y;
        rightError = matrix->right.z * matrix->right.z + rightError;
        upError = matrix->up.x * matrix->up.x + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f);
        upError = matrix->up.z * matrix->up.z + upError;
        atError = matrix->at.x * matrix->at.x + matrix->at.y * matrix->at.y;
        atError = (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f) + atError;
"""
def loc(s):
    for a in ("up", "at"):
        for c in "xyz":
            s = s.replace("matrix->%s.%s" % (a, c), "%s%s" % (a, c.upper()))
    return s
DECL = "    f32 upX, upY, upZ, atX, atY, atZ;\n"
ASSIGN = "".join("    %s%s = matrix->%s.%s;\n" % (a, c.upper(), a, c) for a in ("up", "at") for c in "xyz")
HEAD = "    u32 flags;\n\n"
TOL = "        tolerance = &R5MATRIXGLOBAL->tolerance;\n    }\n"
MEAS = "    isOrthogonal = tolerance->y >= fn_8047E750(matrix);\n"
REPL = {
 "top": [(HEAD, "    u32 flags;\n" + DECL + "\n"), (TOL, TOL + ASSIGN), (BLK, loc(BLK))],
 "first": [(HEAD, "    u32 flags;\n" + DECL + "\n"), ("    if (tolerance == 0) {\n", ASSIGN + "    if (tolerance == 0) {\n"), (BLK, loc(BLK))],
 "aftermeas": [(HEAD, "    u32 flags;\n" + DECL + "\n"), (MEAS, MEAS + ASSIGN), (BLK, loc(BLK))],
 "declfirst": [("    RwBool isNormal;\n", DECL + "    RwBool isNormal;\n"), (TOL, TOL + ASSIGN), (BLK, loc(BLK))],
}
