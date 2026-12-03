"""Wave 50 (R1): fn_8045CA38: per-pair statement order and comparison direction of the eight key
terms (colsim: the first pair's left result must be numbered after the right one's)."""
import itertools
SCORE = ["fn_8045CA38"]
KEYS = [(16, 8), (18, 4), (14, 2), (12, 1)]
def L(o): return "*(u16 *)((u8 *)*left_argument + %d)" % o
def R(o): return "*(u16 *)((u8 *)*right_argument + %d)" % o
OLD = "".join("    left_value |= (%s > %s) ? %d : 0;\n    right_value |= (%s < %s) ? %d : 0;\n" % (L(o), R(o), b, L(o), R(o), b) for o, b in KEYS)
def lt(o, b, d): return "    left_value |= (%s > %s) ? %d : 0;\n" % (L(o), R(o), b) if d == 0 else "    left_value |= (%s < %s) ? %d : 0;\n" % (R(o), L(o), b)
def rt(o, b, d): return "    right_value |= (%s < %s) ? %d : 0;\n" % (L(o), R(o), b) if d == 0 else "    right_value |= (%s > %s) ? %d : 0;\n" % (R(o), L(o), b)
REPL = {}
for combo in itertools.product(range(8), repeat=4):
    s = ""
    for (o, b), c in zip(KEYS, combo):
        order, ld, rd = c & 1, (c >> 1) & 1, (c >> 2) & 1
        s += (lt(o, b, ld) + rt(o, b, rd)) if order == 0 else (rt(o, b, rd) + lt(o, b, ld))
    REPL["c" + "".join(map(str, combo))] = [(OLD, s)]
