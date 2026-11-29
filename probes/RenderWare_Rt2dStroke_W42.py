# Wave 42: Rt2dPathStroke's recursive body (fn_80476CF8): const brush / path parameters.
SIG = "Rt2dPath *fn_80476CF8(Rt2dPath *path, Rt2dBrush *brush) {"
REPL = {
    "base": [],
    "constbrush": [(SIG, "Rt2dPath *fn_80476CF8(Rt2dPath *path, const Rt2dBrush *brush) {")],
    "constboth": [(SIG, "Rt2dPath *fn_80476CF8(const Rt2dPath *path, const Rt2dBrush *brush) {"),
                  ("        fn_80476CF8(path->next, brush);\n    }\n    return path;", "        fn_80476CF8(path->next, brush);\n    }\n    return (Rt2dPath *)path;")],
    "constpath": [(SIG, "Rt2dPath *fn_80476CF8(const Rt2dPath *path, Rt2dBrush *brush) {"),
                  ("        fn_80476CF8(path->next, brush);\n    }\n    return path;", "        fn_80476CF8(path->next, brush);\n    }\n    return (Rt2dPath *)path;")],
}
SCORE = ["fn_80476CF8"]
