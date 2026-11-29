"""Wave 42: fn_80023B28 - the cross product read through seg cast to RenderWare's RwV3d (retail reloads
seg for it although the values loaded for ss stay live)."""
SCORE = ["fn_80023B28"]
C = """    float nx = seg->y * move->z - seg->z * move->y;
    float ny = seg->z * move->x - seg->x * move->z;
    float nz = seg->x * move->y - seg->y * move->x;
    n.x = nx;
    n.y = ny;
    n.z = nz;
    Vec3f *pn = &n; /* fake: keeps n in memory (see the top of the file) */
"""
S = "    const RwV3d *s = (const RwV3d *)seg;\n"
CROSS = """inline void CrossRw(RwV3d *out, const RwV3d *a, const RwV3d *b) {
    out->x = a->y * b->z - a->z * b->y;
    out->y = a->z * b->x - a->x * b->z;
    out->z = a->x * b->y - a->y * b->x;
}

"""
F = "extern \"C\" bool fn_80023B28(const Vec3f *p,"
REPL = {
  "cast_local": [(C, S + C.replace("seg->", "s->"))],
  "cast_inline": [(C, C.replace("seg->", "((const RwV3d *)seg)->"))],
  "cross_fn": [(F, CROSS + F), (C, "    CrossRw((RwV3d *)&n, (const RwV3d *)seg, move);\n    float nx = n.x;\n    float ny = n.y;\n    float nz = n.z;\n")],
  "cross_fn_nofloat": [(F, CROSS + F), (C, "    CrossRw((RwV3d *)&n, (const RwV3d *)seg, move);\n#define nx n.x\n#define ny n.y\n#define nz n.z\n")],
  "cast_local_nofake": [(C, S + C.replace("seg->", "s->").replace("    Vec3f *pn = &n; /* fake: keeps n in memory (see the top of the file) */\n", ""))],
}
SS = "    float ss = seg->x * seg->x + seg->y * seg->y + seg->z * seg->z;\n"
DOT = """inline float DotRw(const Vec3f *a, const Vec3f *b) {
    return a->x * b->x + a->y * b->y + a->z * b->z;
}

"""
CROSSV = """inline Vec3f CrossV(const Vec3f &a, const RwV3d &b) {
    Vec3f out;
    out.x = a.y * b.z - a.z * b.y;
    out.y = a.z * b.x - a.x * b.z;
    out.z = a.x * b.y - a.y * b.x;
    return out;
}

"""
REPL.update({
  "cross_dot": [(F, CROSS + DOT + F), (SS, "    float ss = DotRw(seg, seg);\n"), (C, "    CrossRw((RwV3d *)&n, (const RwV3d *)seg, move);\n    float nx = n.x;\n    float ny = n.y;\n    float nz = n.z;\n")],
  "crossv": [(F, CROSSV + F), (C, "    n = CrossV(*seg, *move);\n    float nx = n.x;\n    float ny = n.y;\n    float nz = n.z;\n")],
  "cross_vec": [(F, CROSS.replace("RwV3d *out, const RwV3d *a", "Vec3f *out, const Vec3f *a") + F), (C, "    CrossRw(&n, seg, move);\n    float nx = n.x;\n    float ny = n.y;\n    float nz = n.z;\n")],
})
CROSSF = """inline void CrossF(float *out, const float *a, const RwV3d *b) {
    out[0] = a[1] * b->z - a[2] * b->y;
    out[1] = a[2] * b->x - a[0] * b->z;
    out[2] = a[0] * b->y - a[1] * b->x;
}

"""
REPL.update({
  "cross_arr": [(F, CROSSF + F), (C, "    CrossF(&n.x, &seg->x, move);\n    float nx = n.x;\n    float ny = n.y;\n    float nz = n.z;\n")],
  "cross_fn_ss_sum": [(F, CROSS + F), (SS, "    float ss = seg->z * seg->z + (seg->x * seg->x + seg->y * seg->y);\n"), (C, "    CrossRw((RwV3d *)&n, (const RwV3d *)seg, move);\n    float nx = n.x;\n    float ny = n.y;\n    float nz = n.z;\n")],
  "cross_fn_move_first": [(F, CROSS.replace("inline void CrossRw(RwV3d *out, const RwV3d *a, const RwV3d *b) {", "inline void CrossRw(RwV3d *out, const RwV3d *a, const RwV3d *b) {\n    float bx = b->x;\n    float by = b->y;\n    float bz = b->z;").replace("b->z", "bz").replace("b->y", "by").replace("b->x", "bx").replace("float bx = bx", "float bx = b->x").replace("float by = by", "float by = b->y").replace("float bz = bz", "float bz = b->z") + F), (C, "    CrossRw((RwV3d *)&n, (const RwV3d *)seg, move);\n    float nx = n.x;\n    float ny = n.y;\n    float nz = n.z;\n")],
})
