"""Wave 59 (R3): fn_804754F4's depth-limit line written out as well (12 fewer @N numbers again),
every declaration order of its five locals with two orders of the corner block's."""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from RenderWare_Rt2dPath_W59R3g import body, TAG, STOPCALL
SCORE = ["fn_804754F4"]
REPL = {}
for order in itertools.permutations(["dx", "dy", "length", "squared", "inverse"]):
    for inner in (("scale", "sumY", "sumX", "px", "py"), ("scale", "py", "px", "sumX", "sumY")):
        tag = "".join(TAG[v] for v in order) + "_" + "".join(TAG[v] for v in inner)
        REPL["s_" + tag] = [(STOPCALL, body("        ", order, inner))]
