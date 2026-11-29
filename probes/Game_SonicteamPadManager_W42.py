"""Wave 42: fn_8040D9EC (retail: the state pointer in r6, the previous status in r3), with copy
propagation on: orders, the state through states[i], a reference, const, the status's type."""
SCORE = ["fn_8040D9EC"]
L = """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            PadState *state = &states[i];
            s32 status = pad->m_status;
"""
def body_states(src):
    return src
REPL = {
  "base": [],
  "status_first": [(L, """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            s32 status = pad->m_status;
            PadState *state = &states[i];
""")],
  "state_ref": [(L, """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            PadState &st = states[i];
            PadState *state = &st;
            s32 status = pad->m_status;
""")],
  "const_state": [(L, """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            const PadState *state = &states[i];
            s32 status = pad->m_status;
""")],
  "const_state_sf": [(L, """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            s32 status = pad->m_status;
            const PadState *state = &states[i];
""")],
  "u32_status": [(L, L.replace("s32 status", "u32 status"))],
  "status_sf_switchval": [(L, """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            s32 status = pad->m_status;
            PadState *state = &states[i];
            s32 value = state->m_state;
"""), ("            switch (state->m_state) {", "            switch (value) {")],
  "state_ptr_arith": [(L, """            UnkPad_8040DB6C *pad = &manager->m_pads[i];
            PadState *state = states + i;
            s32 status = pad->m_status;
""")],
  "pad_ptr_arith_sf": [(L, """            UnkPad_8040DB6C *pad = manager->m_pads + i;
            s32 status = pad->m_status;
            PadState *state = states + i;
""")],
}
import os
_SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "SonicteamPadManager.cpp"), encoding="utf-8").read()
BODY = _SRC[_SRC.index("void fn_8040D9EC(UnkPadManager_8040DC5C *manager) {"):_SRC.index("/* Installs the implementation and counts its pads (name inferred). */")]
NB = BODY.replace("            PadState *state = &states[i];\n", "").replace("state->", "states[i].")
NB3 = BODY.replace("            PadState *state = &states[i];\n", "").replace("state->", "(&states[i])->")
NB4 = BODY.replace("            PadState *state = &states[i];\n", "").replace("state->", "St(states, i).")
REPL.update({
  "no_state": [(BODY, NB)],
  "no_state_arrow": [(BODY, NB3)],
  "no_state_inl": [(BODY, "inline PadState &St(PadState *s, u32 i) { return s[i]; }\n" + NB4)],
  "no_state_pad_sf": [(BODY, NB.replace("            UnkPad_8040DB6C *pad = &manager->m_pads[i];\n            s32 status = pad->m_status;\n", "            s32 status = manager->m_pads[i].m_status;\n            UnkPad_8040DB6C *pad = &manager->m_pads[i];\n"))],
})
F = "void fn_8040D9EC(UnkPadManager_8040DC5C *manager) {"
END = "/* Installs the implementation and counts its pads (name inferred). */"
def pr(p):
    return [(F, "#pragma " + p + "\n" + F), (END, "#pragma " + p.split()[0] + " reset\n" + END)]
for p in ["opt_lifetimes off", "opt_dead_assignments off", "opt_strength_reduction off", "opt_loop_invariants off"]:
    REPL["pr_" + p.split()[0]] = pr(p)
REPL["pr_prop_nostate"] = pr("opt_propagation off") + [(BODY, NB)]
REPL["pr_life_prop"] = [(F, "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + F), (END, "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n" + END)]
