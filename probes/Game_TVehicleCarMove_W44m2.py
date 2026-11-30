"""Wave 44: TVehicleCarMove::Move with the state, the previous state and the handling record as
pointers (not references) declared at the top in given orders."""
import itertools, os, re
SCORE = ["Move__Q27Vehicle15TVehicleCarMoveFf"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "TVehicleCarMove.cpp"), encoding="utf-8").read()
_i = _src.index("void TVehicleCarMove::Move(float dt) {\n")
_j = _src.index("\n}\n", _i) + 3
BODY = _src[_i:_j]
H = "void TVehicleCarMove::Move(float dt) {\n    State &previous = m_states[1];\n    State &state = m_states[0];\n    const CarParam &param = s_params[m_type];\n"
assert BODY.startswith(H)
rest = BODY[len(H):]
rest = re.sub(r"\bstate\.", "state->", rest)
rest = re.sub(r"\bprevious\.", "previous->", rest)
rest = re.sub(r"\bparam\.", "param->", rest)
rest = re.sub(r"\b(state|previous|param)\b(?!->)", r"(*\1)", rest)
D = {"param": "    const CarParam *param;\n", "state": "    State *state;\n", "previous": "    State *previous;\n"}
A = {"param": "    param = &s_params[m_type];\n", "state": "    state = &m_states[0];\n", "previous": "    previous = &m_states[1];\n"}
REPL = {"base": []}
for d in itertools.permutations(["param", "state", "previous"]):
    for a in (("state", "previous", "param"), ("previous", "state", "param")):
        REPL["d_%s_a_%s" % ("".join(x[0:2] for x in d), "".join(x[0:2] for x in a))] = [
            (BODY, "void TVehicleCarMove::Move(float dt) {\n" + "".join(D[x] for x in d) + "".join(A[x] for x in a) + rest)]
