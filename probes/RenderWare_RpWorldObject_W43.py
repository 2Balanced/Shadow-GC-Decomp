"""Wave 43: fn_80461658's plane test as a loop over the six planes (GC/2.7 unrolls it twice; retail
keeps a dead counter beside the CTR), and the sector list store."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
_l0 = FN.index("            for (i = 0; i < 3; i++) {\n")
_l1 = FN.index("                plane += 2;\n            }\n", _l0) + len("                plane += 2;\n            }\n")
LOOP = FN[_l0:_l1]

ONE = ("                f32 d;\n"
       "                d = corners[plane->closestX].x * plane->normal.x +\n"
       "                    corners[plane->closestY].y * plane->normal.y +\n"
       "                    corners[plane->closestZ].z * plane->normal.z - plane->distance;\n"
       "                outside = (u32)(-FLOATBITS(d) & ~FLOATBITS(d)) >> 31;\n")
ONEI = ONE.replace("plane->", "planes[i].")


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {
    "cur": [],
    "six_ptr": v((LOOP, "            for (i = 0; i < 6; i++) {\n" + ONE +
                  "                if (outside) {\n                    break;\n                }\n                plane++;\n            }\n")),
    "six_idx": v((LOOP, "            for (i = 0; i < 6; i++) {\n" + ONEI +
                  "                if (outside) {\n                    break;\n                }\n            }\n")),
    "six_ptr_inc": v((LOOP, "            for (i = 0; i < 6; i++, plane++) {\n" + ONE +
                      "                if (outside) {\n                    break;\n                }\n            }\n")),
    "six_while": v((LOOP, "            i = 0;\n            do {\n" + ONE + "                plane++;\n                i++;\n"
                    "            } while (!outside && i < 6);\n")),
    "six_cond": v((LOOP, "            outside = 0;\n            for (i = 0; i < 6 && !outside; i++) {\n" + ONE +
                   "                plane++;\n            }\n")),
}
