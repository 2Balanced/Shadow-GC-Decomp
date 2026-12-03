"""Wave 51 (agent M6): fn_80023B28 - seg's components as named locals for ss and the later dot
product, so that the cross product (a later block) reads seg again."""
SCORE = ["fn_80023B28"]
SS = "    float ss = seg->x * seg->x + seg->y * seg->y + seg->z * seg->z;\n"
L3 = "    float sx = seg->x;\n    float sy = seg->y;\n    float sz = seg->z;\n"
DOT = "        t = (seg->x * p->x + seg->y * p->y + seg->z * p->z) / ss;\n"
DOTL = "        t = (sx * p->x + sy * p->y + sz * p->z) / ss;\n"
O3 = "        float ox = seg->x * t;\n        float oy = seg->y * t;\n        float oz = seg->z * t;\n"
O3L = "        float ox = sx * t;\n        float oy = sy * t;\n        float oz = sz * t;\n"
SSL = "    float ss = sx * sx + sy * sy + sz * sz;\n"
SSZ = "    float ss = sz * sz + (sx * sx + sy * sy);\n"
REPL = {
  "loc_ss_dot": [(SS, L3 + SSL), (DOT, DOTL)],
  "loc_ss_dot_o": [(SS, L3 + SSL), (DOT, DOTL), (O3, O3L)],
  "loc_ss_only": [(SS, L3 + SSL)],
  "locz_ss_dot": [(SS, L3 + SSZ), (DOT, DOTL)],
  "locz_ss_dot_o": [(SS, L3 + SSZ), (DOT, DOTL), (O3, O3L)],
}
LS = "    Vec3f s = *seg;\n"
SSS = "    float ss = s.x * s.x + s.y * s.y + s.z * s.z;\n"
DOTS = "        t = (s.x * p->x + s.y * p->y + s.z * p->z) / ss;\n"
O3S = "        float ox = s.x * t;\n        float oy = s.y * t;\n        float oz = s.z * t;\n"
REPL.update({
  "copy_ss": [(SS, LS + SSS)],
  "copy_ss_dot_o": [(SS, LS + SSS), (DOT, DOTS), (O3, O3S)],
})
REPL["base"] = []
CI = "inline void CrossRw(RwV3d *out, const RwV3d *a, const RwV3d *b) {"
REPL.update({
  "cross_static": [(CI, "static void CrossRw(RwV3d *out, const RwV3d *a, const RwV3d *b) {")],
  "cross_extern": [(CI, "void CrossRw(RwV3d *out, const RwV3d *a, const RwV3d *b) {")],
  "cross_externC": [(CI, "extern \"C\" void CrossRw(RwV3d *out, const RwV3d *a, const RwV3d *b) {")],
})
