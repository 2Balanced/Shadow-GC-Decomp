"""Wave 44: TVehicleCarMove::UpdateModel, where model, frame and the counter are declared (retail:
state r31, body r30, model r29, this r28, the data base r27, frame r26, i r25)."""
SCORE = ["UpdateModel__Q27Vehicle15TVehicleCarMoveFv"]
H = "void TVehicleCarMove::UpdateModel() {\n    void *frame;\n    RwFrame *model;\n    State &state = m_states[0];\n    RwFrame *body = fn_8047F994();\n"
S = "    State &state = m_states[0];\n"
B = "    RwFrame *body = fn_8047F994();\n"
M = "    RwFrame *model;\n"
F = "    void *frame;\n"
I = "    int i;\n"
P = "void TVehicleCarMove::UpdateModel() {\n"
NOI = ("    int i;\n    for (i = 0; i < 3; i++) {\n        if (m_car->m_parts[i].m_clump != 0) {\n            UpdatePart(", "    for (i = 0; i < 3; i++) {\n        if (m_car->m_parts[i].m_clump != 0) {\n            UpdatePart(")
REPL = {
    "base": [],
    "mf": [(H, P + M + F + S + B)],
    "sbmf": [(H, P + S + B + M + F)],
    "sbfm": [(H, P + S + B + F + M)],
    "msbf": [(H, P + M + S + B + F)],
    "smbf": [(H, P + S + M + B + F)],
    "sbmfi": [(H, P + S + B + M + F + I), NOI],
    "sbmif": [(H, P + S + B + M + I + F), NOI],
    "mfi": [(H, P + M + F + I + S + B), NOI],
    "fmi": [(H, P + F + M + I + S + B), NOI],
    "ifm": [(H, P + I + F + M + S + B), NOI],
    "mif": [(H, P + M + I + F + S + B), NOI],
    "m_only": [(H, P + M + S + B), ("            frame = *reinterpret_cast<void **>", "            void *frame = *reinterpret_cast<void **>")],
}
