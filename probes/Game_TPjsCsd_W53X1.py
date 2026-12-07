"""Wave 53 (X1): fn_8003CEF8, 11 rows (new result v53 against its flag v32 / valid v47); colsim
wants the new result numbered at 43.5..46.5 (among the expansion locals): inline wrappers whose
local holds the result."""
SCORE = ["fn_8003CEF8"]
NEWT = "        TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"
HEAD = '#pragma opt_dead_assignments off\n'
A = "inline TPjsSceneTour *NewSceneTour_(const RCPtr<CScene> &scene) {\n    TPjsSceneTour *t = new TPjsSceneTour(scene);\n    return t;\n}\n"
B = "inline TPjsSceneTour *NewSceneTour_(const UnkCsdHandle_80042DF0 &list, const char *name) {\n    TPjsSceneTour *t = new TPjsSceneTour(fn_8036F470(list.Get(), name));\n    return t;\n}\n"
C = "inline TPjsSceneTour *KeepTour_(TPjsSceneTour *p) {\n    TPjsSceneTour *q = p;\n    return q;\n}\n"
C2 = "inline TPjsSceneTour *KeepTour_(TPjsSceneTour *p) {\n    return p;\n}\n"
REPL = {
    "base": [],
    "inlA": [(HEAD, A + HEAD), (NEWT, "        TPjsSceneTour *tour = NewSceneTour_(fn_8036F470(list.Get(), names[i]));\n")],
    "inlB": [(HEAD, B + HEAD), (NEWT, "        TPjsSceneTour *tour = NewSceneTour_(list, names[i]);\n")],
    "keepC": [(HEAD, C + HEAD), (NEWT, "        TPjsSceneTour *tour = KeepTour_(new TPjsSceneTour(fn_8036F470(list.Get(), names[i])));\n")],
    "keepC2": [(HEAD, C2 + HEAD), (NEWT, "        TPjsSceneTour *tour = KeepTour_(new TPjsSceneTour(fn_8036F470(list.Get(), names[i])));\n")],
    "keepC_split": [(HEAD, C + HEAD), (NEWT, "        TPjsSceneTour *tour;\n        tour = KeepTour_(new TPjsSceneTour(fn_8036F470(list.Get(), names[i])));\n")],
}
V = "        bool valid = tour->GetScene() != lbl_805EE118;\n        if (valid) {\n"
NV = "        if (tour->GetScene() != lbl_805EE118) {\n"
TAIL = "#pragma opt_dead_assignments reset\n"
REPL.update({
    "nv": [(V, NV)],
    "nv_pp": [(V, NV), (HEAD, HEAD + "#pragma opt_propagation off\n"), (TAIL, TAIL + "#pragma opt_propagation reset\n")],
    "nv_cs": [(V, NV), (HEAD, HEAD + "#pragma opt_common_subs off\n"), (TAIL, TAIL + "#pragma opt_common_subs reset\n")],
    "nv_lt": [(V, NV), (HEAD, HEAD + "#pragma opt_lifetimes off\n"), (TAIL, TAIL + "#pragma opt_lifetimes reset\n")],
    "v_lt": [(HEAD, HEAD + "#pragma opt_lifetimes off\n"), (TAIL, TAIL + "#pragma opt_lifetimes reset\n")],
    "v_pp": [(HEAD, HEAD + "#pragma opt_propagation off\n"), (TAIL, TAIL + "#pragma opt_propagation reset\n")],
    "v_u8": [(V, "        u8 valid = tour->GetScene() != lbl_805EE118;\n        if (valid) {\n")],
    "v_int": [(V, "        int valid = tour->GetScene() != lbl_805EE118;\n        if (valid) {\n")],
})
BODY = """        bool valid = tour->GetScene() != lbl_805EE118;
        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else {
            ok = false;
        }
"""
ADD = "inline u8 AddTour_(UnkCsdSceneSet_8003D5D8 *set, TPjsSceneTour *tour, const char *name, u8 ok) {\n    bool valid = tour->GetScene() != lbl_805EE118;\n    if (valid) {\n        ok = ok & fn_8003D080(set, tour, name);\n    } else {\n        ok = false;\n    }\n    return ok;\n}\n"
NAMEI = "inline const char *NameAt_(const char *const *names, int i) {\n    const char *n = names[i];\n    return n;\n}\n"
REPL.update({
    "addtour": [(HEAD, ADD + HEAD), (BODY, "        ok = AddTour_(set, tour, names[i], ok);\n")],
    "tourref": [(NEWT, "        TPjsSceneTour *tour;\n        TPjsSceneTour *&rt = tour;\n        rt = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")],
    "scene_tmp_first": [(NEWT, "        const char *name = names[i];\n        TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(list.Get(), name));\n")],
})
