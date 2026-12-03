"""Wave 51 (R3): one leaf-colour body for fn_8048DAC8 and its expansion in fn_8048F1E4, with a
pragma scoped to the standalone definition only (the expansion takes fn_8048F1E4's state)."""
import os
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RwPaletteQuantize_W51R3b.py")).read())
BASE = {k: v for k, v in REPL.items() if k.startswith("inl_")}
PR = ["opt_propagation off", "opt_lifetimes off", "opt_common_subs off", "opt_dead_assignments off",
      "opt_strength_reduction off", "scheduling once", "scheduling off", "opt_pointer_analysis on",
      "opt_loop_invariants off", "peephole off"]
SIG = "void fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {"
REPL = {}
for k, v in BASE.items():
    for i, p in enumerate(PR):
        name = p.split()[0]
        REPL["%s_p%d" % (k, i)] = v[:1] + [(v[1][0], "#pragma push\n#pragma %s\n" % p + v[1][1])] + \
            [("    if (a < 255) {\n        color->alpha = a;\n    }\n}\n\n/* The same colour",
              "    if (a < 255) {\n        color->alpha = a;\n    }\n}\n#pragma pop\n\n/* The same colour")]
