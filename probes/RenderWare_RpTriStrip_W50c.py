"""Wave 50 (R1): fn_8045CA38: the first pair's right term through an inline helper (4 rows,
W50b); directions of the left term and of the helper's comparison, the key loads' order."""
SCORE = ["fn_8045CA38"]
KEYS = [(16, 8), (18, 4), (14, 2), (12, 1)]
def L(o): return "*(u16 *)((u8 *)*left_argument + %d)" % o
def R(o): return "*(u16 *)((u8 *)*right_argument + %d)" % o
OLD = "".join("    left_value |= (%s > %s) ? %d : 0;\n    right_value |= (%s < %s) ? %d : 0;\n" % (L(o), R(o), b, L(o), R(o), b) for o, b in KEYS)
REST = "".join("    left_value |= (%s > %s) ? %d : 0;\n    right_value |= (%s < %s) ? %d : 0;\n" % (L(o), R(o), b, L(o), R(o), b) for o, b in KEYS[1:])
HELP = ("static inline s32 TriStripKeyMore(u32 a, u32 b, s32 bit) {\n    return (a > b) ? bit : 0;\n}\n"
        "static inline s32 TriStripKeyLess(u32 a, u32 b, s32 bit) {\n    return (a < b) ? bit : 0;\n}\n"
        "static inline s32 TriStripKeyMoreU16(u16 a, u16 b, s32 bit) {\n    return (a > b) ? bit : 0;\n}\n"
        "static inline s32 TriStripKeyLessU16(u16 a, u16 b, s32 bit) {\n    return (a < b) ? bit : 0;\n}\n\n")
ANCH = "s32 fn_8045CA38(u32 **left_argument, u32 **right_argument) {"
lefts = {"lgt": "    left_value |= (%s > %s) ? 8 : 0;\n" % (L(16), R(16)),
         "llt": "    left_value |= (%s < %s) ? 8 : 0;\n" % (R(16), L(16))}
rights = {"mRL": "    right_value |= TriStripKeyMore(%s, %s, 8);\n" % (R(16), L(16)),
          "lLR": "    right_value |= TriStripKeyLess(%s, %s, 8);\n" % (L(16), R(16)),
          "MRL": "    right_value |= TriStripKeyMoreU16(%s, %s, 8);\n" % (R(16), L(16)),
          "XLR": "    right_value |= TriStripKeyLessU16(%s, %s, 8);\n" % (L(16), R(16))}
REPL = {}
for ln, l in lefts.items():
    for rn, r in rights.items():
        REPL[ln + "_" + rn] = [(OLD, l + r + REST), (ANCH, HELP + ANCH)]
        # keys read into block locals first
        for lo in ("lr", "rl"):
            a, b = ("u32 a = %s;\n    u32 b = %s;\n" % (L(16), R(16))) if lo == "lr" else ("u32 b = %s;\n    u32 a = %s;\n" % (R(16), L(16))), ""
            l2 = l.replace(L(16), "a").replace(R(16), "b")
            r2 = r.replace(L(16), "a").replace(R(16), "b")
            REPL[ln + "_" + rn + "_loc" + lo] = [(OLD, "    {\n    " + a + l2 + r2 + "    }\n" + REST), (ANCH, HELP + ANCH)]
