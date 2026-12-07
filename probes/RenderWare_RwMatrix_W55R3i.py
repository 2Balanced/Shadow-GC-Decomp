"""Wave 55 (R3): fn_8047E990 on the identity inline (W55R3h R1L): the && value's zero as a copy
of the identity flag's (retail li r5,0 / mr r0,r5)."""
SCORE = ["fn_8047E990"]
A = "    isIdentity = 0;\n    check = isNormal && isOrthogonal;\n    if (check) {\n"
REPL = {
 "c1": [(A, "    isIdentity = 0;\n    check = isIdentity;\n    if (isNormal && isOrthogonal) {\n        check = 1;\n    }\n    if (check) {\n")],
 "c2": [(A, "    check = isIdentity = 0;\n    if (isNormal && isOrthogonal) {\n        check = 1;\n    }\n    if (check) {\n")],
 "c3": [(A, "    isIdentity = check = 0;\n    if (isNormal && isOrthogonal) {\n        check = 1;\n    }\n    if (check) {\n")],
 "c4": [(A, "    isIdentity = 0;\n    check = isNormal && isOrthogonal ? 1 : isIdentity;\n    if (check) {\n")],
 "c5": [(A, "    isIdentity = 0;\n    check = isIdentity;\n    if (isNormal) {\n        if (isOrthogonal) {\n            check = 1;\n        }\n    }\n    if (check) {\n")],
 "c6": [(A, "    check = 0;\n    isIdentity = check;\n    if (isNormal && isOrthogonal) {\n        check = 1;\n    }\n    if (check) {\n")],
}
