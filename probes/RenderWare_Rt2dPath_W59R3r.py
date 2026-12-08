"""Wave 59 (R3): the written-out lines reading the end point through a pointer (as the helper's
parameter did), on the natural base (opt_dead_assignments off, the second dot product a web)."""
import re, itertools
SCORE = ["fn_804754F4"]
src = open("src/RenderWare/Rt2dPath.c", encoding="utf-8").read()
BASE = [("#pragma opt_propagation off\n", "#pragma opt_dead_assignments off\n"),
        ("#pragma opt_propagation reset\n", "#pragma opt_dead_assignments reset\n"),
        ("        f32 cdot;\n", ""), ("            cdot = cx * bx", "            dot = cx * bx"), ("< cdot * cdot;", "< dot * dot;")]
a = src.index("    if (stop) {\n")
b = src.index("    } else {\n", a)
STOP = src[a:b]
c = src.index("        if (flat) {\n            s32 count")
d = src.index("        } else {\n            RwV2d left[4];", c)
FLAT = src[c:d]


def ptr(block, ind, first):
    blk = block.replace("p[3].", "pos->")
    decl = ind + "const RwV2d *pos = &p[3];\n"
    lines = blk.split("\n")
    # after the opening line; first: before count, else after node
    k = 1 if first else 3
    lines.insert(k, decl.rstrip("\n"))
    return "\n".join(lines)


REPL = {"base": list(BASE)}
for (sn, sp), (fn, fp) in itertools.product((("s0", None), ("s1", True), ("s2", False)), (("f0", None), ("f1", True), ("f2", False))):
    pairs = list(BASE)
    if sp is not None:
        pairs.append((STOP, ptr(STOP, "        ", sp)))
    if fp is not None:
        pairs.append((FLAT, ptr(FLAT, "            ", fp)))
    if sp is None and fp is None:
        continue
    REPL[sn + fn] = pairs
