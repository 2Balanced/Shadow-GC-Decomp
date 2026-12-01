"""Wave 47 (g2): Relocate's "EFFD" comparison. Retail's schedule puts `mr r3,r31` last, as for a
first argument that is computed (csdmMotionPalette's mulli); ours moves data straight into r3."""
SCORE = ["Relocate__Q36Effect6System13EffectManagerFPQ36Effect6System22UnkEffectData_80425860"]
C = '    if (fn_803AC8DC(data->m_magic, "EFFD", 4) != 0) {\n'
def a(x):
    return [(C, '    if (fn_803AC8DC(%s, "EFFD", 4) != 0) {\n' % x)]
REPL = {
    "elem0": a("&data->m_magic[0]"),
    "addr_arr": a("(const char *)&data->m_magic"),
    "plus0": a("data->m_magic + 0"),
    "cplus0": a("(const char *)data + 0"),
    "rcast": a("reinterpret_cast<const char *>(data)"),
    "deref": a("&*data->m_magic"),
    "u8p": a("(const char *)(u8 *)data"),
    "intcast": a("(const char *)(u32)data"),
}
F = "bool EffectManager::Relocate(UnkEffectData_80425860 *data) {\n"
INL = "inline bool HasMagic(const UnkEffectData_80425860 *d) {\n    return fn_803AC8DC(d->m_magic, \"EFFD\", 4) == 0;\n}\n\n"
INL2 = "inline int CompareMagic(const char *magic) {\n    return fn_803AC8DC(magic, \"EFFD\", 4);\n}\n\n"
INL3 = "inline int CompareMagic(const char *magic, u32 n) {\n    return fn_803AC8DC(magic, \"EFFD\", n);\n}\n\n"
REPL.update({
    "inl_has": [(F, INL + F), (C, "    if (!HasMagic(data)) {\n")],
    "inl_cmp": [(F, INL2 + F), (C, "    if (CompareMagic(data->m_magic) != 0) {\n")],
    "inl_cmpn": [(F, INL3 + F), (C, "    if (CompareMagic(data->m_magic, 4) != 0) {\n")],
    "noteq": a("data->m_magic").__class__([(C, '    if (fn_803AC8DC(data->m_magic, "EFFD", 4)) {\n')]),
})
D = "int fn_803AC8DC(const char *a, const char *b, u32 n);\n"
REPL.update({
    "cxx_link": [(D, ""), (F, "int fn_803AC8DC(const char *a, const char *b, u32 n);\n" + F)],
    "fptr": [(C, '    if ((*fn_803AC8DC)(data->m_magic, "EFFD", 4) != 0) {\n')],
    "static_mem": [(D, ""), (F, "struct Str { static int Cmp(const char *a, const char *b, u32 n); };\n" + F), (C, '    if (Str::Cmp(data->m_magic, "EFFD", 4) != 0) {\n')],
})
