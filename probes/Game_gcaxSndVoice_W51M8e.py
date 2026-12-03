# Wave 51 (agent M8): fn_8043CA7C's envelope-time index sums under opt_common_subs off.
import itertools
SCORE = ["fn_8043CA7C"]
CUR = "index + bit + r[0x%X] * 2 + r[0x15]"
T = {"i": "index", "b": "bit", "r": "r[0x%X] * 2", "s": "r[0x15]"}
REPL = {}
def forms():
    # all binary trees over permutations of 4 leaves (left-assoc chain and nested pairs)
    for p in itertools.permutations("ibrs"):
        a, b, c, d = (T[x] for x in p)
        yield "".join(p) + "L", "%s + %s + %s + %s" % (a, b, c, d)
        yield "".join(p) + "P", "(%s + %s) + (%s + %s)" % (a, b, c, d)
        yield "".join(p) + "R", "%s + (%s + (%s + %s))" % (a, b, c, d)
        yield "".join(p) + "M", "%s + (%s + %s) + %s" % (a, b, c, d)
        yield "".join(p) + "N", "%s + ((%s + %s) + %s)" % (a, b, c, d)
for k, f in forms():
    REPL[k] = [("curveIndex = " + CUR % n + ";", "curveIndex = " + f.replace("%X", "%X") % n + ";") for n in (0x10, 0x11, 0x12, 0x14)]
