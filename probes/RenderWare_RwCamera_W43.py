# Wave 43: the camera frustums (fn_804842C8, fn_80484C10): the vector helpers (dot product,
# normalisation) as inline functions instead of macros.
SCORE = ["fn_804842C8", "fn_80484C10"]
BS = chr(92)
DOT_OLD = "#define V3DDOT(a, b) ((a).x * (b).x + (a).y * (b).y + (a).z * (b).z)"
DOT_NEW = """static inline f32 R6Dot(const RwV3d *a, const RwV3d *b) {
    return a->x * b->x + a->y * b->y + a->z * b->z;
}
#define V3DDOT(a, b) R6Dot(&(a), &(b))"""
NRM_A = "#define V3DNORMALIZE(v)"
import os
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwCamera.c"), encoding="utf-8").read()
_a = _src.index(NRM_A)
_b = _src.index("} while (0)\n", _a) + len("} while (0)\n")
NRM_OLD = _src[_a:_b]
NRM_NEW = """static inline void R6Normalize(RwV3d *v) {
    f32 recip = fn_80482394(v->x * v->x + v->y * v->y + v->z * v->z);

    v->x *= recip;
    v->y *= recip;
    v->z *= recip;
}
#define V3DNORMALIZE(v) R6Normalize(&(v))
"""
NRM_NEW2 = """static inline void R6Normalize(RwV3d *v) {
    f32 recip = fn_80482394(R6Dot(v, v));

    v->x *= recip;
    v->y *= recip;
    v->z *= recip;
}
#define V3DNORMALIZE(v) R6Normalize(&(v))
"""
REPL = {
    "dot": [(DOT_OLD, DOT_NEW)],
    "nrm": [(NRM_OLD, NRM_NEW)],
    "both": [(DOT_OLD, DOT_NEW), (NRM_OLD, NRM_NEW)],
    "both2": [(DOT_OLD, DOT_NEW), (NRM_OLD, NRM_NEW2)],
}
