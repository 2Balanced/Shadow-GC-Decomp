"""Wave 42, RenderWare/RpHAnim.c: fn_80445CF4 (key frame apply), the quaternion's locals."""
import itertools
SCORE = ["fn_80445CF4"]
NL = chr(10)
I = "    "
D = {"x": "float x = frame->imag.x;", "y": "float y = frame->imag.y;", "z": "float z = frame->imag.z;", "w": "float w = frame->real;"}
CUR = "".join(I + D[c] + NL for c in "xyzw")
REPL = {"base": []}
for p in itertools.permutations("xyzw"):
    o = "".join(p)
    if o != "xyzw":
        REPL[o] = [(CUR, "".join(I + D[c] + NL for c in o))]

