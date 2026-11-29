"""Wave 42: fn_8036F470, the key's stack slot (retail: between the find() result and the end()
temporary, i.e. a temporary made while the call's arguments are evaluated)."""
SCORE = ["fn_8036F470"]
FIND = "    it = list->m_scenes.find(name);\n"
SIG = 'extern "C" RCPtr<CScene> fn_8036F470(CSceneList *list, const char *name) {'
REPL = {
  "base": [],
  "cast_same": [(FIND, "    it = list->m_scenes.find((const char *)name);\n")],
  "plus0": [(FIND, "    it = list->m_scenes.find(name + 0);\n")],
  "charp": [(SIG, SIG.replace("const char *name", "char *name"))],
  "charp_cast": [(SIG, SIG.replace("const char *name", "char *name")), (FIND, "    it = list->m_scenes.find((const char *)name);\n")],
  "cast_paren": [(FIND, "    it = list->m_scenes.find((name));\n")],
  "cond": [(FIND, "    it = list->m_scenes.find(true ? name : 0);\n")],
}
HK = "inline const char *Key_(const char *s) { return s; }\n"
REPL.update({
  "inl_key": [(SIG, HK + SIG), (FIND, "    it = list->m_scenes.find(Key_(name));\n")],
  "ternary_key": [(FIND, "    it = list->m_scenes.find(name ? name : name);\n")],
  "u32_key": [(FIND, "    it = list->m_scenes.find((const char *)(u32)name);\n")],
  "local_after": [(FIND, "    it = list->m_scenes.find(name);\n    const char *dummy = name;\n")],
})
NS = "#pragma pool_data off\n#pragma auto_inline off\n"
SPEC = """/* The pair's converting constructor that Add calls is csdmProject's copy (0x8036C804): declared
 * as an explicit specialization and not defined, so this unit references it instead of keeping a
 * local copy of the member template. */
namespace std {
template <>
template <>
pair<const char *const, Chao::CSD::RCPtr<Chao::CSD::CScene> >::pair(
    const pair<const char *, Chao::CSD::RCPtr<Chao::CSD::CScene> > &p);
}

"""
REPL["spec_decl"] = [(NS, SPEC + NS)]
SCORE = ["fn_8036F470", "Add__Q34Chao3CSD10CSceneListFRCQ34Chao3CSD25RCPtr<Q34Chao3CSD6CScene>"]
SPEC_DECL = """namespace std {
template <>
template <>
pair<const char *const, Chao::CSD::RCPtr<Chao::CSD::CScene> >::pair(
    const pair<const char *, Chao::CSD::RCPtr<Chao::CSD::CScene> > &p);
}
"""
SPEC_DEF = """namespace std {
template <>
template <>
pair<const char *const, Chao::CSD::RCPtr<Chao::CSD::CScene> >::pair(
    const pair<const char *, Chao::CSD::RCPtr<Chao::CSD::CScene> > &p) : first(p.first), second(p.second) {}
}
"""
SPEC_EXT = """namespace std {
template <>
template <>
extern pair<const char *const, Chao::CSD::RCPtr<Chao::CSD::CScene> >::pair(
    const pair<const char *, Chao::CSD::RCPtr<Chao::CSD::CScene> > &p);
}
"""
REPL["spec_def"] = [(SPEC_DECL, SPEC_DEF)]
REPL["spec_ext"] = [(SPEC_DECL, SPEC_EXT)]
