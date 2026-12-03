"""Wave 50 (agent L9): Relocate's "EFFD" call. Retail's lis temporary is r3, so in the first
(pre-allocation) schedule the move into r3 must come after the addi; pragmas that keep copies
alive (opt_propagation off ...) crossed with copy-making shapes. Every row here stays at 5 against
the pre-wave-50 source; the closing shape (applied in the source) is a `char *base` copy of data,
used for the compare AND as every relocation's base, under opt_propagation off: only a copy that
lives on past the call is coalesced into r31 instead of r3."""
SCORE = ["Relocate__Q36Effect6System13EffectManagerFPQ36Effect6System22UnkEffectData_80425860"]
F = "bool EffectManager::Relocate(UnkEffectData_80425860 *data) {\n"
E = "    data->m_relocated = 1;\n    return true;\n}\n"
C = '    if (fn_803AC8DC(data->m_magic, "EFFD", 4) != 0) {\n'
INL = ("inline int CompareMagic(const char *a, const char *b, u32 n) {\n    return fn_803AC8DC(a, b, n);\n}\n\n"
       "inline const char *IdS(const char *p) {\n    return p;\n}\n\ninline u32 IdN(u32 n) {\n    return n;\n}\n\n")
SHAPES = {
    "plain": C,
    "inl3": '    if (CompareMagic(data->m_magic, "EFFD", 4) != 0) {\n',
    "id_all": '    if (fn_803AC8DC(IdS(data->m_magic), IdS("EFFD"), IdN(4)) != 0) {\n',
    "id_first": '    if (fn_803AC8DC(IdS(data->m_magic), "EFFD", 4) != 0) {\n',
    "id_n": '    if (fn_803AC8DC(data->m_magic, "EFFD", IdN(4)) != 0) {\n',
    "id_s": '    if (fn_803AC8DC(data->m_magic, IdS("EFFD"), 4) != 0) {\n',
    "loc": '    char *magic = data->m_magic;\n    if (fn_803AC8DC(magic, "EFFD", 4) != 0) {\n',
    "locn": '    u32 n = 4;\n    if (fn_803AC8DC(data->m_magic, "EFFD", n) != 0) {\n',
    "locs": '    const char *s = "EFFD";\n    if (fn_803AC8DC(data->m_magic, s, 4) != 0) {\n',
}
PRAGMAS = {
    "none": [],
    "prop": ["opt_propagation off"],
    "cse": ["opt_common_subs off"],
    "dead": ["opt_dead_assignments off"],
    "life": ["opt_lifetimes off"],
    "prop_cse": ["opt_propagation off", "opt_common_subs off"],
    "prop_life": ["opt_propagation off", "opt_lifetimes off"],
    "prop_dead": ["opt_propagation off", "opt_dead_assignments off"],
}
def resets(p):
    return "".join("#pragma %s reset\n" % x.split()[0] for x in p)
REPL = {}
for sn, sh in SHAPES.items():
    for pn, p in PRAGMAS.items():
        if sn == "plain" and pn == "none":
            continue
        r = [(F, INL + "".join("#pragma %s\n" % x for x in p) + F), (E, E + resets(p))]
        if sh != C:
            r.append((C, sh))
        REPL["%s_%s" % (sn, pn)] = r
REPL["base"] = []
