"""Wave 54 (R3): fn_8047ECD4 whole-body shapes (RW-style vector statements)."""
import re
SCORE = ["fn_8047ECD4"]
src = open("src/RenderWare/RwMatrix.c", newline="").read()
a = src.index("RwMatrix *fn_8047ECD4(")
b = src.index("    switch (combineOp) {", a)
OLD = src[a:b].replace("\r\n", "\n")
HEAD = "RwMatrix *fn_8047ECD4(RwMatrix *matrix, const RwV3d *axis, f32 oneMinusCos, f32 sinA, s32 combineOp) {\n"
DECL = "\n    RwMatrix rotation;\n    RwMatrix result;\n    RwV3d leading;\n    RwV3d crossed;\n    RwV3d sine;\n"
def sub(t, d):
    for k, v in d.items():
        t = re.sub(r"\b%s\b" % k, v, t)
    return t
COMP_RW = """    leading.x = 1.0f - X * X;
    leading.y = 1.0f - Y * Y;
    leading.z = 1.0f - Z * Z;
    leading.x *= oneMinusCos;
    leading.y *= oneMinusCos;
    leading.z *= oneMinusCos;
    crossed.x = Y * Z;
    crossed.y = Z * X;
    crossed.z = X * Y;
    crossed.x *= oneMinusCos;
    crossed.y *= oneMinusCos;
    crossed.z *= oneMinusCos;
    sine.x = X * sinA;
    sine.y = Y * sinA;
    sine.z = Z * sinA;
"""
COMP_CUR = """    leading.x = X * X;
    leading.y = Y * Y;
    leading.z = Z * Z;
    leading.x = 1.0f - leading.x;
    leading.y = 1.0f - leading.y;
    leading.z = 1.0f - leading.z;
    crossed.x = Y * Z;
    crossed.y = Z * X;
    crossed.z = X * Y;
    leading.x *= oneMinusCos;
    leading.y *= oneMinusCos;
    leading.z *= oneMinusCos;
    crossed.x *= oneMinusCos;
    crossed.y *= oneMinusCos;
    crossed.z *= oneMinusCos;
    sine.x = X * sinA;
    sine.y = Y * sinA;
    sine.z = Z * sinA;
"""
ST_CUR = """    rotation.pos.x = 0.0f;
    rotation.pos.y = 0.0f;
    rotation.pos.z = 0.0f;
    rotation.flags = 3;
    rotation.right.x = 1.0f - leading.x;
    rotation.up.y = 1.0f - leading.y;
    rotation.at.z = 1.0f - leading.z;
    rotation.up.z = crossed.x + sine.x;
    rotation.right.z = crossed.y - sine.y;
    rotation.at.x = crossed.y + sine.y;
    rotation.at.y = crossed.x - sine.x;
    rotation.right.y = crossed.z + sine.z;
    rotation.up.x = crossed.z - sine.z;
"""
ST_RW = """    rotation.right.x = 1.0f - leading.x;
    rotation.right.y = crossed.z + sine.z;
    rotation.right.z = crossed.y - sine.y;
    rotation.up.x = crossed.z - sine.z;
    rotation.up.y = 1.0f - leading.y;
    rotation.up.z = crossed.x + sine.x;
    rotation.at.x = crossed.y + sine.y;
    rotation.at.y = crossed.x - sine.x;
    rotation.at.z = 1.0f - leading.z;
    rotation.pos.x = 0.0f;
    rotation.pos.y = 0.0f;
    rotation.pos.z = 0.0f;
    rotation.flags = 3;
"""
ST_POS1 = ST_RW.split("    rotation.pos.x")[0]
ST_POS1 = "    rotation.pos.x = 0.0f;\n    rotation.pos.y = 0.0f;\n    rotation.pos.z = 0.0f;\n    rotation.flags = 3;\n" + ST_POS1
LOC = "    f32 x = axis->x;\n    f32 y = axis->y;\n    f32 z = axis->z;\n\n"
AX = {"X": "axis->x", "Y": "axis->y", "Z": "axis->z"}
LX = {"X": "x", "Y": "y", "Z": "z"}
REPL = {}
for cn, comp in (("rw", COMP_RW), ("cur", COMP_CUR)):
    for sn, st in (("cur", ST_CUR), ("rw", ST_RW), ("pos1", ST_POS1)):
        REPL["loc_%s_%s" % (cn, sn)] = [(OLD, HEAD + DECL + LOC + sub(comp, LX) + st)]
        REPL["ax_%s_%s" % (cn, sn)] = [(OLD, HEAD + DECL + "\n" + sub(comp, AX) + st)]
