"""Wave 46 (g1), second table, on the source with the state as a byte-offset pointer and changed
declared at the top (every register retail's): the default case's reload through the state."""
SCORE = ["fn_8040D9EC"]
NL = chr(10)
F = "void fn_8040D9EC(UnkPadManager_8040DC5C *manager) {"
END = "/* Installs the implementation"
DEF = "                pad->m_status = states[i].m_state;"
SW = "            switch (state->m_state) {"
SD = "            PadState *state;" + NL
SA = "            state = (PadState *)((u8 *)states + i * sizeof(PadState));" + NL
def prag(p):
    return [(F, "#pragma " + p + " off" + NL + F), (END, "#pragma " + p + " reset" + NL + END)]
REPL = {"def_state": [(DEF, "                pad->m_status = state->m_state;")]}
CUR = [(SD, SD + "            PadState *current;" + NL), (SA, SA + "            current = state;" + NL)]
REPL["cur_sw"] = CUR + [(SW, "            switch (current->m_state) {"), (DEF, "                pad->m_status = state->m_state;")]
REPL["cur_def"] = CUR + [(DEF, "                pad->m_status = current->m_state;")]
for p in ("opt_propagation", "opt_common_subs", "opt_dead_assignments", "opt_lifetimes"):
    for k in ("def_state", "cur_sw", "cur_def"):
        REPL[k + "_" + p] = prag(p) + REPL[k]
REPL["sw_states"] = [(SW, "            switch (states[i].m_state) {"), (DEF, "                pad->m_status = state->m_state;")]
REPL["sw_bytes"] = [(SW, "            switch (((PadState *)((u8 *)states + i * sizeof(PadState)))->m_state) {"), (DEF, "                pad->m_status = state->m_state;")]
REPL["def_bytes"] = [(DEF, "                pad->m_status = ((PadState *)((u8 *)states + i * sizeof(PadState)))->m_state;")]
CS = prag("opt_common_subs") + REPL["def_state"]
REPL["cs_amp"] = CS + [(SA, "            state = &states[i];" + NL)]
REPL["cs_plus"] = CS + [(SA, "            state = states + i;" + NL)]
REPL["cs_amp_nochg"] = CS + [(SA, "            state = &states[i];" + NL), ("    u32 changed;" + NL + "    PadState states[4];", "    PadState states[4];"), ("                    changed = old ^ buttons;", "                    u32 changed = old ^ buttons;")]
REPL["cs_nochg"] = CS + [("    u32 changed;" + NL + "    PadState states[4];", "    PadState states[4];"), ("                    changed = old ^ buttons;", "                    u32 changed = old ^ buttons;")]
