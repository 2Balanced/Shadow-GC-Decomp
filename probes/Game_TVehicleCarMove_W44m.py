"""Wave 44: TVehicleCarMove::Move. Retail computes the state (r30), the previous state (r29) and
the handling record (r31) in that order; the three as pointers declared at the top in register
order and assigned in retail's order."""
import itertools
SCORE = ["Move__Q27Vehicle15TVehicleCarMoveFf"]
H = "void TVehicleCarMove::Move(float dt) {\n    State &previous = m_states[1];\n    State &state = m_states[0];\n    const CarParam &param = s_params[m_type];\n"
D = {"param": "    const CarParam *paramPtr;\n", "state": "    State *statePtr;\n", "previous": "    State *previousPtr;\n"}
A = {"param": "    paramPtr = &s_params[m_type];\n", "state": "    statePtr = &m_states[0];\n", "previous": "    previousPtr = &m_states[1];\n"}
REFS = "    State &previous = *previousPtr;\n    State &state = *statePtr;\n    const CarParam &param = *paramPtr;\n"
REPL = {"base": []}
for d in itertools.permutations(["param", "state", "previous"]):
    for a in (("state", "previous", "param"), ("previous", "state", "param"), ("param", "state", "previous")):
        REPL["d_%s_a_%s" % ("".join(x[0:2] for x in d), "".join(x[0:2] for x in a))] = [
            (H, "void TVehicleCarMove::Move(float dt) {\n" + "".join(D[x] for x in d) + "".join(A[x] for x in a) + REFS)]
for d in itertools.permutations(["param", "state", "previous"]):
    REPL["ref_" + "".join(x[0:2] for x in d)] = [(H, "void TVehicleCarMove::Move(float dt) {\n" + "".join({"param": "    const CarParam &param = s_params[m_type];\n", "state": "    State &state = m_states[0];\n", "previous": "    State &previous = m_states[1];\n"}[x] for x in d))]
