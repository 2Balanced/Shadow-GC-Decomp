"""Wave 42: ReadInput's first Smooth (retail: the stick f2, the rate f3, as in the later calls)."""
SCORE = ["ReadInput__Q27Vehicle15TVehicleCarMoveFf"]
A = "    float stick = Pad(m_pad).m_stickX;\n    Smooth(input.m_steer, stick, s_steerRate);\n"
REPL = {
    "direct": [(A, "    Smooth(input.m_steer, Pad(m_pad).m_stickX, s_steerRate);\n")],
    "rate_local": [(A, "    float rate = s_steerRate;\n    Smooth(input.m_steer, Pad(m_pad).m_stickX, rate);\n")],
    "rate_local_stick": [(A, "    float rate = s_steerRate;\n    float stick = Pad(m_pad).m_stickX;\n    Smooth(input.m_steer, stick, rate);\n")],
    "stick_rate_local": [(A, "    float stick = Pad(m_pad).m_stickX;\n    float rate = s_steerRate;\n    Smooth(input.m_steer, stick, rate);\n")],
    "const_stick": [(A, "    const float stick = Pad(m_pad).m_stickX;\n    Smooth(input.m_steer, stick, s_steerRate);\n")],
    "prop_off": [("void TVehicleCarMove::ReadInput(float dt) {\n", "#pragma opt_propagation off\nvoid TVehicleCarMove::ReadInput(float dt) {\n"),
                 ("void TVehicleCarMove::UpdateBoost(float dt) {\n", "#pragma opt_propagation reset\nvoid TVehicleCarMove::UpdateBoost(float dt) {\n")],
}
REPL["prop_off_direct"] = REPL["prop_off"] + REPL["direct"]
