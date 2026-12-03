"""Wave 50 (R1): fn_8045CA38: forms of each key term (ternary, if, inline helper, mask, product),
chosen per term for the first pair, the rest as they stand."""
import itertools
SCORE = ["fn_8045CA38"]
KEYS = [(16, 8), (18, 4), (14, 2), (12, 1)]
def L(o): return "*(u16 *)((u8 *)*left_argument + %d)" % o
def R(o): return "*(u16 *)((u8 *)*right_argument + %d)" % o
OLD = "".join("    left_value |= (%s > %s) ? %d : 0;\n    right_value |= (%s < %s) ? %d : 0;\n" % (L(o), R(o), b, L(o), R(o), b) for o, b in KEYS)
HELP = ("static inline s32 TriStripKeyBit(u32 a, u32 b, s32 bit) {\n    return (a > b) ? bit : 0;\n}\n"
        "static inline s32 TriStripKeyBit2(u32 a, u32 b, s32 bit) {\n    s32 r = 0;\n    if (a > b) {\n        r = bit;\n    }\n    return r;\n}\n\n")
ANCH = "s32 fn_8045CA38(u32 **left_argument, u32 **right_argument) {"
def term(var, a, c, b, form):
    if form == "t": return "    %s |= (%s > %s) ? %d : 0;\n" % (var, a, c, b)
    if form == "i": return "    if (%s > %s) {\n        %s |= %d;\n    }\n" % (a, c, var, b)
    if form == "h": return "    %s |= TriStripKeyBit(%s, %s, %d);\n" % (var, a, c, b)
    if form == "g": return "    %s |= TriStripKeyBit2(%s, %s, %d);\n" % (var, a, c, b)
    if form == "n": return "    %s |= -(%s > %s) & %d;\n" % (var, a, c, b)
    if form == "m": return "    %s |= (%s > %s) * %d;\n" % (var, a, c, b)
    if form == "s": return "    %s = %s | ((%s > %s) ? %d : 0);\n" % (var, var, a, c, b)
    if form == "x": return "    %s = ((%s > %s) ? %d : 0) | %s;\n" % (var, a, c, b, var)
FORMS = "tihgnmsx"
REPL = {}
for which in ("first", "all"):
    for lf in FORMS:
        for rf in FORMS:
            for order in ("lr", "rl"):
                s = ""
                for k, (o, b) in enumerate(KEYS):
                    if which == "first" and k > 0:
                        lff, rff = "t", "t"
                    else:
                        lff, rff = lf, rf
                    l = term("left_value", L(o), R(o), b, lff)
                    r = term("right_value", R(o), L(o), b, rff) if rff != "t" else "    right_value |= (%s < %s) ? %d : 0;\n" % (L(o), R(o), b)
                    s += l + r if (order == "lr" or (which == "first" and k > 0)) else r + l
                REPL["%s_%s%s_%s" % (which, lf, rf, order)] = [(OLD, s), (ANCH, HELP + ANCH)]
