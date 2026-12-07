"""Wave 57 (R4): fn_80471A54 shapes on the matched source, scored on rows and checked for @N
numbering with build/t/numprobe.py (retail: METRICS2's constants @433/@434, METRICS3's first @519)."""
SCORE = ["fn_80471A54"]
REPL = {"cur": []}
TOPV = [("                    s32 start = 0;\n", "                    s32 start = 0;\n                    f32 top = (2.5f + (f32)row) * invHeight;\n"),
        ("glyph->rect[1] = (2.5f + (f32)row) * invHeight;", "glyph->rect[1] = top;")]
BOTR = [("                                s32 bottom = row + cellHeight;\n\n", ""), ("                    s32 start = 0;\n", "                    s32 start = 0;\n                    s32 bottom = row + cellHeight;\n")]
REPL["topv"] = TOPV
REPL["botr"] = BOTR
REPL["topv_botr"] = TOPV + BOTR
exec(open("build/t/nv2.py").read().replace("variants[", "REPL["))
