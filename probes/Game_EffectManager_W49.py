"""Wave 49 (agent g2): Relocate's "EFFD" test: callee parameter types and the null test's shape."""
SCORE = ["Relocate__Q36Effect6System13EffectManagerFPQ36Effect6System22UnkEffectData_80425860"]
D = "int fn_803AC8DC(const char *a, const char *b, u32 n);"
C = "    if (fn_803AC8DC(data->m_magic, \"EFFD\", 4) != 0) {\n"
N = "    if (data == 0) {\n        return false;\n    }\n" + C
REPL = {
    "base": [],
    "n_int": [(D, "int fn_803AC8DC(const char *a, const char *b, int n);")],
    "n_long": [(D, "int fn_803AC8DC(const char *a, const char *b, long n);")],
    "void": [(D, "int fn_803AC8DC(const void *a, const void *b, u32 n);")],
    "nonconst": [(D, "int fn_803AC8DC(char *a, char *b, u32 n);")],
    "rev": [(C, "    if (0 != fn_803AC8DC(data->m_magic, \"EFFD\", 4)) {\n")],
    "bool": [(C, "    if (fn_803AC8DC(data->m_magic, \"EFFD\", 4)) {\n")],
    "nonnull": [(N, "    if (!data) {\n        return false;\n    }\n" + C)],
    "else": [(N, "    if (data == 0) {\n        return false;\n    } else if (fn_803AC8DC(data->m_magic, \"EFFD\", 4) != 0) {\n")],
    "ret_local": [(N, "    bool ok = false;\n    if (data == 0) {\n        return ok;\n    }\n" + C)],
    "uchar": [(D, "int fn_803AC8DC(const unsigned char *a, const char *b, u32 n);"), (C, "    if (fn_803AC8DC((const unsigned char *)data->m_magic, \"EFFD\", 4) != 0) {\n")],
}
F = "bool EffectManager::Relocate(UnkEffectData_80425860 *data) {\n"
REPL.update({
    "inl_str": [(F, "inline const char *EffdMagic() {\n    return \"EFFD\";\n}\n\n" + F), (C, "    if (fn_803AC8DC(data->m_magic, EffdMagic(), 4) != 0) {\n")],
    "inl_data": [(F, "inline const char *MagicOf(UnkEffectData_80425860 *d) {\n    return d->m_magic;\n}\n\n" + F), (C, "    if (fn_803AC8DC(MagicOf(data), \"EFFD\", 4) != 0) {\n")],
    "inl_n": [(F, "inline u32 MagicSize() {\n    return 4;\n}\n\n" + F), (C, "    if (fn_803AC8DC(data->m_magic, \"EFFD\", MagicSize()) != 0) {\n")],
    "inl_str_static": [(F, "static inline const char *EffdMagic() {\n    static const char magic[] = \"EFFD\";\n    return magic;\n}\n\n" + F), (C, "    if (fn_803AC8DC(data->m_magic, EffdMagic(), 4) != 0) {\n")],
})
REPL.update({"sched_off": [(F, "#pragma scheduling off\n" + F), ("    RelocateWord(data, 0x2C, data);\n", "    RelocateWord(data, 0x2C, data);\n")]})
IDS = "inline const char *IdS(const char *p) {\n    return p;\n}\n\ninline u32 IdN(u32 n) {\n    return n;\n}\n\n"
REPL.update({
    "id_all": [(F, IDS + F), (C, "    if (fn_803AC8DC(IdS(data->m_magic), IdS(\"EFFD\"), IdN(4)) != 0) {\n")],
    "id_first": [(F, IDS + F), (C, "    if (fn_803AC8DC(IdS(data->m_magic), \"EFFD\", 4) != 0) {\n")],
    "id_12": [(F, IDS + F), (C, "    if (fn_803AC8DC(IdS(data->m_magic), IdS(\"EFFD\"), 4) != 0) {\n")],
    "magic_local": [(C, "    char *magic = data->m_magic;\n    if (fn_803AC8DC(magic, \"EFFD\", 4) != 0) {\n")],
    "magic_local_late": [(N, "    char *magic;\n    if (data == 0) {\n        return false;\n    }\n    magic = data->m_magic;\n    if (fn_803AC8DC(magic, \"EFFD\", 4) != 0) {\n")],
})
