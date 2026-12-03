"""Wave 50: TVehicleCarMove::UpdateModel, every register local declared at the top (state, body,
i, frame, ..., model last; tools/colsim.py on probes/Game_TVehicleCarMove_W50u2.py), then the third
loop's counter."""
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
base = F
base = base.replace("        int row = state.m_row;\n", "        row = state.m_row;\n")
base = base.replace("        void *node;\n", "")
base = base.replace("    void *seat = GetNode(8);\n", "    seat = GetNode(8);\n")
base = base.replace("        Mtx34f *ltm = reinterpret_cast", "        ltm = reinterpret_cast")
base = base.replace("    int i;\n    for (i = 0; i < 3; i++) {\n        if (m_car->m_parts", "    for (i = 0; i < 3; i++) {\n        if (m_car->m_parts")
D = {"frame": "    void *frame;\n", "i": "    int i;\n", "row": "    int row;\n", "node": "    void *node;\n",
     "seat": "    void *seat;\n", "ltm": "    Mtx34f *ltm;\n", "j": "    int j;\n"}
L3 = "    for (i = 0; i < 4; i++) {\n        switch (i) {\n"
REPL = {"base": []}
rest = ["frame", "ltm", "row", "seat", "node"]
for perm in [rest, ["frame", "row", "node", "seat", "ltm"], ["ltm", "seat", "node", "row", "frame"]]:
    for jpos in [None] + list(range(0, 7)):
        order = ["i"] + list(perm)
        body = base[len(HEAD):]
        if jpos is not None:
            order.insert(jpos, "j")
            body = body.replace(L3, "    for (j = 0; j < 4; j++) {\n        switch (j) {\n")
            body = body.replace("m_spin[i]", "m_spin[j]")
        head = "void TVehicleCarMove::UpdateModel() {\n    State &state = m_states[0];\n    RwFrame *body = fn_8047F994();\n" + "".join(D[x] for x in order) + "    RwFrame *model;\n"
        REPL["%s_j%s" % ("".join(x[:2] for x in perm), jpos)] = [(F, head + body)]
