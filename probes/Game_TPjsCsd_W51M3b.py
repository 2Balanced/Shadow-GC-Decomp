"""Wave 51 (M3): fn_8003CEF8 after u8 ok/return and opt_dead_assignments off (18 rows, register
order only): colsim wants the counter above ok (declared first) and the new expression's flag
(v32) numbered above the new result."""
SCORE = ["fn_8003CEF8"]
OK = "    u8 ok = true;\n    for (int i = 0; i < count; i++) {\n"
OKI = "    int i;\n    u8 ok = true;\n    for (i = 0; i < count; i++) {\n"
NEWT = "        TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"
V = "        bool valid = tour->GetScene() != lbl_805EE118;\n"
HEAD = '#pragma opt_dead_assignments off\n'
INL = "inline TPjsSceneTour *NewSceneTour_(const RCPtr<CScene> &scene) { return new TPjsSceneTour(scene); }\n"
REPL = {
    "base": [],
    "i_first": [(OK, OKI)],
    "i_first_tour_top": [(OK, "    int i;\n    TPjsSceneTour *tour;\n    u8 ok = true;\n    for (i = 0; i < count; i++) {\n"), (NEWT, "        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")],
    "i_first_tour_split": [(OK, OKI), (NEWT, "        TPjsSceneTour *tour;\n        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")],
    "i_first_inl": [(OK, OKI), (HEAD, INL + HEAD), (NEWT, "        TPjsSceneTour *tour = NewSceneTour_(fn_8036F470(list.Get(), names[i]));\n")],
    "i_first_scene_local": [(OK, OKI), (NEWT, "        RCPtr<CScene> scene = fn_8036F470(list.Get(), names[i]);\n        TPjsSceneTour *tour = new TPjsSceneTour(scene);\n")],
    "i_first_valid_top": [(OK, "    int i;\n    u8 ok = true;\n    bool valid;\n    for (i = 0; i < count; i++) {\n"), (V, "        valid = tour->GetScene() != lbl_805EE118;\n")],
}
