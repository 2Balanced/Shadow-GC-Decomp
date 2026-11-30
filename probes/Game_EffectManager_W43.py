"""Wave 43: EffectManager::Relocate's "EFFD" comparison (retail forms the string's address in r3 first)."""
SCORE = ["Relocate__Q36Effect6System13EffectManagerFPQ36Effect6System22UnkEffectData_80425860"]
C = '    if (fn_803AC8DC(data->m_magic, "EFFD", 4) != 0) {\n'
F = "bool EffectManager::Relocate(UnkEffectData_80425860 *data) {\n"
REPL = {
    "base": [],
    "cast": [(C, '    if (fn_803AC8DC((const char *)data, "EFFD", 4) != 0) {\n')],
    "named": [(F, 'static const char s_effd[] = "EFFD";\n\n' + F), (C, '    if (fn_803AC8DC(data->m_magic, s_effd, 4) != 0) {\n')],
    "local": [(C, '    const char *magic = "EFFD";\n    if (fn_803AC8DC(data->m_magic, magic, 4) != 0) {\n')],
    "n_local": [(C, '    u32 n = 4;\n    if (fn_803AC8DC(data->m_magic, "EFFD", n) != 0) {\n')],
    "res": [(C, '    int diff = fn_803AC8DC(data->m_magic, "EFFD", 4);\n    if (diff != 0) {\n')],
}
E = "/* " 
import re as _re
_src = open("src/Game/EffectManager.cpp", encoding="utf-8").read()
_s = _src.index(F)
_e = _src.index("\n}\n", _s) + 3
FN = _src[_s:_e]
REPL["sched_off"] = [(FN, "#pragma push\n#pragma scheduling off\n" + FN + "#pragma pop\n")]
REPL["peep_off"] = [(FN, "#pragma push\n#pragma peephole off\n" + FN + "#pragma pop\n")]
DECL = "int fn_803AC8DC(const char *a, const char *b, u32 n);\n"
assert DECL in _src
for name, d in (("d_int", "int fn_803AC8DC(const char *a, const char *b, int n);\n"),
                ("d_ul", "int fn_803AC8DC(const char *a, const char *b, unsigned long n);\n"),
                ("d_ui", "int fn_803AC8DC(const char *a, const char *b, unsigned int n);\n"),
                ("d_void", "int fn_803AC8DC(const void *a, const void *b, u32 n);\n"),
                ("d_nc", "int fn_803AC8DC(char *a, char *b, u32 n);\n"),
                ("d_u8", "int fn_803AC8DC(const char *a, const char *b, u8 n);\n"),
                ("d_s32ret", "s32 fn_803AC8DC(const char *a, const char *b, u32 n);\n"),
                ("d_u32ret", "u32 fn_803AC8DC(const char *a, const char *b, u32 n);\n")):
    REPL[name] = [(DECL, d)]
