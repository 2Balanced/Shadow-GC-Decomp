"""Wave 54 (C3): fn_803B90A4 AIFF_RD16B through a named u16/s32 local (kept by opt_propagation off)."""
SCORE = ["fn_803B90A4"]
DECL = "    u16 mant;\n"
N1 = "                *nch = AIFF_RD16B(p);\n"
N2 = "                *nbits = AIFF_RD16B(p + 6);\n"
REPL = {}
for t in ["u16", "s32", "u32", "s16", "int"]:
    REPL["hi_" + t] = [(DECL, DECL + "    %s hi;\n" % t),
        (N1, "                hi = p[1];\n                *nch = (hi << 8) | p[0];\n"),
        (N2, "                hi = p[7];\n                *nbits = (hi << 8) | p[6];\n")]
    REPL["hi2_" + t] = [(DECL, DECL + "    %s hi;\n" % t),
        (N1, "                hi = p[1];\n                *nch = p[0] | (hi << 8);\n"),
        (N2, "                hi = p[7];\n                *nbits = p[6] | (hi << 8);\n")]
    REPL["v_" + t] = [(DECL, DECL + "    %s v;\n" % t),
        (N1, "                v = p[1];\n                v <<= 8;\n                *nch = v | p[0];\n"),
        (N2, "                v = p[7];\n                v <<= 8;\n                *nbits = v | p[6];\n")]
for t in ["s32", "u32", "int", "s16"]:
    for o, (a, b) in {"a": ("((u16)hi << 8) | p[0]", "((u16)hi << 8) | p[6]"),
                      "b": ("p[0] | ((u16)hi << 8)", "p[6] | ((u16)hi << 8)"),
                      "c": ("((hi & 0xFFFF) << 8) | p[0]", "((hi & 0xFFFF) << 8) | p[6]")}.items():
        REPL["c%s_%s" % (o, t)] = [(DECL, DECL + "    %s hi;\n" % t),
            (N1, "                hi = p[1];\n                *nch = %s;\n" % a),
            (N2, "                hi = p[7];\n                *nbits = %s;\n" % b)]
for t in ["s32", "u32", "s16", "u16"]:
    for o, e in {"a": "((u16)hi << 8) | (lo & 0xFF)", "b": "(lo & 0xFF) | ((u16)hi << 8)",
                 "c": "((hi & 0xFFFF) << 8) | (lo & 0xFF)", "d": "(hi << 8) | lo",
                 "e": "((u16)hi << 8) | (u8)lo", "f": "(u16)((hi << 8) | lo)"}.items():
        for ordr in ["hl", "lh"]:
            def st(a, b, d, e=e, ordr=ordr):
                s = ["                hi = p[%d];\n" % a, "                lo = p[%d];\n" % b]
                if ordr == "lh":
                    s.reverse()
                return "".join(s) + "                *%s = %s;\n" % (d, e)
            REPL["d%s%s_%s" % (o, ordr, t)] = [(DECL, DECL + "    %s hi;\n    %s lo;\n" % (t, t)),
                (N1, st(1, 0, "nch")), (N2, st(7, 6, "nbits"))]
