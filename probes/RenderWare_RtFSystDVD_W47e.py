"""Wave 47 (r3): fn_8047AC10: every combination (up to three) of the inline helpers of W47/W47c."""
import itertools, importlib.util, os
SCORE = ["fn_8047AC10"]
_d = os.path.dirname(os.path.abspath(__file__))
def _load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(_d, n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A = _load("RenderWare_RtFSystDVD_W47"); B = _load("RenderWare_RtFSystDVD_W47c")
ANCH = A.ANCH
M = dict(A.M); M.update(B.M)
HLP = A.HLP + B.HLP
REPL = {}
keys = list(M)
for n in (1, 2, 3):
    for combo in itertools.combinations(keys, n):
        olds = [M[k][0] for k in combo]
        if len(set(olds)) < len(olds): continue
        REPL["+".join(combo)] = [(ANCH, HLP + ANCH)] + [M[k] for k in combo]
