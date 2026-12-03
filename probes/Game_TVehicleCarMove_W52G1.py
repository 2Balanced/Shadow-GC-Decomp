"""Wave 52 (agent G1; written against the pre-wave-52 source, the result is in the unit): TVehicleCarMove::UpdateModel. Every register local declared at the top
(probes/Game_TVehicleCarMove_W50u3.py's base) with a counter of its own for the third loop (j);
colsim on that graph (build/t) wanted the frame and node locals numbered below the model:
permutations of j, i, frame, node and model."""
import itertools
SCORE = ["UpdateModel__Q27Vehicle15TVehicleCarMoveFv"]
def _function(unit, anchor):
    import os
    s = open(os.path.join(os.path.dirname(__file__), "..", "src", unit), newline="").read()
    s = s.replace("\r\n", "\n")
    a = s.index(anchor)
    return s[a:s.index("\n}\n", a) + 3]
F = _function("Game/TVehicleCarMove.cpp", "void TVehicleCarMove::UpdateModel() {")
HEAD = "void TVehicleCarMove::UpdateModel() {\n    void *frame;\n    RwFrame *model;\n    State &state = m_states[0];\n    RwFrame *body = fn_8047F994();\n"
assert F.startswith(HEAD)
base = F
base = base.replace("        int row = state.m_row;\n", "        row = state.m_row;\n")
base = base.replace("        void *node;\n", "")
base = base.replace("    void *seat = GetNode(8);\n", "    seat = GetNode(8);\n")
base = base.replace("        Mtx34f *ltm = reinterpret_cast", "        ltm = reinterpret_cast")
base = base.replace("    int i;\n    for (i = 0; i < 3; i++) {\n        if (m_car->m_parts", "    for (i = 0; i < 3; i++) {\n        if (m_car->m_parts")
L3 = "    for (i = 0; i < 4; i++) {\n        switch (i) {\n"
assert L3 in base
BODY = base[len(HEAD):]
BODYJ = BODY.replace(L3, "    for (j = 0; j < 4; j++) {\n        switch (j) {\n").replace("m_spin[i]", "m_spin[j]")
D = {"frame": "    void *frame;\n", "i": "    int i;\n", "row": "    int row;\n", "node": "    void *node;\n",
     "seat": "    void *seat;\n", "ltm": "    Mtx34f *ltm;\n", "j": "    int j;\n", "model": "    RwFrame *model;\n"}
TOP = "void TVehicleCarMove::UpdateModel() {\n    State &state = m_states[0];\n    RwFrame *body = fn_8047F994();\n"
REPL = {"base": []}
for perm in itertools.permutations(["j", "i", "frame", "node", "model"]):
    order = list(perm[:3]) + ["ltm", "row", "seat"] + list(perm[3:])
    REPL["".join(x[0] for x in perm)] = [(F, TOP + "".join(D[x] for x in order) + BODYJ)]
