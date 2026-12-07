"""Wave 55 (R3): fn_8047E990: the tolerance load numbered after the identity error (colsim)."""
SCORE = ["fn_8047E990"]
T = "        if (tolerance->z >= R5IdentityError(matrix)) {\n"
REPL = {
 "t1": [(T, "        if (R5IdentityError(matrix) <= tolerance->z) {\n")],
 "t2": [(T, "        f32 error = R5IdentityError(matrix);\n\n        if (tolerance->z >= error) {\n")],
 "t3": [(T, "        f32 error = R5IdentityError(matrix);\n\n        if (error <= tolerance->z) {\n")],
 "t4": [(T, "        if (!(R5IdentityError(matrix) > tolerance->z)) {\n")],
 "t5": [(T, "        if (tolerance->z - R5IdentityError(matrix) >= 0.0f) {\n")],
}
