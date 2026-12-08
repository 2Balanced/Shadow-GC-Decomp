"""Wave 59 (R3): what an unused inline definition costs in @N numbers (diagnosis)."""
SCORE = ["fn_804754F4"]
A = "/* Adds a cubic curve through"
# The flat line's former helper (SubPathLinetoFlat), kept in build/t when it was removed.
try:
    H = open("build/t/flathelper.txt").read()
except OSError:
    H = ""
REPL = {} if not H else {"helper": [(A, H + A)]}
REPL.update({
    "id": [(A, "static inline f32 Id(f32 a) {\n    return a;\n}\n\n" + A)],
    "one": [(A, "static inline f32 One(f32 a) {\n    return a * 1.0f;\n}\n\n" + A)],
    "half": [(A, "static inline f32 Half(f32 a) {\n    return a * 0.5f;\n}\n\n" + A)],
    "two": [(A, "static inline f32 Two(f32 a, f32 b) {\n    f32 c = a + b;\n    return c;\n}\n\n" + A)],
    "copy": [(A, "static inline void Copy(RwV2d *a, const RwV2d *b) {\n    *a = *b;\n}\n\n" + A)],
    "call": [(A, "static inline s32 Cnt(Rt2dPath *sub) {\n    return fn_8047E03C(sub->segments);\n}\n\n" + A)],
})
P0 = "#pragma opt_propagation off\n"
P1 = "#pragma opt_propagation reset\n"
REPL["dead"] = [(P0, "#pragma opt_dead_assignments off\n"), (P1, "#pragma opt_dead_assignments reset\n")]
REPL["both"] = [(P0, P0 + "#pragma opt_dead_assignments off\n"), (P1, P1 + "#pragma opt_dead_assignments reset\n")]
REPL["dotweb"] = [("        f32 cdot;\n", ""), ("            cdot = cx * bx", "            dot = cx * bx"), ("< cdot * cdot;", "< dot * dot;")]
