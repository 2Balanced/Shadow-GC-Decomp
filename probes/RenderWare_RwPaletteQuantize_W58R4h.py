# Wave 58 R4: fn_8048EB24 at 10 rows (W58R4g w2: colour non-const, strength reduction on, the
# shift's level - 1 cast, the test spelled 0 < level); the rest is the float registers of its
# expansion of fn_8048D8A8 (the weight f7 where ours takes f5): fn_8048D8A8's declarations.
ns = {}
exec(open(__file__.replace("W58R4h", "W58R4g")).read(), ns)
SCORE = ["fn_8048EB24", "fn_8048D8A8", "fn_8048E47C", "fn_8048FAB0", "fn_8048F5D0", "fn_8048F1E4", "fn_8048DEB0", "fn_8048E300", "fn_8048F4B4", "fn_804900D4", "fn_8048DBEC"]
W2 = ns["REPL"]["w2"]
_D = "    RwRGBAReal c;\n    f32 weight;\n\n    leaf->var -="
REPL = {"w2": W2,
        "wc": W2 + [(_D, "    f32 weight;\n    RwRGBAReal c;\n\n    leaf->var -=")],
        "wc1": W2 + [(_D, "    RwRGBAReal c;\n\n    leaf->var -="), ("    weight = leaf->weight;\n    c.red *= weight;\n    c.green *= weight;\n    c.blue *= weight;\n    c.alpha *= weight;\n",
                                                               "    c.red *= leaf->weight;\n    c.green *= leaf->weight;\n    c.blue *= leaf->weight;\n    c.alpha *= leaf->weight;\n")],
        }
_X = REPL["wc1"]
_S6 = "                s32 shift = (s32)(level - 1) + (8 - palQuantDepth);\n"
for _n, _e in (("x1", "level - 1U + (8 - palQuantDepth)"), ("x4", "(level - 1) + (8U - palQuantDepth)"),
               ("x3", "level - 1 + (8 - (u32)palQuantDepth)")):
    REPL[_n] = _X + [(_S6, "                s32 shift = %s;\n" % _e)]
REPL["xu"] = _X + [(_S6, "                s32 shift = level - 1 + (8 - palQuantDepth);\n"),
                   ("static s32 palQuantDepth = 6;", "static u32 palQuantDepth = 6;")]
