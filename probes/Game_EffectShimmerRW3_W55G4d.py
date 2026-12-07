"""Wave 55 (agent G4): EffectShimmerRW3::Draw, the depth value: retail divides far/z right after 1/z
(ahead of the screen conversions); ours schedules it last (schedtrace: it frees no successor)."""
SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
Z = "    float z = farPlane / position.z * ((position.z - nearPlane) * zScale) + nearZ;\n"
ZS = "    float zScale = (lbl_805F15B4->dOpenDevice.zBufferFar - nearZ) / (farPlane - nearPlane);\n"
SC = "    float scale = 1.0f / position.z;\n"
NZ = "    float nearZ = lbl_805F15B4->dOpenDevice.zBufferNear;\n"
SCR = "    float screen[2] = {scale * (position.x * (float)rect.w), scale * (position.y * (float)rect.h)};\n"


def z(expr):
    return [(Z, "    float z = %s;\n" % expr)]


REPL = {
    "base": [],
    "z_mulfirst": z("(position.z - nearPlane) * zScale * (farPlane / position.z) + nearZ"),
    "z_zsfirst": z("farPlane / position.z * (zScale * (position.z - nearPlane)) + nearZ"),
    "z_nearfirst": z("nearZ + farPlane / position.z * ((position.z - nearPlane) * zScale)"),
    "z_scalemul": z("farPlane * scale * ((position.z - nearPlane) * zScale) + nearZ"),
    "z_beforescale": [(SC, ""), (Z, Z + SC)],
    "z_local": [(Z, "    float depth = farPlane / position.z;\n"
                     "    float z = depth * ((position.z - nearPlane) * zScale) + nearZ;\n")],
    "z_local_first": [(ZS, ZS + "    float depth = farPlane / position.z;\n"),
                      (Z, "    float z = depth * ((position.z - nearPlane) * zScale) + nearZ;\n")],
    "z_local_top": [(NZ, "    float depth = farPlane / position.z;\n" + NZ),
                    (Z, "    float z = depth * ((position.z - nearPlane) * zScale) + nearZ;\n")],
    "z_after_screen": [(Z, ""), (SCR, SCR + Z)],
    "zs_inline": [(ZS, ""), (Z, "    float z = farPlane / position.z * ((position.z - nearPlane) * "
                                "((lbl_805F15B4->dOpenDevice.zBufferFar - nearZ) / (farPlane - nearPlane))) + nearZ;\n")],
    "scale_after_z_screen": [(SC, ""), (Z, Z + SC)],
}
