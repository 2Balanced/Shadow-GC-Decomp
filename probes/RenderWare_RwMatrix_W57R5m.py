"""Wave 57 (R5): the measures' helper shapes: rows of fn_8047E750/fn_8047E7A8/fn_8047E990 and @N names."""
SCORE = ["fn_8047E750", "fn_8047E7A8", "fn_8047E990"]
src = open("src/RenderWare/RwMatrix.c", encoding="utf-8").read().replace("\r\n", "\n")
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
REPL = {}
REPL["base"] = [(DOT, DOT)]
REPL["dotmacro"] = [(DOT, "#define R5Dot(a, b) ((a)->x * (b)->x + (a)->y * (b)->y + (a)->z * (b)->z)\n")]
REPL["lsqmacro"] = [(LSQ, "#define R5LengthSq(v) ((v)->x * (v)->x + (v)->y * (v)->y + (v)->z * (v)->z)\n")]
REPL["lsqplain"] = [(LSQ, "static inline f32 R5LengthSq(const RwV3d *v) {\n    return v->x * v->x + v->y * v->y + v->z * v->z;\n}\n")]
REPL["lsqf"] = [(LSQ, "static inline f32 R5LengthSq(const RwV3d *v) {\n    f32 x2 = v->x * v->x;\n    f32 y2 = v->y * v->y;\n    f32 z2 = v->z * v->z;\n\n    return x2 + y2 + z2;\n}\n")]
