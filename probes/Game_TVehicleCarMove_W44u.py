"""Wave 44: TVehicleCarMove::UpdateModel with the state as a pointer and the scalar locals declared
at the top (retail: state r31, body r30, model r29, this r28, the data base r27, frame r26, i r25)."""
import itertools, os, re
SCORE = ["UpdateModel__Q27Vehicle15TVehicleCarMoveFv"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "TVehicleCarMove.cpp"), encoding="utf-8").read()
_i = _src.index("void TVehicleCarMove::UpdateModel() {\n")
_j = _src.index("\n}\n", _i) + 3
BODY = _src[_i:_j]
H = "void TVehicleCarMove::UpdateModel() {\n    State &state = m_states[0];\n    RwFrame *body = fn_8047F994();\n"
assert BODY.startswith(H), BODY[:200]
rest = BODY[len(H):]
rest = re.sub(r"\bstate\.", "state->", rest)
rest = re.sub(r"\bstate\b(?!->)", "(*state)", rest)
assert "    RwFrame *model = fn_8047F994();\n" in rest and "    int i;\n" in rest
D = {"state": "    State *state;\n", "body": "    RwFrame *body;\n", "model": "    RwFrame *model;\n", "i": "    int i;\n", "frame": "    void *frame;\n"}
def v(names):
    r = rest
    if "model" in names:
        r = r.replace("    RwFrame *model = fn_8047F994();\n", "    model = fn_8047F994();\n")
    if "i" in names:
        r = r.replace("    int i;\n", "", 1)
    if "frame" in names:
        assert "            void *frame = " in r
        r = r.replace("            void *frame = ", "            frame = ", 1)
    return [(BODY, "void TVehicleCarMove::UpdateModel() {\n" + "".join(D[n] for n in names) + "    state = &m_states[0];\n    body = fn_8047F994();\n" + r)]
REPL = {
    "base": [],
    "sb": v(["state", "body"]),
    "sbm": v(["state", "body", "model"]),
    "sbmfi": v(["state", "body", "model", "frame", "i"]),
    "sbmif": v(["state", "body", "model", "i", "frame"]),
    "sbmf": v(["state", "body", "model", "frame"]),
    "sbmi": v(["state", "body", "model", "i"]),
    "bms": v(["body", "model", "state"]),
}
