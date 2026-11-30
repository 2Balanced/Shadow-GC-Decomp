"""Wave 43, round 6 of fn_80461658: the one-sided child through a temporary (retail loads either
child into r0 and copies it to the sector), and the registers of the camera, the world, the size
and the list offset."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
E0 = ("            } else if (left.i < 0) {\n                sector = plane->leftSubTree;\n"
      "            } else {\n                sector = plane->rightSubTree;\n            }\n")


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {
    "cur": [],
    "tern": v((E0, "            } else {\n                sector = left.i < 0 ? plane->leftSubTree : plane->rightSubTree;\n            }\n")),
    "tern2": v((E0, "            } else {\n                sector = left.i >= 0 ? plane->rightSubTree : plane->leftSubTree;\n            }\n")),
    "idx": v((E0, "            } else {\n                sector = (&plane->leftSubTree)[left.i >= 0];\n            }\n")),
    "tmp": v((E0, "            } else {\n                RpSector *next;\n\n                if (left.i < 0) {\n"
                  "                    next = plane->leftSubTree;\n                } else {\n"
                  "                    next = plane->rightSubTree;\n                }\n                sector = next;\n            }\n")),
}
