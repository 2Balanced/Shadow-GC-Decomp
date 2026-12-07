"""Wave 55 (R3): fn_8047E990: retail's `li r5,0; mr r0,r5` (a copied zero) from inline shapes."""
SCORE = ["fn_8047E990"]
FN = "RwMatrix *fn_8047E990(RwMatrix *matrix, const RwV3d *tolerance) {\n"
BLK = """    isIdentity = 0;
    check = isNormal && isOrthogonal;
    if (check) {
        f32 rightError;
        f32 upError;
        f32 atError;
        f32 posError;

        if (tolerance->z >= R5IdentityError(matrix)) {
            isIdentity = 1;
        }
    }
"""
BOTH = "static inline RwBool R5Both(RwBool a, RwBool b) {\n    return a && b;\n}\n\n"
ISID = """static inline RwBool R5IsIdentity(const RwMatrix *matrix, const RwV3d *tolerance, RwBool check) {
    RwBool isIdentity = 0;

    if (check) {
        if (tolerance->z >= R5IdentityError(matrix)) {
            isIdentity = 1;
        }
    }
    return isIdentity;
}

"""
ISID2 = """static inline RwBool R5IsIdentity(const RwMatrix *matrix, const RwV3d *tolerance, RwBool isNormal, RwBool isOrthogonal) {
    RwBool isIdentity = 0;

    if (isNormal && isOrthogonal) {
        if (tolerance->z >= R5IdentityError(matrix)) {
            isIdentity = 1;
        }
    }
    return isIdentity;
}

"""
ISID3 = """static inline RwBool R5IsIdentity(const RwMatrix *matrix, const RwV3d *tolerance, RwBool isNormal, RwBool isOrthogonal) {
    RwBool isIdentity = 0;
    RwBool check = isNormal && isOrthogonal;

    if (check) {
        if (tolerance->z >= R5IdentityError(matrix)) {
            isIdentity = 1;
        }
    }
    return isIdentity;
}

"""
ISID4 = """static inline RwBool R5IsIdentity(const RwMatrix *matrix, const RwV3d *tolerance, RwBool isIdentity, RwBool check) {
    if (check) {
        if (tolerance->z >= R5IdentityError(matrix)) {
            isIdentity = 1;
        }
    }
    return isIdentity;
}

"""
REPL = {
 "s1": [(FN, BOTH + FN), ("    check = isNormal && isOrthogonal;\n", "    check = R5Both(isNormal, isOrthogonal);\n")],
 "s2": [(FN, ISID + FN), (BLK, "    isIdentity = R5IsIdentity(matrix, tolerance, isNormal && isOrthogonal);\n")],
 "s3": [(FN, ISID2 + FN), (BLK, "    isIdentity = R5IsIdentity(matrix, tolerance, isNormal, isOrthogonal);\n")],
 "s4": [(FN, ISID3 + FN), (BLK, "    isIdentity = R5IsIdentity(matrix, tolerance, isNormal, isOrthogonal);\n")],
 "s5": [(FN, ISID4 + FN), (BLK, "    isIdentity = R5IsIdentity(matrix, tolerance, 0, isNormal && isOrthogonal);\n")],
 "s6": [(FN, ISID4 + FN), (BLK, "    isIdentity = 0;\n    isIdentity = R5IsIdentity(matrix, tolerance, isIdentity, isNormal && isOrthogonal);\n")],
}
