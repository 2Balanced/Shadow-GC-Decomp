"""Wave 54 (agent G4): fn_80024AC8: case 8's statement order."""
import itertools
SCORE = ["fn_80024AC8"]
OLD = """        dy -= e1.y;
        e2.y -= e1.y;
        dx -= e1.x;
        e2.x -= e1.x;
        dz -= e1.z;
        e2.z -= e1.z;
        if (0.001f + radius < SegmentDistanceSq(dx, dy, dz, e2)) {"""
S = {"dx": "        dx -= e1.x;\n", "dy": "        dy -= e1.y;\n", "dz": "        dz -= e1.z;\n",
     "ex": "        e2.x -= e1.x;\n", "ey": "        e2.y -= e1.y;\n", "ez": "        e2.z -= e1.z;\n"}
TAIL = "        if (0.001f + radius < SegmentDistanceSq(dx, dy, dz, e2)) {"
REPL = {"cur": []}
orders = [
 ["dy","ey","ex","dx","dz","ez"], ["ey","dy","dx","ex","dz","ez"], ["ey","dy","ex","dx","dz","ez"],
 ["dx","ex","dy","ey","dz","ez"], ["ex","dx","ey","dy","ez","dz"], ["dy","dx","dz","ey","ex","ez"],
 ["ey","ex","ez","dy","dx","dz"], ["dx","dy","dz","ex","ey","ez"], ["ex","ey","ez","dx","dy","dz"],
 ["dy","ey","dz","ez","dx","ex"], ["ey","dy","ez","dz","ex","dx"]]
for o in orders:
    REPL["_".join(o)] = [(OLD, "".join(S[k] for k in o) + TAIL)]
