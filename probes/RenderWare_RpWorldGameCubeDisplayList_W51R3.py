"""Wave 51 (R3): the back end's unroll limit (ppc_unroll_instructions_limit) on the display-list file."""
import os
SCORE = ["fn_8046D8C8", "fn_8046DA24", "fn_8046E3E0", "fn_8046E594"]
_s = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldGameCubeDisplayList.c"), encoding="utf-8").read().replace("\r\n", "\n")
INC = [l for l in _s.split("\n") if l.startswith("#include")][-1] + "\n"
REPL = {"base": []}
for n in (16, 32, 48, 100, 128, 200):
    REPL["ui%d" % n] = [(INC, INC + "#pragma ppc_unroll_instructions_limit %d\n" % n)]
