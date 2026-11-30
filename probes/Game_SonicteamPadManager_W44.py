"""Wave 44: fn_8040D9EC. Retail: status r3, buttons r4, old r5, state pointer r6 (changed reuses
r3); GC/2.7: state r3, status r4, changed r6."""
SCORE = ['fn_8040D9EC']
A = """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            PadState *state = &states[i];
            s32 status = pad->m_status;
"""
REPL = {"base": []}
REPL["status_first"] = [(A, """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            s32 status = pad->m_status;
            PadState *state = &states[i];
""")]
# the state as a const reference
REPL["state_cref"] = [(A, """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            const PadState &sr = states[i];
            const PadState *state = &sr;
            s32 status = pad->m_status;
""")]
REPL["state_const"] = [(A, A.replace("PadState *state", "const PadState *state"))]
REPL["state_constptr"] = [(A, A.replace("PadState *state", "PadState *const state"))]
REPL["state_cconstptr"] = [(A, A.replace("PadState *state", "const PadState *const state"))]
REPL["status_const"] = [(A, A.replace("s32 status", "const s32 status"))]
REPL["both_const"] = [(A, A.replace("s32 status", "const s32 status").replace("PadState *state", "PadState *const state"))]
REPL["status_first_cc"] = [(A, """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            const s32 status = pad->m_status;
            const PadState *const state = &states[i];
""")]
# default through the pointer
D = "                pad->m_status = states[i].m_state;\n"
REPL["default_ptr"] = [(D, "                pad->m_status = state->m_state;\n")]
REPL["default_ptr_cc"] = [(D, "                pad->m_status = state->m_state;\n"), (A, A.replace("PadState *state", "const PadState *const state"))]

# Retail reloads the state in the default case only (lwz r0,0(r6)): the block has several
# predecessors, the two other cases one each. So the three assignments are probably the same
# source text and the switch reads the state another way (the code generator's own value
# numbering, which follows single-predecessor blocks, removed two of the three loads).
SW = "            switch (state->m_state) {\n"
REPL["sw_index"] = [(SW, "            switch (states[i].m_state) {\n"), (D, "                pad->m_status = state->m_state;\n")]
REPL["sw_index_statusfirst"] = REPL["sw_index"] + REPL["status_first"]
REPL["sw_index_late_state"] = [(SW, "            switch (states[i].m_state) {\n"), (D, "                pad->m_status = state->m_state;\n"),
    (A, """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            s32 status = pad->m_status;
            PadState *state = &states[i];
""")]
REPL["sw_index_const"] = REPL["sw_index"] + [(A, A.replace("PadState *state", "const PadState *state"))]
# the switch through a second pointer
REPL["sw_ptr2"] = [(SW, "            const PadState *read = &states[i];\n            switch (read->m_state) {\n"), (D, "                pad->m_status = state->m_state;\n")]
REPL["sw_ptr2_const"] = REPL["sw_ptr2"] + [(A, A.replace("PadState *state", "const PadState *state"))]
