"""Wave 59 (R3): the control point's offsets in the chord test through ax and ay again (the same
test as the first control point's), with each pragma and each form of the second dot product."""
import itertools
SCORE = ["fn_804754F4"]
OLD = """            f32 cx = p[2].x - x0;
            f32 cy = p[2].y - y0;

            cdot = cx * bx + cy * by;
            flat = blen * ((cx * cx + cy * cy) - tolerance) < cdot * cdot;
"""
NEW = {"cdot": """            ax = p[2].x - x0;
            ay = p[2].y - y0;
            cdot = ax * bx + ay * by;
            flat = blen * ((ax * ax + ay * ay) - tolerance) < cdot * cdot;
""", "web": """            ax = p[2].x - x0;
            ay = p[2].y - y0;
            dot = ax * bx + ay * by;
            flat = blen * ((ax * ax + ay * ay) - tolerance) < dot * dot;
"""}
P0 = "#pragma opt_propagation off\n"
P1 = "#pragma opt_propagation reset\n"
PR = {"prop": [], "dead": [(P0, "#pragma opt_dead_assignments off\n"), (P1, "#pragma opt_dead_assignments reset\n")],
      "both": [(P0, P0 + "#pragma opt_dead_assignments off\n"), (P1, P1 + "#pragma opt_dead_assignments reset\n")]}
REPL = {}
for (dn, new), (pn, pp) in itertools.product(NEW.items(), PR.items()):
    pairs = [(OLD, new)] + pp
    if dn == "web":
        pairs.append(("        f32 cdot;\n", ""))
    REPL["%s_%s" % (dn, pn)] = pairs
