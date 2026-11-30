"""Wave 43, round 2 of fn_80461658: the plane distance's operand orders and the corner base (retail
multiplies corner by normal, keeps the corner base in r8 and the dead counter in r7)."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
D0 = ("                d = corners[planes[i].closestX].x * planes[i].normal.x +\n"
      "                    corners[planes[i].closestY].y * planes[i].normal.y +\n"
      "                    corners[planes[i].closestZ].z * planes[i].normal.z - planes[i].distance;\n")
D1 = ("                d = planes[i].normal.x * corners[planes[i].closestX].x +\n"
      "                    planes[i].normal.y * corners[planes[i].closestY].y +\n"
      "                    planes[i].normal.z * corners[planes[i].closestZ].z - planes[i].distance;\n")
C0 = "            const RwV3d *corners = (const RwV3d *)&((RpWorldSector *)sector)->boundingBox;\n"


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {
    "cur": [],
    "nc": v((D0, D1)),
    "nc_cnc": v((D0, D1), (C0, C0.replace("const RwV3d *corners", "RwV3d *corners").replace("(const RwV3d *)", "(RwV3d *)"))),
    "cnc": v((C0, C0.replace("const RwV3d *corners", "RwV3d *corners").replace("(const RwV3d *)", "(RwV3d *)"))),
    "i_first": v(("            const rpWorldObjFrustumPlane *plane = planes;\n            s32 outside;\n            s32 i;\n",
                  "            s32 i;\n            const rpWorldObjFrustumPlane *plane = planes;\n            s32 outside;\n")),
    "i_first_nc": v(("            const rpWorldObjFrustumPlane *plane = planes;\n            s32 outside;\n            s32 i;\n",
                     "            s32 i;\n            const rpWorldObjFrustumPlane *plane = planes;\n            s32 outside;\n"), (D0, D1)),
    "c_after": v((C0, ""), ("            s32 i;\n", "            s32 i;\n" + C0.replace("            const", "            const", 1))),
}
