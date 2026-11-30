"""Wave 43, round 3 of fn_80461658: the sector store with a post-increment (retail starts the list
offset at count = 0), the unused plane cursor, and the dot product through a corner vector."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
ST0 = "                ext->frustumSectors[count] = (RpWorldSector *)sector;\n                count++;\n"
ST1 = "                ext->frustumSectors[count++] = (RpWorldSector *)sector;\n"
PL0 = "            const rpWorldObjFrustumPlane *plane = planes;\n"
D0 = ("                f32 d;\n"
      "                d = corners[planes[i].closestX].x * planes[i].normal.x +\n"
      "                    corners[planes[i].closestY].y * planes[i].normal.y +\n"
      "                    corners[planes[i].closestZ].z * planes[i].normal.z - planes[i].distance;\n")
D1 = ("                f32 d;\n                RwV3d corner;\n\n"
      "                corner.x = corners[planes[i].closestX].x;\n"
      "                corner.y = corners[planes[i].closestY].y;\n"
      "                corner.z = corners[planes[i].closestZ].z;\n"
      "                d = corner.x * planes[i].normal.x + corner.y * planes[i].normal.y +\n"
      "                    corner.z * planes[i].normal.z - planes[i].distance;\n")
D2 = ("                f32 d;\n                const rpWorldObjFrustumPlane *p = &planes[i];\n\n"
      "                d = corners[p->closestX].x * p->normal.x + corners[p->closestY].y * p->normal.y +\n"
      "                    corners[p->closestZ].z * p->normal.z - p->distance;\n")


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {
    "cur": [],
    "post": v((ST0, ST1)),
    "noplane": v((PL0, "")),
    "post_noplane": v((ST0, ST1), (PL0, "")),
    "corner": v((D0, D1)),
    "corner_post_np": v((ST0, ST1), (PL0, ""), (D0, D1)),
    "pptr": v((D0, D2)),
    "pptr_post_np": v((ST0, ST1), (PL0, ""), (D0, D2)),
}
