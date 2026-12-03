L0 = "    for (i = 0; i < 9; i++) {\n        tbl[i] = 0;\n    }\n"
ANCH = "/* The Z table: 0 below index 9"
def inl(t, body="tbl[k] = 0;"):
    return "static inline void sfxz_Clear(unsigned long *tbl) {\n    %s k;\n    for (k = 0; k < 9; k++) {\n        %s\n    }\n}\n\n" % (t, body)
REPL = {}
for t in ["long", "int", "unsigned long", "short"]:
    REPL["c_" + t.replace(" ", "_")] = [(ANCH, inl(t) + ANCH), (L0, "    sfxz_Clear(tbl);\n")]
REPL["blk"] = [(L0, "    {\n        long k;\n        for (k = 0; k < 9; k++) {\n            tbl[k] = 0;\n        }\n    }\n")]
REPL["fillv"] = [(ANCH, "static inline void sfxz_Fill(unsigned long *tbl, unsigned long v) {\n    long k;\n    for (k = 0; k < 9; k++) {\n        tbl[k] = v;\n    }\n}\n\n" + ANCH), (L0, "    sfxz_Fill(tbl, 0);\n")]
SCORE = ["fn_803D22F4", "fn_803D1C04"]
