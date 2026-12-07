"""Wave 55 (R3): fn_8047E990: identity inline taking the matrix; right through a vector pointer
(reloaded, as retail), up/at components in locals (loads shared, squares not), named squares."""
exec(open("probes/RenderWare_RwMatrix_W55R3e.py").read().split("V = {")[0])
UPL = """    x = matrix->up.x;
    y = matrix->up.y;
    z = matrix->up.z;
    {
        f32 sqx = x * x;
        f32 sqz = z * z;

        upError = sqx + (y - 1.0f) * (y - 1.0f) + sqz;
    }
"""
ATL = """    x = matrix->at.x;
    y = matrix->at.y;
    z = matrix->at.z;
    {
        f32 sqx = x * x;
        f32 sqy = y * y;

        atError = sqx + sqy + (z - 1.0f) * (z - 1.0f);
    }
"""
UPX = """    x = matrix->up.x;
    y = matrix->up.y;
    z = matrix->up.z;
    upError = x * x + (y - 1.0f) * (y - 1.0f);
    upError = z * z + upError;
"""
ATX = """    x = matrix->at.x;
    y = matrix->at.y;
    z = matrix->at.z;
    atError = x * x + y * y;
    atError = (z - 1.0f) * (z - 1.0f) + atError;
"""
TAIL = "    posError = R5LengthSq(&matrix->pos);\n    return rightError + upError + atError + posError;\n}\n\n"
PTR = "    const RwV3d *right = &matrix->right;\n"
XYZ = "    f32 x;\n    f32 y;\n    f32 z;\n"
REPL = {}
for n, body in {
    "f1": PTR + XYZ + DECL + "\n" + rightblk("right->") + UPL + ATL + TAIL,
    "f2": PTR + XYZ + DECL + "\n" + rightblk("right->") + UPX + ATX + TAIL,
    "f3": XYZ + PTR + DECL + "\n" + rightblk("right->") + UPL + ATL + TAIL,
    "f4": PTR + DECL + XYZ + "\n" + rightblk("right->") + UPL + ATL + TAIL,
}.items():
    REPL[n] = [(FN, INLV + HEAD + body + FN), (OLDIF, NEWCALL)]
