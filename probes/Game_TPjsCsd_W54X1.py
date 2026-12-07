"""Wave 54 (X1): fn_8003CEF8, 11 rows (v53 new result vs v32 flag / v47 valid); colsim --greedy:
v32 (the RCPtr temporary's constructed-flag) renumbered above 53 alone gives retail."""
SCORE = ["fn_8003CEF8"]
NEWT = "        TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"
HEAD = "#pragma opt_dead_assignments off\n"
SN = ("inline RCPtr<CScene> SceneNamed_(const UnkCsdHandle_80042DF0 &list, const char *name) {\n"
      "    return fn_8036F470(list.m_object != 0 ? list.m_object->m_object : 0, name);\n}\n")
SN2 = ("inline RCPtr<CScene> SceneNamed_(CSceneList *list, const char *name) {\n"
       "    return fn_8036F470(list, name);\n}\n")
SN3 = ("inline RCPtr<CScene> SceneNamed_(const UnkCsdHandle_80042DF0 &list, const char *const *names, int i) {\n"
       "    return fn_8036F470(list.m_object != 0 ? list.m_object->m_object : 0, names[i]);\n}\n")
NT = ("inline TPjsSceneTour *NewTour_(const RCPtr<CScene> &scene) {\n"
      "    return new TPjsSceneTour(scene);\n}\n")
