"""Wave 55 (agent G4): EffectShimmerRW3::Draw, the depth/screen set-up block: retail divides
zScale, then 1/z, then far/z, keeps 1/z and the scale in one register (f26) and the size in the
register of its rect.h load (no copy). Factors: zScale/recipZ order, z before/after screen, one
variable for 1/z and the scale, the size's form."""
import itertools

SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
OLD = """    float nearZ = lbl_805F15B4->dOpenDevice.zBufferNear;
    float zScale = (lbl_805F15B4->dOpenDevice.zBufferFar - nearZ) / (farPlane - nearPlane);
    float recipZ = 1.0f / position.z;
    float screen[2] = {recipZ * (position.x * (float)rect.w), recipZ * (position.y * (float)rect.h)};
    float z = farPlane / position.z * ((position.z - nearPlane) * zScale) + nearZ;
    int size = rect.h;
    if (rect.w > size) {
        size = rect.w;
    }
    float scale = recipZ * (float)size;
"""
NEARZ = "    float nearZ = lbl_805F15B4->dOpenDevice.zBufferNear;\n"
ZSCALE = "    float zScale = (lbl_805F15B4->dOpenDevice.zBufferFar - nearZ) / (farPlane - nearPlane);\n"
SIZE_IF = "    if (rect.w > size) {\n        size = rect.w;\n    }\n"


def block(rz_first, z_first, one_var, size_form):
    r = "scale" if one_var else "recipZ"
    recip = "    float %s = 1.0f / position.z;\n" % r
    screen = ("    float screen[2] = {%s * (position.x * (float)rect.w), %s * (position.y * (float)rect.h)};\n"
              % (r, r))
    z = "    float z = farPlane / position.z * ((position.z - nearPlane) * zScale) + nearZ;\n"
    s = NEARZ + (recip + ZSCALE if rz_first else ZSCALE + recip)
    s += (z + screen) if z_first else (screen + z)
    if size_form == 0:
        s += "    int size = rect.h;\n" + SIZE_IF
    elif size_form == 1:
        s += SIZE_IF
    else:
        s += "    int size = rect.w > rect.h ? rect.w : rect.h;\n"
    s += ("    scale *= (float)size;\n" if one_var else "    float scale = recipZ * (float)size;\n")
    return s


SW = "    float screenHeight = rect.h;\n"
REPL = {"base": []}
for rz, zf, ov, sf in itertools.product((0, 1), (0, 1), (0, 1), (0, 1, 2)):
    name = "rz%d_zf%d_ov%d_sf%d" % (rz, zf, ov, sf)
    rep = [(OLD, block(rz, zf, ov, sf))]
    if sf == 1:
        rep.append((SW, SW + "    int size = rect.h;\n"))
    REPL[name] = rep
