"""Wave 55 (R3): fn_8047E990's head through R5LengthSq's own shape (fn_8047E7A8 must stay)."""
SCORE = ["fn_8047E990", "fn_8047E7A8"]
OLD = """static inline f32 R5LengthSq(const RwV3d *v) {
    RwV3d sq;

    sq.x = v->x * v->x;
    sq.y = v->y * v->y;
    sq.z = v->z * v->z;
    return sq.x + sq.y + sq.z;
}
"""
H = "static inline f32 R5LengthSq(const RwV3d *v) {\n"
REPL = {
 "l1": [(OLD, H + "    RwV3d sq;\n    f32 len;\n\n    sq.x = v->x * v->x;\n    sq.y = v->y * v->y;\n    sq.z = v->z * v->z;\n    len = sq.x + sq.y + sq.z;\n    return len;\n}\n")],
 "l2": [(OLD, H + "    f32 x2 = v->x * v->x;\n    f32 y2 = v->y * v->y;\n    f32 z2 = v->z * v->z;\n\n    return x2 + y2 + z2;\n}\n")],
 "l3": [(OLD, H + "    f32 z2 = v->z * v->z;\n    f32 y2 = v->y * v->y;\n    f32 x2 = v->x * v->x;\n\n    return x2 + y2 + z2;\n}\n")],
 "l4": [(OLD, H + "    RwV3d sq;\n\n    sq.z = v->z * v->z;\n    sq.x = v->x * v->x;\n    sq.y = v->y * v->y;\n    return sq.x + sq.y + sq.z;\n}\n")],
 "l5": [(OLD, H + "    RwV3d sq;\n    f32 len;\n\n    sq.x = v->x * v->x;\n    sq.y = v->y * v->y;\n    len = sq.x + sq.y;\n    sq.z = v->z * v->z;\n    return len + sq.z;\n}\n")],
 "l6": [(OLD, H + "    RwV3d sq;\n    f32 len;\n\n    sq.x = v->x * v->x;\n    sq.y = v->y * v->y;\n    sq.z = v->z * v->z;\n    len = sq.x + sq.y;\n    len += sq.z;\n    return len;\n}\n")],
 "l7": [(OLD, H + "    f32 sx;\n    f32 sy;\n    f32 sz;\n\n    sx = v->x * v->x;\n    sy = v->y * v->y;\n    sz = v->z * v->z;\n    return sx + sy + sz;\n}\n")],
 "l8": [(OLD, H + "    RwV3d sq;\n    f32 x = v->x;\n    f32 y = v->y;\n    f32 z = v->z;\n\n    sq.x = x * x;\n    sq.y = y * y;\n    sq.z = z * z;\n    return sq.x + sq.y + sq.z;\n}\n")],
}
