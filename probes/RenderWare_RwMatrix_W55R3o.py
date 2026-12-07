"""Wave 55 (R3): fn_8047E990: the tolerance's load after the identity error, compare order kept."""
SCORE = ["fn_8047E990"]
T = "        if (tolerance->z >= R5IdentityError(matrix)) {\n"
U1 = "        f32 error = R5IdentityError(matrix);\n        f32 tol = tolerance->z;\n\n        if (tol >= error) {\n"
FN = "RwMatrix *fn_8047E990(RwMatrix *matrix, const RwV3d *tolerance) {\n"
INL = "static inline RwBool R5IsIdentity("
END = "    matrix->flags = flags;\n    return matrix;\n}\n"
REPL = {
 "u1": [(T, U1)],
 "u1p": [(T, U1), (INL, "#pragma opt_propagation off\n" + INL), (END, END + "#pragma opt_propagation reset\n")],
 "u1d": [(T, U1), (INL, "#pragma opt_dead_assignments off\n" + INL), (END, END + "#pragma opt_dead_assignments reset\n")],
 "u1l": [(T, U1), (INL, "#pragma opt_lifetimes off\n" + INL), (END, END + "#pragma opt_lifetimes reset\n")],
 "u6": [(T, "        f32 error;\n        f32 tol;\n\n        error = R5IdentityError(matrix);\n        tol = tolerance->z;\n        if (tol >= error) {\n")],
 "u7": [(T, "        f32 tol;\n        f32 error;\n\n        error = R5IdentityError(matrix);\n        tol = tolerance->z;\n        if (tol >= error) {\n")],
}
