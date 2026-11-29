"""Wave 42, RenderWare/RpPTank.c: fn_804480C8 (create), the defaults' declaration order."""
import itertools
SCORE = ["fn_804480C8"]
NL = chr(10)
I = "        "
D = {"u": "R1V2d uvs[4] = {{0.0f, 0.0f}, {0.0f, 1.0f}, {1.0f, 1.0f}, {1.0f, 0.0f}};",
     "p": "R1V2d pivot = {0.0f, 0.0f};", "s": "R1V2d size = {1.0f, 1.0f};", "c": "R1RGBA colour = {0, 0, 0, 255};"}
CUR = "".join(I + D[c] + NL for c in "upsc")
REPL = {"base": []}
for p in itertools.permutations("upsc"):
    o = "".join(p)
    if o != "upsc":
        REPL[o] = [(CUR, "".join(I + D[c] + NL for c in o))]
