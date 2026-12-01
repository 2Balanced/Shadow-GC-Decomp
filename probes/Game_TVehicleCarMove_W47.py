"""Wave 47 (g3): UpdateModel. Trace: retail pushes the model after this and before body/state
(colours state, body, model, this, pool base); retail also moves the frame's LTM through r0 (a named
local passed as an argument). Combine the LTM local with the model's declaration place."""
SCORE = ["UpdateModel__Q27Vehicle15TVehicleCarMoveFv"]
D0 = "    void *frame;\n    RwFrame *model;\n    State &state = m_states[0];\n    RwFrame *body = fn_8047F994();\n"
DECLS = {
    "orig": D0,
    "mafter": "    void *frame;\n    State &state = m_states[0];\n    RwFrame *body = fn_8047F994();\n    RwFrame *model;\n",
    "mafter_f": "    State &state = m_states[0];\n    RwFrame *body = fn_8047F994();\n    RwFrame *model;\n    void *frame;\n",
    "fafter": "    RwFrame *model;\n    State &state = m_states[0];\n    RwFrame *body = fn_8047F994();\n    void *frame;\n",
}
L0 = "                fn_804876E8(frame, RwFrameGetLTM(GetNode(11)), 0);\n"
LTMS = {
    "none": L0,
    "ltm": "                RwMatrix *ltm = RwFrameGetLTM(GetNode(11));\n                fn_804876E8(frame, ltm, 0);\n",
    "ltmv": "                void *ltm = RwFrameGetLTM(GetNode(11));\n                fn_804876E8(frame, ltm, 0);\n",
}
REPL = {}
for dk, d in DECLS.items():
    for lk, l in LTMS.items():
        REPL[dk + "_" + lk] = [(D0, d), (L0, l)]
# the frame not a variable: retail sets r3 = frame before the branches and, in the LTM branch,
# evaluates the call first and moves its result through r0 (arguments right to left)
F0 = """            frame = *reinterpret_cast<void **>(reinterpret_cast<u8 *>(m_car->m_parts[i].m_clump) + 4);
            if (i == 1) {
                fn_804876E8(frame, body, 0);
            } else if (i == 2 && m_type == 3) {
                fn_804876E8(frame, RwFrameGetLTM(GetNode(11)), 0);
            } else {
                fn_804876E8(frame, model, 0);
            }
"""
FE = "*reinterpret_cast<void **>(reinterpret_cast<u8 *>(m_car->m_parts[i].m_clump) + 4)"
FRAMES = {
    "fexpr": F0.replace("            frame = %s;\n" % FE, "").replace("(frame,", "(%s," % FE),
    "finner": F0.replace("            frame = ", "            void *frame = "),
}
for dk, d in DECLS.items():
    for fk, f in FRAMES.items():
        dd = d.replace("    void *frame;\n", "")
        REPL[dk + "_" + fk] = [(D0, dd), (F0, f)]
