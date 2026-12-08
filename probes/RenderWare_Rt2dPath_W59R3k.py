"""Wave 59 (R3): fn_804754F4 at @145 (both lines written out, opt_propagation off): the control
point's dot product in a local of its own instead of a second web of dot (one @N number less)."""
import itertools
SCORE = ["fn_804754F4"]
OLD = """            f32 cx = p[2].x - x0;
            f32 cy = p[2].y - y0;

            dot = cx * bx + cy * by;
"""
REPL = {}
D = {"x": "f32 cx = p[2].x - x0;", "y": "f32 cy = p[2].y - y0;", "d": "f32 cdot = cx * bx + cy * by;"}
for order in itertools.permutations("xyd"):
    if order.index("d") < max(order.index("x"), order.index("y")):
        # declared first, assigned after the offsets
        decl = "".join("            %s\n" % (D[c] if c != "d" else "f32 cdot;") for c in order)
        REPL["k_" + "".join(order)] = [(OLD, decl + "\n            cdot = cx * bx + cy * by;\n"),
                                       ("< dot * dot;\n        }\n", "< cdot * cdot;\n        }\n")]
    else:
        decl = "".join("            %s\n" % D[c] for c in order)
        REPL["k_" + "".join(order)] = [(OLD, decl + "\n"),
                                       ("< dot * dot;\n        }\n", "< cdot * cdot;\n        }\n")]
# Outer-block declaration of the second dot (each position in the declaration list).
DECL = ["bx", "by", "ax", "blen", "x0", "y0", "tolerance", "x1", "ay", "dot", "flat", "y1"]
for k in range(len(DECL) + 1):
    anchor = "        f32 %s;\n" % DECL[k] if k < len(DECL) and DECL[k] != "flat" else ("        RwBool flat;\n" if k < len(DECL) else "        y0 = p[0].y;\n")
    REPL["o_%02d" % k] = [(anchor, "        f32 cdot;\n" + anchor), (OLD, OLD.replace("dot = cx", "cdot = cx")),
                          ("< dot * dot;\n        }\n", "< cdot * cdot;\n        }\n")]
