"""Wave 55 (R3): fn_8047E990: the && value's zero as a copy of the identity flag (retail mr r0,r5)."""
SCORE = ["fn_8047E990"]
D = "    RwBool isIdentity;\n"
A = "    isIdentity = 0;\n    check = isNormal && isOrthogonal;\n    if (check) {\n"
FN = "RwMatrix *fn_8047E990(RwMatrix *matrix, const RwV3d *tolerance) {\n"
END = "    matrix->flags = flags;\n    return matrix;\n}\n"
C1 = "    check = isIdentity;\n    if (isNormal && isOrthogonal) {\n        check = 1;\n    }\n    if (check) {\n"
C2 = "    check = isIdentity;\n    if (isNormal) {\n        if (isOrthogonal) {\n            check = 1;\n        }\n    }\n    if (check) {\n"
C3 = "    check = isNormal && isOrthogonal ? 1 : isIdentity;\n    if (check) {\n"
C4 = "    check = isNormal ? (isOrthogonal ? 1 : isIdentity) : isIdentity;\n    if (check) {\n"
REPL = {
 "d_c1": [(D, "    RwBool isIdentity = 0;\n"), (A, C1)],
 "d_c2": [(D, "    RwBool isIdentity = 0;\n"), (A, C2)],
 "d_c3": [(D, "    RwBool isIdentity = 0;\n"), (A, C3)],
 "d_c4": [(D, "    RwBool isIdentity = 0;\n"), (A, C4)],
 "a_c1": [(A, "    isIdentity = 0;\n" + C1)],
 "a_c3": [(A, "    isIdentity = 0;\n" + C3)],
}
for k in list(REPL):
    for p in ("opt_propagation", "opt_dead_assignments"):
        REPL[k + "_" + p[4:8]] = REPL[k] + [(FN, "#pragma %s off\n" % p + FN), (END, END + "#pragma %s reset\n" % p)]
