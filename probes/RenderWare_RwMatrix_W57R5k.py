"""Wave 57 (R5): the identity flag's framework (names, li/mr) around the LLLL identity error."""
SCORE = ["fn_8047E990"]
exec(open("probes/RenderWare_RwMatrix_W57R5j.py", encoding="utf-8").read().split("# JGRID")[0])
E = H + [(IDOLD, mk("L", "L", "L", "L", "ret"))]
FL2 = dict(FL)
def caller(decl, code):
    return [(ISID, ""), (BODY, decl + code + FLAGS3)]
PRE0 = PRE.replace("    RwBool check;\n", "")
FL2["F4"] = [(ISID, "/* The identity flag: tested only when the axes are normal and orthogonal. */\nstatic inline RwBool R5IsIdentity(const RwMatrix *matrix, const RwV3d *tolerance, RwBool check) {\n    RwBool isIdentity = 0;\n\n    if (check) {\n        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n    return isIdentity;\n}\n"),
             ("isIdentity = R5IsIdentity(matrix, tolerance, isNormal, isOrthogonal);", "isIdentity = R5IsIdentity(matrix, tolerance, isNormal && isOrthogonal);")]
FL2["F5"] = caller(PRE0, "    isIdentity = 0;\n    if (isNormal && isOrthogonal) {\n        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n")
FL2["F6"] = caller(PRE, "    isIdentity = 0;\n    check = isNormal && isOrthogonal;\n    if (check && tolerance->z >= R5IdentityError(matrix)) {\n        isIdentity = 1;\n    }\n")
FL2["F7"] = caller(PRE0.replace("    RwBool isIdentity;\n", "    RwBool isIdentity = 0;\n"), "    if ((isNormal && isOrthogonal) != 0) {\n        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n")
FL2["F8"] = caller(PRE, "    isIdentity = 0;\n    check = isNormal && isOrthogonal;\n    if (check) {\n        isIdentity = tolerance->z >= R5IdentityError(matrix);\n    }\n")
FL2["F9"] = caller(PRE0, "    isIdentity = (isNormal && isOrthogonal) ? (tolerance->z >= R5IdentityError(matrix)) : 0;\n")
FL2["F10"] = caller(PRE, "    check = isNormal && isOrthogonal;\n    isIdentity = 0;\n    if (check) {\n        if (tolerance->z >= R5IdentityError(matrix)) {\n            isIdentity = 1;\n        }\n    }\n")
# KGRID
REPL = {}
for fn, fr in FL2.items():
    REPL["k_" + fn] = E + fr
