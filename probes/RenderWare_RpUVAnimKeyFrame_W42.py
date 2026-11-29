"""Wave 42, RenderWare/RpUVAnimKeyFrame: fn_8045345C, declaration orders of the locals (all
declared at the top, assigned in retail's order)."""
import itertools
SYMBOLS = {"fn_8045345C": "void fn_8045345C(float *out, float *from)\n{"}
ASSIGN = """    determinant = from[2] * from[5] - from[3] * from[4];
    if (determinant != 0.0f) {
        inverse = 1.0f / determinant;
        upperRight = -from[3] * inverse;
        lowerLeft = -from[4] * inverse;
        lowerRight = from[5] * inverse;
        m10 = out[4];
        m11 = out[5];
        m00 = out[2];
        m01 = out[3];
        out[2] = lowerRight * m00 + upperRight * m10;
        out[3] = lowerRight * m01 + upperRight * m11;
        out[4] = lowerLeft * m00 + lowerLeft * m10;
        out[5] = lowerLeft * m01 + lowerLeft * m11;
    }
    out[6] = out[6] - from[6];
    out[7] = out[7] - from[7];
"""
BASE = ["upperRight", "inverse", "m10", "m00", "determinant", "m01", "m11", "lowerRight", "lowerLeft"]
orders = set()
orders.add(tuple(BASE))
orders.add(tuple(reversed(BASE)))
for i in range(len(BASE) - 1):
    o = list(BASE); o[i], o[i + 1] = o[i + 1], o[i]; orders.add(tuple(o))
    o = list(reversed(BASE)); o[i], o[i + 1] = o[i + 1], o[i]; orders.add(tuple(o))
for pos in range(len(BASE)):
    o = [x for x in BASE if x != "determinant"]; o.insert(pos, "determinant"); orders.add(tuple(o))
    o = [x for x in reversed(BASE) if x != "determinant"]; o.insert(pos, "determinant"); orders.add(tuple(o))
BODIES = {"fn_8045345C": {}}
for n, o in enumerate(sorted(orders)):
    BODIES["fn_8045345C"]["o%d_%s" % (n, "-".join(x[:3] for x in o))] = "".join("    float %s;\n" % x for x in o) + "\n" + ASSIGN

# hill climbing: every single move of one declaration, from the seed in $SEED (or o24's order)
import os
seed = os.environ.get("SEED", "upperRight,inverse,m10,m00,determinant,m11,m01,lowerRight,lowerLeft").split(",")
moves = set()
for i in range(len(seed)):
    for j in range(len(seed)):
        if i == j:
            continue
        o = list(seed); x = o.pop(i); o.insert(j, x); moves.add(tuple(o))
BODIES = {"fn_8045345C": {}}
for n, o in enumerate(sorted(moves)):
    BODIES["fn_8045345C"]["h%d_%s" % (n, ",".join(o))] = "".join("    float %s;\n" % x for x in o) + "\n" + ASSIGN

import random
if os.environ.get("RANDOM_ORDERS"):
    rnd = random.Random(int(os.environ["RANDOM_ORDERS"]))
    BODIES = {"fn_8045345C": {}}
    names = list(seed)
    seen = set()
    while len(seen) < 400:
        o = tuple(rnd.sample(names, len(names)))
        if o in seen:
            continue
        seen.add(o)
        BODIES["fn_8045345C"]["r%d_%s" % (len(seen), ",".join(o))] = "".join("    float %s;\n" % x for x in o) + "\n" + ASSIGN

ASSIGN2 = """    lowerRight = from[5];
    determinant = from[2] * lowerRight - from[3] * from[4];
    if (determinant != 0.0f) {
        inverse = 1.0f / determinant;
        upperRight = -from[3] * inverse;
        lowerLeft = -from[4] * inverse;
        lowerRight *= inverse;
        m10 = out[4];
        m11 = out[5];
        m00 = out[2];
        m01 = out[3];
        out[2] = lowerRight * m00 + upperRight * m10;
        out[3] = lowerRight * m01 + upperRight * m11;
        out[4] = lowerLeft * m00 + lowerLeft * m10;
        out[5] = lowerLeft * m01 + lowerLeft * m11;
    }
    out[6] = out[6] - from[6];
    out[7] = out[7] - from[7];
"""
ASSIGN3 = """    upperRight = from[3];
    lowerLeft = from[4];
    lowerRight = from[5];
    determinant = from[2] * lowerRight - upperRight * lowerLeft;
    if (determinant != 0.0f) {
        inverse = 1.0f / determinant;
        upperRight = -upperRight * inverse;
        lowerLeft = -lowerLeft * inverse;
        lowerRight *= inverse;
        m10 = out[4];
        m11 = out[5];
        m00 = out[2];
        m01 = out[3];
        out[2] = lowerRight * m00 + upperRight * m10;
        out[3] = lowerRight * m01 + upperRight * m11;
        out[4] = lowerLeft * m00 + lowerLeft * m10;
        out[5] = lowerLeft * m01 + lowerLeft * m11;
    }
    out[6] = out[6] - from[6];
    out[7] = out[7] - from[7];
"""
if os.environ.get("STRUCT"):
    A = {"2": ASSIGN2, "3": ASSIGN3}[os.environ["STRUCT"]]
    rnd = random.Random(5)
    BODIES = {"fn_8045345C": {}}
    names = list(seed)
    seen = set()
    while len(seen) < 400:
        o = tuple(rnd.sample(names, len(names)))
        if o in seen:
            continue
        seen.add(o)
        BODIES["fn_8045345C"]["s%d_%s" % (len(seen), ",".join(o))] = "".join("    float %s;\n" % x for x in o) + "\n" + A
import itertools
if os.environ.get("A2SEARCH"):
    A = {"2": ASSIGN2, "1": ASSIGN}[os.environ["A2SEARCH"]]
    base = ["upperRight", "inverse", "m10", "m00", "determinant", "m11", "lowerRight", "lowerLeft", "m01"]
    BODIES = {"fn_8045345C": {}}
    seen = set()
    for perm_tail in itertools.permutations(["m11", "lowerRight", "lowerLeft", "m01"]):
        for head in itertools.permutations(["upperRight", "inverse", "m10", "m00", "determinant"]):
            o = tuple(head) + tuple(perm_tail)
            if o in seen:
                continue
            seen.add(o)
            BODIES["fn_8045345C"]["x_" + ",".join(o)] = "".join("    float %s;\n" % x for x in o) + "\n" + A
import itertools
