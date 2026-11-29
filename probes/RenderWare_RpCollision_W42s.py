"""Wave 42, RenderWare/RpCollision.c: fn_80441188 (line query), the sector descent's floats."""
import itertools
SCORE = ["fn_80441188"]
NL = chr(10)
I = "            "
L = {
 "d": "float delta = *(float *)((u8 *)&sectors.line.delta + plane->type);",
 "s": "float start = *(float *)((u8 *)&sectors.line.start + plane->type);",
 "e": "float epsilon = *(float *)((u8 *)&sectors.line.epsilon + plane->type);",
 "1": "float p1 = sectors.top->t1 * delta + start;",
 "0": "float p0 = sectors.top->t0 * delta + start;",
 "r": "float right = plane->rightValue - epsilon;",
 "l": "float left = plane->leftValue + epsilon;",
}
CUR = "".join(I + L[c] + NL for c in "dse10rl")
REPL = {"base": []}
orders = ["sde10rl", "sd1e0rl", "sd1erl0", "sd1elr0", "ds1erl0", "sde1rl0", "sd10erl", "esd10rl", "sd1e0lr", "sde1r0l", "sd1er0l"]
for o in orders:
    REPL[o] = [(CUR, "".join(I + L[c] + NL for c in o))]
# declarations first, assignments in order
DECL = I + "float delta, start, epsilon, p1, p0, right, left;" + NL
def asg(o, decl):
    return [(CUR, decl + "".join(I + L[c].replace("float ", "") + NL for c in o))]
for o in ["dse10rl", "sd1erl0", "sde1rl0"]:
    REPL["D_" + o] = asg(o, DECL)
    REPL["D2_" + o] = asg(o, I + "float start, delta, p1, epsilon, right, left, p0;" + NL)
