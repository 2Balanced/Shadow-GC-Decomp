# Wave 58 R4: fn_8048EB24 (116 rows): retail reloads the colour's channels every iteration (ours
# hoists them: the const lever), adds a hoisted level - 1 to the shift and walks the child array
# with a pointer (strength reduction), the pragma and the shift's spelling.
import itertools as _it
SCORE = ["fn_8048EB24"]
SIG = [("rwPalQuantNode *fn_8048EB24(rwPalQuantNode *node, const RwRGBA *color, s32 level) {",
        "rwPalQuantNode *fn_8048EB24(rwPalQuantNode *node, RwRGBA *color, s32 level) {")]
PRAG = [("#pragma opt_strength_reduction off\nrwPalQuantNode *fn_8048EB24", "rwPalQuantNode *fn_8048EB24"),
        ("}\n#pragma opt_strength_reduction reset\n", "}\n")]
_SH = "                s32 shift = level - 1 + (8 - palQuantDepth);\n"
SH = {"s1": [],
      "s2": [(_SH, "                s32 shift = (8 - palQuantDepth) + (level - 1);\n")],
      "s3": [(_SH, "                s32 shift = (level - 1) + 8 - palQuantDepth;\n")],
      "s4": [(_SH, "                s32 shift = level + (7 - palQuantDepth);\n")],
      "s5": [(_SH, "                s32 shift = level - 1 - palQuantDepth + 8;\n")]}
REPL = {}
for nc, pr, sh in _it.product((0, 1), (0, 1), SH):
    REPL["%s%s_%s" % ("nc" if nc else "c", "_sr" if pr else "", sh)] = (SIG if nc else []) + (PRAG if pr else []) + SH[sh]
# The level below as a local (the shift's operand hoisted, the call's and the test's recomputed).
_BASE = SIG + PRAG
_IF = "        if (level > 0) {\n            s32 i;\n\n"
_CALL = "                child = fn_8048EB24(node->child[i], &sub, level - 1);\n"
REPL["t1"] = _BASE + [(_IF, "        if (level > 0) {\n            s32 sublevel = level - 1;\n            s32 i;\n\n"),
                      (_SH, "                s32 shift = sublevel + (8 - palQuantDepth);\n")]
REPL["t2"] = REPL["t1"] + [(_CALL, "                child = fn_8048EB24(node->child[i], &sub, sublevel);\n")]
REPL["t3"] = _BASE + [(_IF, "        if (level > 0) {\n            s32 i;\n            s32 sublevel = level - 1;\n\n"),
                      (_SH, "                s32 shift = sublevel + (8 - palQuantDepth);\n")]
REPL["t4"] = _BASE + [(_SH, "                s32 shift = 8 - palQuantDepth + level - 1;\n")]
REPL["t5"] = _BASE + [(_SH, "                s32 shift = (8 - palQuantDepth) + level - 1;\n")]
REPL["t6"] = _BASE + [(_SH, "                s32 shift;\n                s32 sub1 = level - 1;\n\n                shift = sub1 + (8 - palQuantDepth);\n")]
_TOP = "    rwPalQuantNode *result = NULL;\n\n    if (node) {\n"
REPL["t7"] = _BASE + [(_TOP, "    rwPalQuantNode *result = NULL;\n    s32 sublevel = level - 1;\n\n    if (node) {\n"),
                      (_SH, "                s32 shift = sublevel + (8 - palQuantDepth);\n")]
REPL["t8"] = _BASE + [(_SH, "                s32 shift = 8 - palQuantDepth;\n"),
                      ("(((i >> 3) & 1) << shift)", "(((i >> 3) & 1) << (level - 1 + shift))"),
                      ("(((i >> 2) & 1) << shift)", "(((i >> 2) & 1) << (level - 1 + shift))"),
                      ("(((i >> 1) & 1) << shift)", "(((i >> 1) & 1) << (level - 1 + shift))"),
                      ("((i & 1) << shift)", "((i & 1) << (level - 1 + shift))")]
REPL["t9"] = _BASE + [(_SH, "                s32 shift = 8 - palQuantDepth;\n"),
                      ("(((i >> 3) & 1) << shift)", "(((i >> 3) & 1) << ((level - 1) + shift))"),
                      ("(((i >> 2) & 1) << shift)", "(((i >> 2) & 1) << ((level - 1) + shift))"),
                      ("(((i >> 1) & 1) << shift)", "(((i >> 1) & 1) << ((level - 1) + shift))"),
                      ("((i & 1) << shift)", "((i & 1) << ((level - 1) + shift))")]
REPL["t10"] = _BASE + [(_SH, "                s32 shift = --level + (8 - palQuantDepth);\n                level++;\n")]
# Types in the shift (an unsigned or converted operand is not CSE'd with the call's level - 1).
for _n, _e in (("u1", "level - 1U + (8 - palQuantDepth)"), ("u2", "(u32)(level - 1) + (8 - palQuantDepth)"),
               ("u3", "level - 1 + (8 - (u32)palQuantDepth)"), ("u4", "(level - 1) + (8U - palQuantDepth)"),
               ("u5", "(u8)(level - 1) + (8 - palQuantDepth)"), ("u6", "(s32)(level - 1) + (8 - palQuantDepth)"),
               ("u7", "(level - 1) + (u8)(8 - palQuantDepth)"), ("u8", "(u32)(level - 1) + (u32)(8 - palQuantDepth)")):
    REPL[_n] = _BASE + [(_SH, "                s32 shift = %s;\n" % _e)]
    REPL[_n + "w"] = _BASE + [(_SH, "                u32 shift = %s;\n" % _e)]
for _n, _e in (("v1", "(u32)level - 1 + (8 - palQuantDepth)"), ("v2", "level + -1 + (8 - palQuantDepth)"),
               ("v3", "(s32)(level - 1U) + (8 - palQuantDepth)"), ("v4", "(level - 1) + (8 - palQuantDepth)"),
               ("v5", "(s32)level - 1 + (s32)(8 - palQuantDepth)")):
    REPL[_n] = _BASE + [(_SH, "                s32 shift = %s;\n" % _e)]
_T = "        if (level > 0) {\n"
for _n, _t in (("w1", "        if (level >= 1) {\n"), ("w2", "        if (0 < level) {\n"), ("w3", "        if (level != 0) {\n")):
    REPL[_n] = _BASE + [(_SH, "                s32 shift = (s32)(level - 1) + (8 - palQuantDepth);\n"), (_T, _t)]
