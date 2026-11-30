"""Wave 43: ReadInput's first Smooth (retail: the stick f2, the rate f3): Smooth's parameters in
other orders and spellings, and the stick read in other ways."""
import re
SCORE = ["ReadInput__Q27Vehicle15TVehicleCarMoveFf"]
SM = """    static void Smooth(float &value, float target, float rate) {
        float one = 1.0f;
        float d = value - target;
        value = target + (d * rate) / (rate + one);
    }"""
SRC = open("src/Game/TVehicleCarMove.cpp", encoding="utf-8").read().replace("\r\n", "\n")
s = SRC.index("void TVehicleCarMove::ReadInput(float dt) {")
e = SRC.index("void TVehicleCarMove::UpdateBoost(float dt) {")
RI = SRC[s:e]
def swap_args(text):
    return re.sub(r"Smooth\(([^,]+), ([^,]+), ([^)]+)\);", r"Smooth(\1, \3, \2);", text)
A = "    float stick = Pad(m_pad).m_stickX;\n    Smooth(input.m_steer, stick, s_steerRate);\n"
REPL = {}
# rate before target
SM_RT = SM.replace("float &value, float target, float rate", "float &value, float rate, float target")
REPL["rt"] = [(SM, SM_RT), (RI, swap_args(RI))]
REPL["rt_direct"] = [(SM, SM_RT), (RI, swap_args(RI.replace(A, "    Smooth(input.m_steer, Pad(m_pad).m_stickX, s_steerRate);\n")))]
# one declared after d / one as const
REPL["one_after"] = [(SM, SM.replace("        float one = 1.0f;\n        float d = value - target;\n", "        float d = value - target;\n        float one = 1.0f;\n"))]
REPL["d_first_decl"] = [(SM, SM.replace("        float one = 1.0f;\n        float d = value - target;\n", "        float d;\n        float one = 1.0f;\n        d = value - target;\n"))]
# value by pointer
SM_P = SM.replace("float &value", "float *value").replace("float d = value - target;", "float d = *value - target;").replace("        value = target", "        *value = target")
REPL["ptr"] = [(SM, SM_P), (RI, RI.replace("Smooth(input.", "Smooth(&input."))]
# stick through a reference to the pad
REPL["padref"] = [(A, "    UnkCarPad_80051734 &pad = Pad(m_pad);\n    Smooth(input.m_steer, pad.m_stickX, s_steerRate);\n")]
REPL["stick_after_rate"] = [(A, "    float rate = s_steerRate;\n    float stick = Pad(m_pad).m_stickX;\n    Smooth(input.m_steer, stick, rate);\n")]
# a target local inside Smooth
REPL["tgt_local"] = [(SM, SM.replace("        float one = 1.0f;\n", "        float t = target;\n        float one = 1.0f;\n").replace("float d = value - target;", "float d = value - t;").replace("value = target +", "value = t +"))]
REPL["rate_local_in"] = [(SM, SM.replace("        float one = 1.0f;\n", "        float r = rate;\n        float one = 1.0f;\n").replace("(d * rate) / (rate + one)", "(d * r) / (r + one)"))]