REPL = {
    "base": [],
    "sn": [(HEAD, SN + HEAD), (NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour(SceneNamed_(list, names[i]));\n")],
    "sn3": [(HEAD, SN3 + HEAD), (NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour(SceneNamed_(list, names, i));\n")],
    "sn2_loc": [(HEAD, SN2 + HEAD), (NEWT, "        CSceneList *l = list.Get();\n        TPjsSceneTour *tour = new TPjsSceneTour(SceneNamed_(l, names[i]));\n")],
    "tour_split": [(NEWT, "        TPjsSceneTour *tour;\n        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")],
    "list_loc": [(NEWT, "        CSceneList *l = list.Get();\n        TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(l, names[i]));\n")],
    "name_first": [(NEWT, "        const char *name = names[i];\n        TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(list.Get(), name));\n")],
}
V = "        bool valid = tour->GetScene() != lbl_805EE118;\n        if (valid) {\n"
TAIL = "#pragma opt_dead_assignments reset\n"
REPL.update({
    "get_valid": [(V, "        bool valid = tour->GetScene().Get() != lbl_805EE118.Get();\n        if (valid) {\n")],
    "get_novalid": [(V, "        if (tour->GetScene().Get() != lbl_805EE118.Get()) {\n")],
    "get_novalid_pp": [(V, "        if (tour->GetScene().Get() != lbl_805EE118.Get()) {\n"),
                       (HEAD, HEAD + "#pragma opt_propagation off\n"), (TAIL, TAIL + "#pragma opt_propagation reset\n")],
    "get_novalid_lt": [(V, "        if (tour->GetScene().Get() != lbl_805EE118.Get()) {\n"),
                       (HEAD, HEAD + "#pragma opt_lifetimes off\n"), (TAIL, TAIL + "#pragma opt_lifetimes reset\n")],
    "get_valid_int": [(V, "        int valid = tour->GetScene().Get() != lbl_805EE118.Get();\n        if (valid) {\n")],
    "get_valid_u8": [(V, "        u8 valid = tour->GetScene().Get() != lbl_805EE118.Get();\n        if (valid) {\n")],
    "get_valid_rev": [(V, "        bool valid = lbl_805EE118.Get() != tour->GetScene().Get();\n        if (valid) {\n")],
})
K1 = "inline TPjsSceneTour *KeepTour_(TPjsSceneTour *p) {\n    return p;\n}\n"
REPL.update({
    "keep": [(HEAD, K1 + HEAD), (NEWT, "        TPjsSceneTour *tour = KeepTour_(new TPjsSceneTour(fn_8036F470(list.Get(), names[i])));\n")],
})
K2 = "inline TPjsSceneTour *KeepTour_(TPjsSceneTour *p) {\n    TPjsSceneTour *q = p;\n    return q;\n}\n"
KN = "        TPjsSceneTour *tour = KeepTour_(new TPjsSceneTour(fn_8036F470(list.Get(), names[i])));\n"
def _pr(*ps):
    out = []
    for p in ps:
        out += [(HEAD, HEAD + "#pragma %s\n" % p), (TAIL, TAIL + "#pragma %s reset\n" % p.split()[0])]
    return out
for kn, kb in (("k1", K1), ("k2", K2)):
    for pn, ps in (("pp", ["opt_propagation off"]), ("lt", ["opt_lifetimes off"]), ("pplt", ["opt_propagation off", "opt_lifetimes off"]),
                   ("cs", ["opt_common_subs off"])):
        REPL["%s_%s" % (kn, pn)] = [(HEAD, kb + HEAD), (NEWT, KN)] + _pr(*ps)
for pn, ps in (("pp", ["opt_propagation off"]), ("lt", ["opt_lifetimes off"]), ("pplt", ["opt_propagation off", "opt_lifetimes off"])):
    REPL["b_%s" % pn] = _pr(*ps)
KW1 = "inline TPjsSceneTour *KeepTour_(TPjsSceneTour *p) {\n    p = static_cast<TPjsSceneTour *>(p);\n    return p;\n}\n"
KW2 = "inline TPjsSceneTour *KeepTour_(TPjsSceneTour *p) {\n    p = p;\n    return p;\n}\n"
KW3 = "inline void SetTour_(TPjsSceneTour *&t, TPjsSceneTour *p) {\n    t = p;\n}\n"
KW4 = "inline TPjsSceneTour *KeepTour_(TPjsSceneTour *p) {\n    TPjsSceneTour *q = p;\n    q = static_cast<TPjsSceneTour *>(q);\n    return q;\n}\n"
for nm, kb in (("kw1", KW1), ("kw2", KW2), ("kw4", KW4)):
    REPL[nm] = [(HEAD, kb + HEAD), (NEWT, KN)]
    REPL[nm + "_pp"] = [(HEAD, kb + HEAD), (NEWT, KN)] + _pr("opt_propagation off")
REPL["kw3"] = [(HEAD, KW3 + HEAD), (NEWT, "        TPjsSceneTour *tour;\n        SetTour_(tour, new TPjsSceneTour(fn_8036F470(list.Get(), names[i])));\n")]
REPL["kw3_pp"] = REPL["kw3"] + _pr("opt_propagation off")
FCALL = "            ok = ok & fn_8003D080(set, tour, names[i]);\n"
REPL.update({
    "kwA": [(HEAD, KW1 + HEAD), (NEWT, NEWT + "        tour = KeepTour_(tour);\n")],
    "kwC": [(HEAD, KW1 + HEAD), (FCALL, "            ok = ok & fn_8003D080(set, KeepTour_(tour), names[i]);\n")],
    "kwB": [(HEAD, KW1 + HEAD), (V, "        bool valid = KeepTour_(tour)->GetScene() != lbl_805EE118;\n        if (valid) {\n")],
    "kwA4": [(HEAD, KW4 + HEAD), (NEWT, NEWT + "        tour = KeepTour_(tour);\n")],
})
TOPA = "/* Whether two handles hold the same object (or both none). */\n"
MIDA = "/* Whether two handles hold different objects. */\n"
ENDA = "inline int operator==(const UnkCsdHandle_80042DF0 &a"
REPL.update({
    "kwA_top": [(TOPA, KW1 + TOPA), (NEWT, NEWT + "        tour = KeepTour_(tour);\n")],
    "kwA_mid": [(MIDA, KW1 + MIDA), (NEWT, NEWT + "        tour = KeepTour_(tour);\n")],
    "kwA_end": [(ENDA, KW1 + ENDA), (NEWT, NEWT + "        tour = KeepTour_(tour);\n")],
})
DECL = "RCPtr<CScene> fn_8036F470(CSceneList *list, const char *name);\n"
REPL.update({
    "constret": [(DECL, "const RCPtr<CScene> fn_8036F470(CSceneList *list, const char *name);\n")],
    "castref": [(NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour((const RCPtr<CScene> &)fn_8036F470(list.Get(), names[i]));\n")],
    "ctorcast": [(NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour(RCPtr<CScene>(fn_8036F470(list.Get(), names[i])));\n")],
})
REPL.update({
    "explget": [(NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(list.m_object != 0 ? list.m_object->m_object : 0, names[i]));\n")],
})
REPL.update({
    "namedref": [(NEWT, "        RCPtr<CScene> s = fn_8036F470(list.Get(), names[i]);\n        TPjsSceneTour *tour = new TPjsSceneTour(s);\n")],
})
RF = "inline const RCPtr<CScene> &SceneRef_(const RCPtr<CScene> &r) {\n    return r;\n}\n"
REPL.update({
    "ref": [(HEAD, RF + HEAD), (NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour(SceneRef_(fn_8036F470(list.Get(), names[i])));\n")],
    "ref_pp": [(HEAD, RF + HEAD), (NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour(SceneRef_(fn_8036F470(list.Get(), names[i])));\n")] + _pr("opt_propagation off"),
    "ctour": [(NEWT, "        TPjsSceneTour *const tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")],
})
REPL["byval"] = [("TPjsSceneTour::TPjsSceneTour(const RCPtr<CScene> &scene) : m_scene(scene) {",
                  "TPjsSceneTour::TPjsSceneTour(RCPtr<CScene> scene) : m_scene(scene) {")]
HDR = {"byval": {"Game/CsdSceneCtrl.h": [("    TPjsSceneTour(const Chao::CSD::RCPtr<Chao::CSD::CScene> &scene);",
                                          "    TPjsSceneTour(Chao::CSD::RCPtr<Chao::CSD::CScene> scene);")]}}
SCORE = ["fn_8003CEF8"]
_CT = "    TPjsSceneTour(const Chao::CSD::RCPtr<Chao::CSD::CScene> &scene);"
HDR["opnew"] = {"Game/CsdSceneCtrl.h": [(_CT, _CT + "\n    static void *operator new(u32 size) {\n        return ::operator new(size);\n    }")]}
REPL["opnew"] = []
HDR["opnew2"] = {"Game/CsdSceneCtrl.h": [(_CT, _CT + "\n    static void *operator new(u32 size) {\n        void *p = ::operator new(size);\n        return p;\n    }")]}
REPL["opnew2"] = []
HDR["opnew_pp"] = HDR["opnew"]
REPL["opnew_pp"] = _pr("opt_propagation off")
REPL["lval"] = [(NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour(lbl_805EE118);\n")]
FREE_NE = ("template <class T> inline bool operator!=(const RCPtr<T> &a, const RCPtr<T> &b) {\n"
           "    T *pa = a.m_object != 0 ? a.m_object->m_object : 0;\n"
           "    T *pb = b.m_object != 0 ? b.m_object->m_object : 0;\n"
           "    return pa != pb;\n}\n")
_G = "    T *Get() const {\n"
HDR["memne"] = {"Game/CsdRCPtr.h": [(_G, "    bool operator!=(const RCPtr &b) const {\n        T *pa = m_object != 0 ? m_object->m_object : 0;\n        T *pb = b.m_object != 0 ? b.m_object->m_object : 0;\n        return pa != pb;\n    }\n" + _G)]}
REPL["memne"] = [(FREE_NE, "")]
HDR["memne2"] = {"Game/CsdRCPtr.h": [(_G, "    bool operator!=(const RCPtr &b) const {\n        T *pa = Get();\n        return pa != b.Get();\n    }\n" + _G)]}
REPL["memne2"] = [(FREE_NE, "")]
REPL["inlctor"] = [("TPjsSceneTour::TPjsSceneTour(const RCPtr<CScene> &scene) : m_scene(scene) {",
                    "inline TPjsSceneTour::TPjsSceneTour(const RCPtr<CScene> &scene) : m_scene(scene) {")]
REPL["placement"] = [(NEWT, "        TPjsSceneTour *tour = new (::operator new(sizeof(TPjsSceneTour))) TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")]
REPL["ncref"] = [("TPjsSceneTour::TPjsSceneTour(const RCPtr<CScene> &scene) : m_scene(scene) {",
                  "TPjsSceneTour::TPjsSceneTour(RCPtr<CScene> &scene) : m_scene(scene) {")]
HDR["ncref"] = {"Game/CsdSceneCtrl.h": [("    TPjsSceneTour(const Chao::CSD::RCPtr<Chao::CSD::CScene> &scene);",
                                          "    TPjsSceneTour(Chao::CSD::RCPtr<Chao::CSD::CScene> &scene);")]}
REPL.update({
    "derefaddr": [(NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour(*&fn_8036F470(list.Get(), names[i]));\n")],
    "ncast": [(NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour((RCPtr<CScene> &)fn_8036F470(list.Get(), names[i]));\n")],
    "ptrcast": [(NEWT, "        TPjsSceneTour *tour = new TPjsSceneTour(*(const RCPtr<CScene> *)&fn_8036F470(list.Get(), names[i]));\n")],
})
