"""Wave 57 (R3): fn_8049572C at other optimization levels (wave 56's lever) around the function."""
SCORE = ["fn_8049572C"]
FN = "void fn_8049572C(u8 *dst"
END = """/* Converts a texture in GX's tiled layout back into a linear image: the reverse of fn_8049572C,"""
REPL = {}
for lv in (1, 2, 3):
    REPL["lv%d" % lv] = [(FN, "#pragma optimization_level %d\n" % lv + FN),
                         (END, "#pragma optimization_level reset\n" + END)]
