"""Wave 49 (g3): fn_80413318's third read (schedtrace: in the first pass mr r5 beats subf on the
opcode class; retail's order needs subf urgent, i.e. with a successor such as a copy into r4)."""
SCORE = ["fn_80413318"]
NL = chr(10)
F = "void fn_80413318(u16 id) {"
R3 = "                fn_804211E4(cursor, desc->m_eventAddr - eventOffset, eventLength);"
REPL = {"base": []}
for pr in ("opt_propagation off", "opt_dead_assignments off", "opt_lifetimes off", "opt_common_subs off"):
    k = pr.split()[0]
    REPL["pr_" + k] = [(F, "#pragma " + pr + NL + F)]
    REPL["loc_" + k] = [(F, "#pragma " + pr + NL + F), (R3, "                u32 source = desc->m_eventAddr - eventOffset;" + NL + "                fn_804211E4(cursor, source, eventLength);")]
REPL["loc"] = [(R3, "                u32 source = desc->m_eventAddr - eventOffset;" + NL + "                fn_804211E4(cursor, source, eventLength);")]
