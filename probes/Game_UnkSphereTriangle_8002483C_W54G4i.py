"""Wave 54 (agent G4): fn_80024AC8 with common subexpressions on (retail's case loads), and ways to
keep 0.001f + radius recomputed in each case."""
SCORE = ["fn_80024AC8"]
P = ("#pragma opt_common_subs off\nextern \"C\" bool fn_80024AC8", "extern \"C\" bool fn_80024AC8")
PR = ("#pragma opt_common_subs reset\n", "")
H = ("/* ---- The tests ---- */", "inline bool Beyond(float d, float r) {\n    return 0.001f + r < d;\n}\n\n/* ---- The tests ---- */")
F0 = "    if (0.001f + radius < projection) {"
F1 = "    if (Beyond(projection, radius)) {"
CASES = [("        if (0.001f + radius < dx * dx + dy * dy + dz * dz) {", "        if (Beyond(dx * dx + dy * dy + dz * dz, radius)) {"),
         ("        if (0.001f + radius < SegmentDistanceSq(dx, dy, dz, e1)) {", "        if (Beyond(SegmentDistanceSq(dx, dy, dz, e1), radius)) {"),
         ("        if (0.001f + radius < SegmentDistanceSq(dx, dy, dz, e2)) {", "        if (Beyond(SegmentDistanceSq(dx, dy, dz, e2), radius)) {")]
PROP = ("extern \"C\" bool fn_80024AC8", "#pragma opt_propagation off\nextern \"C\" bool fn_80024AC8")
REPL = {"cur": [], "cseon": [P, PR],
        "first": [P, PR, H, (F0, F1)],
        "cases": [P, PR, H] + CASES,
        "all": [P, PR, H, (F0, F1)] + CASES,
        "first_prop": [P, PR, H, (F0, F1), PROP],
        "cases_prop": [P, PR, H, PROP] + CASES,
        "cseon_prop": [P, PR, PROP],
        "rsq": [P, PR, ("    radius *= radius;\n    if (0.001f + radius < projection) {", "    if (0.001f + (radius *= radius) < projection) {")],
        "rr": [P, PR, ("    radius *= radius;\n    if (0.001f + radius < projection) {", "    float rr = radius * radius;\n    if (0.001f + rr < projection) {\n        return false;\n    }\n    radius = rr;\n    if (0) {")],
}
