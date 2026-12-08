# Wave 58 (C4): fn_803CEA60: does the optimizer stop folding the pan setters when the function grows
# (a pass budget)? Extra inline expansions before the setters (diagnostic only).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
C = "    fn_803CDD00(hn, 48000);\n"
assert SRC.count(C) == 1
REPL = {}
for n in (2, 4, 8, 16):
    REPL["dd%d" % n] = [(C, C * n)]
SCORE = ["fn_803CEA60"]
