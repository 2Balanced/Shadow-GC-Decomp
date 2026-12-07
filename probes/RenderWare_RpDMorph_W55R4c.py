"""Wave 55 (R4): fn_804443A0. Retail's `lwz r0,0(r31); lwz r25,4(r31); mr r31,r0`: the weights
written into the data pointer's own node (one variable for both, kept as one node by
opt_lifetimes off), so the load cannot coalesce with it."""
SCORE = ["fn_804443A0"]
ANCH = "R1Atomic *fn_804443A0(R1Atomic *atomic, R1DMorphAnimation *animation) {\n"
OLDB = """    {
        float *values;
        u32 i;
        R1DMorphAtomicAnimation *state;
        values = data->m_values;
        state = data->m_animation;
"""
V = {
 "vd": """    {
        u32 i;
        R1DMorphAtomicAnimation *state;
        state = data->m_animation;
        data = (R1DMorphAtomicData *)data->m_values;
#define values ((float *)data)
""",
 "vd2": """    {
        u32 i;
        R1DMorphAtomicAnimation *state;
        float *v = data->m_values;
        state = data->m_animation;
        data = (R1DMorphAtomicData *)v;
#define values ((float *)data)
""",
}
REPL = {}
for k, v in V.items():
    for pg in ("", "opt_lifetimes off"):
        rep = [(OLDB, v), ("            values++;\n", "            data = (R1DMorphAtomicData *)((float *)data + 1);\n"),
               ("    return atomic;\n}\n\n/* Advances", "    return atomic;\n}\n#undef values\n\n/* Advances")]
        if pg:
            rep.append((ANCH, "#pragma %s\n" % pg + ANCH))
            rep.append(("#undef values\n", "#undef values\n#pragma opt_lifetimes reset\n"))
        REPL[k + ("_lo" if pg else "")] = rep
for k, v in list(V.items()):
    for pgs in (("opt_lifetimes off", "opt_propagation off"), ("opt_lifetimes off", "opt_dead_assignments off"), ("opt_lifetimes off", "opt_common_subs off")):
        rep = [(OLDB, v), ("            values++;\n", "            data = (R1DMorphAtomicData *)((float *)data + 1);\n"),
               ("    return atomic;\n}\n\n/* Advances", "    return atomic;\n}\n#undef values\n\n/* Advances")]
        rep.append((ANCH, "".join("#pragma %s\n" % p for p in pgs) + ANCH))
        rep.append(("#undef values\n", "#undef values\n" + "".join("#pragma %s reset\n" % p.split()[0] for p in pgs)))
        REPL[k + "_" + pgs[1].split()[0][4:]] = rep
for k, v in list(V.items()):
    for pgs in (("opt_lifetimes off",), ("opt_lifetimes off", "opt_dead_assignments off"), ("opt_lifetimes off", "opt_loop_invariants off")):
        rep = [(OLDB, v), ("            values++;\n", ""), ("                *values = animation", "                values[i] = animation"),
               ("                *values = 0.0f;\n", "                values[i] = 0.0f;\n"),
               ("    return atomic;\n}\n\n/* Advances", "    return atomic;\n}\n#undef values\n\n/* Advances")]
        rep.append((ANCH, "".join("#pragma %s\n" % p for p in pgs) + ANCH))
        rep.append(("#undef values\n", "#undef values\n" + "".join("#pragma %s reset\n" % p.split()[0] for p in pgs)))
        REPL[k + "_idx_" + "_".join(p.split()[0][4:] for p in pgs)] = rep
