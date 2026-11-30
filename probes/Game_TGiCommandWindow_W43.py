"""Wave 43: TGiCommandWindowImpl::InitProject (retail: project r31, the .rodata pool base r30)."""
SCORE = ["InitProject__20TGiCommandWindowImplFPQ34Chao3CSD8CProject"]
END = "    fn_80365B40(scene.Get(), 1);\n}\n"
REPL = {
    "base": [],
    "extra_use_end": [(END, "    fn_80365B40(scene.Get(), 1);\n    fn_80365B40((CScene *)project, 1);\n}\n")],
    "extra_use_end2": [(END, "    fn_80365B40(scene.Get(), 1);\n    fn_80365B40((CScene *)project, 1);\n    fn_80365B40((CScene *)project, 1);\n}\n")],
}
H = "    RCPtr<CScene> scene;\n\n    scene = fn_8036D660(project, \"Window\");\n"
REPL["extra_use_start"] = [(H, "    RCPtr<CScene> scene;\n    fn_80365B40((CScene *)project, 1);\n\n    scene = fn_8036D660(project, \"Window\");\n")]
REPL["less_base"] = [("fn_80367238(scene.Get(), \"DefaultAnim\");", "fn_80367238(scene.Get(), \"Open\");")]
REPL["less_base2"] = [("fn_8036D660(project, \"CarMeter\");", "fn_8036D660(project, \"Open\");")]
F = "void TGiCommandWindowImpl::InitProject(Chao::CSD::CProject *project) {\n"
ID = "/* The project itself (name inferred). */\ninline Chao::CSD::CProject *Self_(Chao::CSD::CProject *project) {\n    return project;\n}\n\n"
REPL["inl_self"] = [(F, ID + F + "    Chao::CSD::CProject *p = Self_(project);\n")] + [("fn_8036D660(project,", "fn_8036D660(p,")] * 4
S = "        CScene *s = scene.Get();\n"
REPL["s_split"] = [(S, "        CScene *s;\n        s = scene.Get();\n")] * 3
REPL["s_copy"] = [(S, "        CScene *t = scene.Get();\n        CScene *s = t;\n")] * 3
REPL["s_top"] = [(S, "        s = scene.Get();\n")] * 3 + [("    RCPtr<CScene> scene;\n\n    scene = fn_8036D660(project, \"Window\");\n", "    RCPtr<CScene> scene;\n    CScene *s;\n\n    scene = fn_8036D660(project, \"Window\");\n")]
REPL["s_top_first"] = [(S, "        s = scene.Get();\n")] * 3 + [("    RCPtr<CScene> scene;\n\n    scene = fn_8036D660(project, \"Window\");\n", "    CScene *s;\n    RCPtr<CScene> scene;\n\n    scene = fn_8036D660(project, \"Window\");\n")]
REPL["param_const"] = [("void TGiCommandWindowImpl::InitProject(Chao::CSD::CProject *project) {", "void TGiCommandWindowImpl::InitProject(Chao::CSD::CProject *const project) {")]
_src = open("src/Game/TGiCommandWindow.cpp", encoding="utf-8").read()
_s = _src.index(F)
_e = _src.index("\n}\n", _s) + 3
_FN = _src[_s:_e]
GETX = "(scene.m_object != 0 ? scene.m_object->m_object : 0)"
REPL["get_out_all"] = [(_FN, _FN.replace("scene.Get()", GETX))]
REPL["get_out_s"] = [(_FN, _FN.replace("CScene *s = scene.Get();", "CScene *s = " + GETX + ";"))]
REPL["get_out_inner"] = [(_FN, _FN.replace("fn_803644A0(scene.Get(), \"Open\")", "fn_803644A0(" + GETX + ", \"Open\")"))]
REPL["get_out_inner_nocmp"] = [(_FN, _FN.replace("fn_803644A0(scene.Get(), \"Open\")", "fn_803644A0(scene.m_object ? scene.m_object->m_object : 0, \"Open\")"))]
