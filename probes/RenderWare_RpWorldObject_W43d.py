"""Wave 43, round 4 of fn_80461658: the one-sided child as a conditional expression (retail reloads
the left distance's bits and picks the child through r0), the list offset and the camera's
register (retail: the size in r31, the world in r24, the offset in r23, the camera with the
sector in r30)."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
E0 = ("            } else if (FLOATBITS(left) < 0) {\n                sector = plane->leftSubTree;\n"
      "            } else {\n                sector = plane->rightSubTree;\n            }\n")
E1 = ("            } else {\n                sector = FLOATBITS(left) < 0 ? plane->leftSubTree : plane->rightSubTree;\n"
      "            }\n")
E2 = ("            } else if (FLOATBITS(left) < 0) {\n                RpSector *child = plane->leftSubTree;\n\n"
      "                sector = child;\n            } else {\n                RpSector *child = plane->rightSubTree;\n\n"
      "                sector = child;\n            }\n")
ST0 = "                ext->frustumSectors[count] = (RpWorldSector *)sector;\n                count++;\n"
OFF = "                *(RpWorldSector **)((u8 *)ext->frustumSectors + offset) = (RpWorldSector *)sector;\n                offset += sizeof(RpWorldSector *);\n                count++;\n"


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {"cur": [], "tern": v((E0, E1)), "child": v((E0, E2))}
for pos, anchor in [("top", "    RpSector *stack[64];\n"), ("aS", "    RpSector *sector;\n"),
                    ("aC", "    s32 count;\n"), ("aL", "    RwMatrix *ltm;\n")]:
    for init in ["decl", "count"]:
        d = "    s32 offset;\n" if init == "count" else "    s32 offset = 0;\n"
        pairs = [(E0, E1), (ST0, OFF), (anchor, anchor + d) if pos != "top" else (anchor, d + anchor)]
        if init == "count":
            pairs.append(("    count = 0;\n", "    count = 0;\n    offset = 0;\n"))
        REPL["off_%s_%s" % (pos, init)] = v(*pairs)
