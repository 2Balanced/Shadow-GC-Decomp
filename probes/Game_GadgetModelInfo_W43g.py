"""Wave 43, round 6: SetMaterialAlpha's alpha in r6 under optimizer pragmas scoped to the function,
alone and with the field-by-field colour of round 4."""
SCORE = ["SetMaterialAlpha__FP10RpMaterialPv"]
SIG = [("alpha", r"^lbz\s+(r\d+),0\(r4\)")]
F = "static RpMaterial *SetMaterialAlpha(RpMaterial *material, void *data) {\n"
BODY0 = "    if (data != 0) {\n        material->color.alpha = *(u8 *)data;\n    }\n    return material;\n}\n"
OLD = F + BODY0
BODY1 = ("    if (data != 0) {\n        RwRGBA color;\n        color.red = material->color.red;\n"
         "        color.green = material->color.green;\n        color.blue = material->color.blue;\n"
         "        color.alpha = *(u8 *)data;\n        material->color = color;\n    }\n    return material;\n}\n")
PRAGMAS = {
    "lifetimes": ("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes reset\n"),
    "peephole": ("#pragma peephole off\n", "#pragma peephole reset\n"),
    "deadcode": ("#pragma opt_dead_code off\n", "#pragma opt_dead_code reset\n"),
    "cse": ("#pragma opt_common_subs off\n", "#pragma opt_common_subs reset\n"),
    "prop": ("#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"),
    "sched": ("#pragma scheduling off\n", "#pragma scheduling reset\n"),
    "deadstore": ("#pragma opt_dead_assignments off\n", "#pragma opt_dead_assignments reset\n"),
    "level1": ("#pragma optimization_level 1\n", "#pragma optimization_level reset\n"),
    "level2": ("#pragma optimization_level 2\n", "#pragma optimization_level reset\n"),
    "level3": ("#pragma optimization_level 3\n", "#pragma optimization_level reset\n"),
    "strength": ("#pragma opt_strength_reduction off\n", "#pragma opt_strength_reduction reset\n"),
    "loopinv": ("#pragma opt_loop_invariants off\n", "#pragma opt_loop_invariants reset\n"),
}
REPL = {}
for name, (on, off) in PRAGMAS.items():
    REPL[name] = [(OLD, on + F + BODY0 + off)]
    REPL[name + "_fields"] = [(OLD, on + F + BODY1 + off)]
