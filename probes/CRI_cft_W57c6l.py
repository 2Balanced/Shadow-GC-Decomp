# Wave 57 (C6): @N bookkeeping. Retail's 1.0f (fn_8040A4A8) is @108, ours @113: which function
# before it uses 5 temporaries more than retail's? Each variant empties one body.
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
def body(name):
    a = re.search(r"void " + name + r"\([^;{]*\) \{" + "\n", SRC).start()
    b = SRC.index("{\n", a) + 2
    e = SRC.index("\n}\n", a) + 1
    return SRC[b:e]
REPL = {"base": []}
for f in ["cft_bss_order", "fn_80409E1C", "fn_8040A044", "fn_8040A0E0", "fn_8040A30C"]:
    REPL["E_" + f] = [(body(f), "")]
SCORE = ["fn_8040A4A8"]
