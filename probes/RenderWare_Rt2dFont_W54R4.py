"""Wave 54 (R4): fn_80471300 (2 rows: the globals' lis takes r3, retail r4): a second name for the
font kept by opt_propagation off (the count load off the copy's critical path), dead stores kept
by opt_dead_assignments off (block rescheduled after allocation)."""
SCORE = ["fn_80471300"]
import re as _re
_s = open("src/RenderWare/Rt2dFont.c").read()
OLD = _re.search(r"Rt2dFont \*fn_80471300\(Rt2dFont \*font\) \{\n.*?\n}\n", _s, _re.S).group(0)
REPL = {}
H = "Rt2dFont *fn_80471300(Rt2dFont *font) {\n"
A = OLD.replace(H, "Rt2dFont *fn_80471300(Rt2dFont *fontIn) {\n    Rt2dFont *font = fontIn;\n").replace("    for (i = 0; i < font->glyphCount; i++) {\n        s32 code = codes[i];", "    for (i = 0; i < fontIn->glyphCount; i++) {\n        s32 code = codes[i];")
for pn, pre, post in (("pp", "#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"),
                      ("da", "#pragma opt_dead_assignments off\n", "#pragma opt_dead_assignments reset\n"),
                      ("ppda", "#pragma opt_propagation off\n#pragma opt_dead_assignments off\n", "#pragma opt_propagation reset\n#pragma opt_dead_assignments reset\n")):
    REPL["A_" + pn] = [(OLD, pre + A + post)]
    REPL["T_" + pn] = [(OLD, pre + OLD.replace("    s16 *table;\n", "    s16 *table = NULL;\n") + post)]
    REPL["G_" + pn] = [(OLD, pre + OLD.replace("    Rt2dGlobals *globals;\n", "    Rt2dGlobals *globals = NULL;\n") + post)]
    REPL["I_" + pn] = [(OLD, pre + OLD.replace("    s32 i;\n", "    s32 i = 0;\n") + post)]
