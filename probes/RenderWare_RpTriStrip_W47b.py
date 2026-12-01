"""Wave 47 (r3): fn_8045CA38: comparison directions and statement forms of the eight key terms
(alloctrace: the left terms' results are low-index temporaries coloured last, retail has it the
other way round)."""
import itertools
SCORE = ["fn_8045CA38"]
KEYS = [(16, 8), (18, 4), (14, 2), (12, 1)]
def L(o): return "*(u16 *)((u8 *)*left_argument + %d)" % o
def R(o): return "*(u16 *)((u8 *)*right_argument + %d)" % o
OLD = "".join("    left_value |= (%s > %s) ? %d : 0;\n    right_value |= (%s < %s) ? %d : 0;\n" % (L(o), R(o), b, L(o), R(o), b) for o, b in KEYS)
def term(var, a, op, c, b, form):
    if form == "t":
        return "    %s |= (%s %s %s) ? %d : 0;\n" % (var, a, op, c, b)
    if form == "i":
        return "    if (%s %s %s) {\n        %s |= %d;\n    }\n" % (a, op, c, var, b)
    if form == "m":
        return "    %s |= (%s %s %s) * %d;\n" % (var, a, op, c, b)
REPL = {}
for ld in ("lr", "rl"):
    for rd in ("lr", "rl"):
        for form in ("t", "i"):
            for order in ("lr", "rl"):
                s = ""
                for o, b in KEYS:
                    lt = term("left_value", L(o), ">", R(o), b, form) if ld == "lr" else term("left_value", R(o), "<", L(o), b, form)
                    rt = term("right_value", L(o), "<", R(o), b, form) if rd == "lr" else term("right_value", R(o), ">", L(o), b, form)
                    s += lt + rt if order == "lr" else rt + lt
                REPL["%s_%s_%s_%s" % (ld, rd, form, order)] = [(OLD, s)]
# whole sums in one expression each
def chain(var, op, first):
    return "    %s |= %s;\n" % (var, " | ".join("((%s %s %s) ? %d : 0)" % (L(o), op, R(o), b) for o, b in KEYS))
REPL["chain_lr"] = [(OLD, chain("left_value", ">", 0) + chain("right_value", "<", 0))]
REPL["chain_rl"] = [(OLD, chain("right_value", "<", 0) + chain("left_value", ">", 0))]
DECL = "    s32 left_value = 0;\n    s32 right_value = 0;\n"
REPL["decl_rl"] = [(DECL, "    s32 right_value = 0;\n    s32 left_value = 0;\n")]
REPL["decl_rl_rl"] = [(DECL, "    s32 right_value = 0;\n    s32 left_value = 0;\n"), (OLD, "".join("    right_value |= (%s < %s) ? %d : 0;\n    left_value |= (%s > %s) ? %d : 0;\n" % (L(o), R(o), b, L(o), R(o), b) for o, b in KEYS))]
# the keys read into locals
LOC = "".join("    u16 l%d = %s;\n    u16 r%d = %s;\n" % (o, L(o), o, R(o)) for o, b in KEYS)
REPL["loc"] = [(OLD, "    {\n" + LOC.replace("    ", "        ") + "".join("        left_value |= (l%d > r%d) ? %d : 0;\n        right_value |= (l%d < r%d) ? %d : 0;\n" % (o, o, b, o, o, b) for o, b in KEYS) + "    }\n")]
