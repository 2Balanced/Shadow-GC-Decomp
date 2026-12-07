"""Wave 56 (R5): fn_80466194 declaration orders found by build/t/perm.py (colsim's model with every
declared local renumbered); ORDERS env var: ';'-separated orders (names as in the source)."""
import os
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("    total = streams * vertices;", a)
DECLS = src[src.index("{\n", a) + 2:b]
TYPES = {}
for line in DECLS.splitlines():
    t, n = line.strip().rstrip(";").rsplit(None, 1)
    while n.startswith("*"):
        t += " *"; n = n[1:]
    TYPES[n] = line + "\n"
REPL = {}
for k, order in enumerate(os.environ.get("ORDERS", "").split(";")):
    if order.strip():
        names = order.split()
        assert sorted(names) == sorted(TYPES), (names, sorted(TYPES))
        REPL["o%02d" % k] = [(DECLS, "".join(TYPES[n] for n in names))]
