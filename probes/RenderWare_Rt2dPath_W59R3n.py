"""Wave 59 (R3): fn_804754F4 matching with both lines written out: the @N count of natural
variations (which pragma, the control point's dot product as a web of dot or a local of its
own, the depth test through `stop` or not, the corner block's px/py initialised or assigned)."""
import itertools
SCORE = ["fn_804754F4"]
P0 = "#pragma opt_propagation off\n"
P1 = "#pragma opt_propagation reset\n"
PR = {"prop": [], "dead": [(P0, "#pragma opt_dead_assignments off\n"), (P1, "#pragma opt_dead_assignments reset\n")],
      "both": [(P0, P0 + "#pragma opt_dead_assignments off\n"), (P1, P1 + "#pragma opt_dead_assignments reset\n")]}
DOT = {"cdot": [], "web": [("        f32 cdot;\n", ""), ("            cdot = cx * bx", "            dot = cx * bx"), ("< cdot * cdot;", "< dot * dot;")]}
STOP = {"var": [], "cond": [("    RwBool stop = --depth < 0;\n\n    if (stop) {\n", "    if (--depth < 0) {\n")]}
S1 = "            f32 py = node[-1].normal.y;\n            f32 px = node[-1].normal.x;\n            f32 sumX;\n            f32 sumY;\n\n"
S2 = "            f32 py;\n            f32 px;\n            f32 sumX;\n            f32 sumY;\n\n            px = node[-1].normal.x;\n            py = node[-1].normal.y;\n"
F1 = S1.replace("\n            ", "\n                ").replace("            f32 py", "                f32 py", 1)
F2 = S2.replace("\n            ", "\n                ").replace("            f32 py", "                f32 py", 1)
PX = {"ii": [], "ai": [(S1, S2)], "ia": [(F1, F2)], "aa": [(S1, S2), (F1, F2)]}
REPL = {}
for (a, pa), (b, pb), (c, pc), (d, pd) in itertools.product(PR.items(), DOT.items(), STOP.items(), PX.items()):
    REPL["%s_%s_%s_%s" % (a, b, c, d)] = pa + pb + pc + pd
