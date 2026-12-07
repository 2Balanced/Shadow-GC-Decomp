"""Wave 55 (R3): fn_8047E990: an identity-error inline taking the matrix (shares loads with the
measures), named squares for retail's fused/unfused mix, and other spellings of the right axis."""
exec(open("probes/RenderWare_RwMatrix_W55R3d.py").read().split("REPL = {")[0])
NEWCALL = "        if (tolerance->z >= R5IdentityError(matrix)) {\n"
OLDIF = OLD + "        if (tolerance->z >= rightError + upError + atError + posError) {\n"
HEAD = "static inline f32 R5IdentityError(const RwMatrix *matrix) {\n"
UPAT = """    {
        f32 sqx = matrix->up.x * matrix->up.x;
        f32 sqz = matrix->up.z * matrix->up.z;

        upError = sqx + (matrix->up.y - 1.0f) * (matrix->up.y - 1.0f) + sqz;
    }
    {
        f32 sqx = matrix->at.x * matrix->at.x;
        f32 sqy = matrix->at.y * matrix->at.y;

        atError = sqx + sqy + (matrix->at.z - 1.0f) * (matrix->at.z - 1.0f);
    }
    posError = R5LengthSq(&matrix->pos);
    return rightError + upError + atError + posError;
}

"""
DECL = "    f32 rightError;\n    f32 upError;\n    f32 atError;\n    f32 posError;\n"
def rightblk(p):
    return """    {
        f32 sqy = %sy * %sy;
        f32 sqz = %sz * %sz;

        rightError = (%sx - 1.0f) * (%sx - 1.0f) + sqy + sqz;
    }
""" % ((p,) * 6)
V = {
 "direct": DECL + "\n" + rightblk("matrix->right."),
 "ptr": "    const RwV3d *right = &matrix->right;\n" + DECL + "\n" + rightblk("right->"),
 "copy": "    RwV3d right = matrix->right;\n" + DECL + "\n" + rightblk("right."),
 "cast": DECL + "\n" + rightblk("((const RwV3d *)matrix)->"),
 "nested": DECL + "\n    rightError = R5RightError(&matrix->right);\n",
}
REPL = {}
for n, b in V.items():
    REPL["e_" + n] = [(FN, INLV + HEAD + b + UPAT + FN), (OLDIF, NEWCALL)]
