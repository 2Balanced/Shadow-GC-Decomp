"""Wave 57 (R5): @N calibration of fn_804842C8 (which parts consume the names before its 2.0f)."""
SCORE = ["fn_804842C8"]
s = open("src/RenderWare/RwCamera.c", encoding="utf-8").read()
f0 = s.index("void fn_804842C8(")
p0 = s.index("    camera->frustumPlanes[0].plane.normal = ltm->at;\n", f0)
p1 = s.index("\n}\n", p0)
l0 = s.index("    for (i = 0; i < 4; i++) {\n", f0)
l1 = s.index("    camera->frustumPlanes[0]", l0)
REPL = {
 "cal_noplanes": [(s[p0:p1], "")],
 "cal_noloop": [(s[l0:l1], "")],
 "cal_planes2": [(s[p0:p1], s[p0:s.index("    temp.x = corners[1].x - corners[5].x;", p0)])],
}
