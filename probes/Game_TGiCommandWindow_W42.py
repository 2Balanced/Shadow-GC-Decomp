"""Wave 42: TGiCommandWindowImpl::InitProject (retail: the project in r31, the string pool's base in
r30): the project through a const copy (the wave-40 lever: a const local pointer is not merged back
into what it copies)."""
SCORE = ["InitProject__20TGiCommandWindowImplFPQ34Chao3CSD8CProject"]
H = "void TGiCommandWindowImpl::InitProject(Chao::CSD::CProject *project) {\n    RCPtr<CScene> scene;\n"
B = "void TGiCommandWindowImpl::InitProject(Chao::CSD::CProject *project) {\n"
REPL = {
    "constcopy_first": [(H, B + "    Chao::CSD::CProject *const proj = project;\n    RCPtr<CScene> scene;\n")],
    "constcopy_after": [(H, B + "    RCPtr<CScene> scene;\n    Chao::CSD::CProject *const proj = project;\n")],
}
for k in list(REPL):
    REPL[k].append(("fn_8036D660(project,", "fn_8036D660(proj,"))
# the replacement of every call site: pprobe replaces the first occurrence only, so repeat it
for k in list(REPL):
    REPL[k] += [("fn_8036D660(project,", "fn_8036D660(proj,")] * 3
_E = "void TGiCommandWindowImpl::Tick(float dt) {\n"
_P = [(B, "#pragma opt_propagation off\n" + B), (_E, "#pragma opt_propagation reset\n" + _E)]
REPL["prop"] = list(_P)
REPL["prop_constcopy_first"] = REPL["constcopy_first"] + _P
REPL["prop_constcopy_after"] = REPL["constcopy_after"] + _P
