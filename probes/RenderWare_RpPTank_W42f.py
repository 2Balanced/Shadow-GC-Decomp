"""Wave 42, RenderWare/RpPTank.c: fn_804480C8 (create), declaration order x store order."""
import itertools
SCORE = ["fn_804480C8"]
NL = chr(10)
I = "        "
D = {"u": "R1V2d uvs[4] = {{0.0f, 0.0f}, {0.0f, 1.0f}, {1.0f, 1.0f}, {1.0f, 0.0f}};",
     "p": "R1V2d pivot = {0.0f, 0.0f};", "s": "R1V2d size = {1.0f, 1.0f};", "c": "R1RGBA colour = {0, 0, 0, 255};"}
CURD = "".join(I + D[c] + NL for c in "spcu")
ST = {"p": I + "tank->m_constPivot = pivot;" + NL, "s": I + "tank->m_constSize = size;" + NL, "r": I + "tank->m_constRotate = 0.0f;" + NL}
CURS = ST["p"] + ST["s"] + ST["r"]
REPL = {"base": []}
for d in itertools.permutations("spcu"):
    for st in ("psr", "srp", "prs", "spr"):
        REPL["".join(d) + "_" + st] = [(CURD, "".join(I + D[c] + NL for c in d)), (CURS, "".join(ST[c] for c in st))]
