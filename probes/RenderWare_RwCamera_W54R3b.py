"""Wave 54 (R3): fn_804842C8: the doubled up components as values of their own (autowant: retail
keeps upX/2upX, upY/2upY, upZ/2upZ in different registers)."""
SCORE = ["fn_804842C8"]
OLD = """    upX *= 2.0f;
    upY *= 2.0f;
    upZ *= 2.0f;
    temp.x = temp.x - upX;
    temp.y = temp.y - upY;
    temp.z = temp.z - upZ;
"""
D = "    f32 right2Y;\n"
REPL = {
 "inexpr": [(OLD, "    temp.x = temp.x - 2.0f * upX;\n    temp.y = temp.y - 2.0f * upY;\n    temp.z = temp.z - 2.0f * upZ;\n")],
 "inexpr_r": [(OLD, "    temp.x = temp.x - upX * 2.0f;\n    temp.y = temp.y - upY * 2.0f;\n    temp.z = temp.z - upZ * 2.0f;\n")],
}
for pos, decl in (("end", D + "    f32 up2X;\n    f32 up2Y;\n    f32 up2Z;\n"), ("top", "    f32 up2X;\n    f32 up2Y;\n    f32 up2Z;\n    RwV3d temp;\n")):
    new = "    up2X = 2.0f * upX;\n    up2Y = 2.0f * upY;\n    up2Z = 2.0f * upZ;\n    temp.x = temp.x - up2X;\n    temp.y = temp.y - up2Y;\n    temp.z = temp.z - up2Z;\n"
    old_d = D if pos == "end" else "    RwV3d temp;\n"
    REPL["var_" + pos] = [(OLD, new), (old_d, decl)]
