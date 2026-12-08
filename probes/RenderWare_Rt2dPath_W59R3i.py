"""Wave 59 (R3): both lines of fn_804754F4 written out: every declaration order of the flat line's
five locals with the depth-limit line's fixed (dy, dx, length, squared, inverse)."""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from RenderWare_Rt2dPath_W59R3g import body, TAG
SCORE = ["fn_804754F4"]
INNER = ("scale", "py", "px", "sumX", "sumY")
OLD = body("            ", ["inverse", "length", "squared", "dy", "dx"], INNER)
REPL = {}
for order in itertools.permutations(["dx", "dy", "length", "squared", "inverse"]):
    for iname, inner in (("P", INNER), ("Y", ("scale", "sumY", "sumX", "px", "py"))):
        REPL["f_" + "".join(TAG[v] for v in order) + iname] = [(OLD, body("            ", order, inner))]
