"""Wave 46 (g1), on the wave 45 source: common subexpressions off, the default case through the
state pointer, and the changed bits declared at the top."""
SCORE = ["fn_8040D9EC"]
NL = chr(10)
F = "void fn_8040D9EC(UnkPadManager_8040DC5C *manager) {"
END = "/* Installs the implementation"
DEF = "                pad->m_status = states[i].m_state;"
CS = [(F, "#pragma opt_common_subs off" + NL + F), (END, "#pragma opt_common_subs reset" + NL + END), (DEF, "                pad->m_status = state->m_state;")]
CH = [(F + NL, F + NL + "    u32 changed;" + NL), ("                    u32 changed = old ^ buttons;", "                    changed = old ^ buttons;")]
REPL = {"cs": CS, "cs_ch": CS + CH,
        "cs_ch_loop": CS + [("            s32 status = pad->m_status;" + NL, "            s32 status = pad->m_status;" + NL + "            u32 changed;" + NL), ("                    u32 changed = old ^ buttons;", "                    changed = old ^ buttons;")],
        "cs_ch_case": CS + [("                u32 old = pad->m_state.m_down;" + NL, "                u32 old = pad->m_state.m_down;" + NL + "                u32 changed;" + NL), ("                    u32 changed = old ^ buttons;", "                    changed = old ^ buttons;")],
}
