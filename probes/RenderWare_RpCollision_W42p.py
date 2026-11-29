"""Wave 42, RenderWare/RpCollision.c: fn_80442210 (sphere query), the plane distance."""
SCORE = ["fn_80442210"]
NL = chr(10)
I = "                            "
CUR = (I + "distance = (sphere->center.x - v0->x) * triangle.normal.x +" + NL +
       I + "           (sphere->center.y - v0->y) * triangle.normal.y +" + NL +
       I + "           (sphere->center.z - v0->z) * triangle.normal.z;" + NL)
DECL = I + "float scale;" + NL
DD = I + "float scale;" + NL + I + "R1V3d delta;" + NL
SUB = (I + "delta.x = sphere->center.x - v0->x;" + NL + I + "delta.y = sphere->center.y - v0->y;" + NL +
       I + "delta.z = sphere->center.z - v0->z;" + NL)
REPL = {
    "base": [],
    "delta_dn": [(DECL, DD), (CUR, SUB + I + "distance = delta.x * triangle.normal.x + delta.y * triangle.normal.y + delta.z * triangle.normal.z;" + NL)],
    "delta_nd": [(DECL, DD), (CUR, SUB + I + "distance = triangle.normal.x * delta.x + triangle.normal.y * delta.y + triangle.normal.z * delta.z;" + NL)],
    "nd": [(CUR, I + "distance = triangle.normal.x * (sphere->center.x - v0->x) + triangle.normal.y * (sphere->center.y - v0->y) + triangle.normal.z * (sphere->center.z - v0->z);" + NL)],
    "delta_a": [(DECL, I + "R1V3d delta;" + NL + DECL), (CUR, SUB + I + "distance = delta.x * triangle.normal.x + delta.y * triangle.normal.y + delta.z * triangle.normal.z;" + NL)],
}
