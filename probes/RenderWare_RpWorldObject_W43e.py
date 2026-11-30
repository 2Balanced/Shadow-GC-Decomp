"""Wave 43, round 5 of fn_80461658: retail reads the left distance's bits twice (no CSE across the
first test) and picks the one-sided child through r0."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
B0 = ("            f32 left = *(f32 *)((u8 *)&inf + plane->type) - plane->leftValue;\n"
      "            f32 right = plane->rightValue - *(f32 *)((u8 *)&sup + plane->type);\n"
      "            if (FLOATBITS(left) < 0 && FLOATBITS(right) < 0) {\n")
E0 = "            } else if (FLOATBITS(left) < 0) {\n"


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


U = ("            union { f32 f; s32 i; } left;\n            union { f32 f; s32 i; } right;\n\n"
     "            left.f = *(f32 *)((u8 *)&inf + plane->type) - plane->leftValue;\n"
     "            right.f = plane->rightValue - *(f32 *)((u8 *)&sup + plane->type);\n"
     "            if (left.i < 0 && right.i < 0) {\n")
A = ("            f32 dist[2];\n\n"
     "            dist[0] = *(f32 *)((u8 *)&inf + plane->type) - plane->leftValue;\n"
     "            dist[1] = plane->rightValue - *(f32 *)((u8 *)&sup + plane->type);\n"
     "            if (FLOATBITS(dist[0]) < 0 && FLOATBITS(dist[1]) < 0) {\n")
REPL = {
    "cur": [],
    "int2": v((E0, "            } else if (*(int *)&left < 0) {\n")),
    "int1": v((B0, B0.replace("if (FLOATBITS(left) < 0 &&", "if (*(int *)&left < 0 &&"))),
    "u32_2": v((E0, "            } else if ((*(u32 *)&left >> 31) != 0) {\n")),
    "union": v((B0, U), (E0, "            } else if (left.i < 0) {\n")),
    "array": v((B0, A), (E0, "            } else if (FLOATBITS(dist[0]) < 0) {\n")),
    "nested": v((B0, B0.replace("            if (FLOATBITS(left) < 0 && FLOATBITS(right) < 0) {\n",
                                "            if (FLOATBITS(left) < 0 && FLOATBITS(right) < 0) {\n")),
                ),
}
