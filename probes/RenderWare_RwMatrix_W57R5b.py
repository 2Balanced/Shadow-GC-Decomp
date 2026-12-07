"""Wave 57 (R5): fn_8047E990: measure-helper shapes x identity-block orders (schedule now retail's in RUA+pos-xyz)."""
SCORE = ["fn_8047E750", "fn_8047E7A8", "fn_8047E990"]
src = open("src/RenderWare/RwMatrix.c", encoding="utf-8").read().replace("\r\n", "\n")
a = src.index("static inline f32 R5IdentityError")
b = src.index("\n}\n", a) + 3
OLD = src[a:b]
HEAD = OLD[:OLD.index("    x = matrix->up.x;")]
UP = OLD[OLD.index("    x = matrix->up.x;"):OLD.index("    x = matrix->at.x;")]
AT = OLD[OLD.index("    x = matrix->at.x;"):OLD.index("    x = right->x;")]
RI = OLD[OLD.index("    x = right->x;"):OLD.index("    {\n        f32 sqx = matrix->pos.x")]
POS = OLD[OLD.index("    {\n        f32 sqx = matrix->pos.x"):OLD.index("    return")]
RET = OLD[OLD.index("    return"):]
PXYZ = "    x = matrix->pos.x;\n    y = matrix->pos.y;\n    z = matrix->pos.z;\n"
P1 = PXYZ + "    posError = x * x + y * y + z * z;\n"
P2 = PXYZ + "    {\n        f32 sqx = x * x;\n        f32 sqy = y * y;\n        f32 sqz = z * z;\n\n        posError = sqx + sqy + sqz;\n    }\n"
DOT = """static inline f32 R5Dot(const RwV3d *a, const RwV3d *b) {
    return a->x * b->x + a->y * b->y + a->z * b->z;
}
"""
LSQ = """static inline f32 R5LengthSq(const RwV3d *v) {
    RwV3d sq;

    sq.x = v->x * v->x;
    sq.y = v->y * v->y;
    sq.z = v->z * v->z;
    return sq.x + sq.y + sq.z;
}
"""
MEAS = {
 "m0": [],
 "mL": [(LSQ, "#define R5LengthSq(v) ((v)->x * (v)->x + (v)->y * (v)->y + (v)->z * (v)->z)\n")],
 "mP": [(LSQ, "static inline f32 R5LengthSq(const RwV3d *v) {\n    return v->x * v->x + v->y * v->y + v->z * v->z;\n}\n")],
 "mD": [(DOT, "#define R5Dot(a, b) ((a)->x * (b)->x + (a)->y * (b)->y + (a)->z * (b)->z)\n")],
 "mDL": [(DOT, "#define R5Dot(a, b) ((a)->x * (b)->x + (a)->y * (b)->y + (a)->z * (b)->z)\n"),
         (LSQ, "#define R5LengthSq(v) ((v)->x * (v)->x + (v)->y * (v)->y + (v)->z * (v)->z)\n")],
}
IDS = {
 "base": OLD,
 "RUAp2": HEAD + RI + UP + AT + P2 + RET,
 "RUAp1": HEAD + RI + UP + AT + P1 + RET,
}
REPL = {}
for mn, mr in MEAS.items():
    for idn, body in IDS.items():
        REPL[mn + "_" + idn] = [(OLD, body)] + mr
