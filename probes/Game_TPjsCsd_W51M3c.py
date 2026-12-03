"""Wave 51 (M3): fn_8003CEF8 at 11 rows (u8 ok/return, counter first, opt_dead_assignments off):
colsim wants tour (the new expression's temporary, v53) numbered between v43 and v47, or valid
(v47) or the new expression's flag (v32) above tour."""
SCORE = ["fn_8003CEF8"]
NEWT = "        TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"
V = "        bool valid = tour->GetScene() != lbl_805EE118;\n"
OKI = "    int i;\n    u8 ok = true;\n"
HEAD = '#pragma opt_dead_assignments off\n'
REPL = {
    "base": [],
    "one_stmt": [(OKI, OKI + "    TPjsSceneTour *tour;\n"), (NEWT + V, "        bool valid = (tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i])))->GetScene() != lbl_805EE118;\n")],
    "one_stmt_in": [(NEWT + V, "        TPjsSceneTour *tour;\n        bool valid = (tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i])))->GetScene() != lbl_805EE118;\n")],
    "no_valid": [(V + "        if (valid) {\n", "        if (tour->GetScene() != lbl_805EE118) {\n")],
    "valid_inl": [(HEAD, "inline bool SceneValid_(const TPjsSceneTour *t) { return t->GetScene() != lbl_805EE118; }\n" + HEAD), (V, "        bool valid = SceneValid_(tour);\n")],
    "valid_paren": [(V, "        bool valid = (tour->GetScene() != lbl_805EE118);\n")],
    "valid_assign": [(V, "        bool valid;\n        valid = tour->GetScene() != lbl_805EE118;\n")],
    "valid_rev": [(V, "        bool valid = lbl_805EE118 != tour->GetScene();\n")],
    "tour_const": [(NEWT, NEWT.replace("TPjsSceneTour *tour", "TPjsSceneTour *const tour"))],
}
NV = [(V + "        if (valid) {\n", "        if (tour->GetScene() != lbl_805EE118) {\n")]
SPLIT = [(NEWT, "        TPjsSceneTour *tour;\n        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")]
TOP = [(OKI, OKI + "    TPjsSceneTour *tour;\n"), (NEWT, "        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")]
TOP0 = [(OKI, "    TPjsSceneTour *tour;\n" + OKI), (NEWT, "        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")]
REPL.update({
    "nv_split": NV + SPLIT,
    "nv_top": NV + TOP,
    "nv_top0": NV + TOP0,
    "nv_const": NV + [(NEWT, NEWT.replace("TPjsSceneTour *tour", "TPjsSceneTour *const tour"))],
    "top_const_valid": TOP,
    "nv_split_pp": NV + SPLIT + [(HEAD, "#pragma opt_propagation off\n" + HEAD)],
    "nv_top_pp": NV + TOP + [(HEAD, "#pragma opt_propagation off\n" + HEAD)],
})
