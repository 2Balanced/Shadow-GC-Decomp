"""Wave 53 (R4): fn_8048E300. Retail adds pos + size (pos first) but colours the position's
first word after the size (colsim): the size created ahead of the position loads while the
add keeps the position as first operand."""
SCORE = ["fn_8048E300"]
OLD = """    a0 = (1 << level) + pos[0] - box->col0[0];
    a1 = (1 << level) + pos[1] - box->col0[1];
    a2 = (1 << level) + pos[2] - box->col0[2];
    a3 = (1 << level) + pos[3] - box->col0[3];
"""
FN = """void fn_8048E300(rwPalQuantNode *node, s32 *pos, s32 level, const rwPalQuantBox *box,
                 u8 index) {
    s32 a0, a1, a2, a3;
"""
END = """            fn_8048E300(node->child[i], sub, level - 1, box, index);
        }
    }
}
"""
P = lambda s: s.replace("(1 << level)", "size")
BODY_PS = """    a0 = pos[0] + size - box->col0[0];
    a1 = pos[1] + size - box->col0[1];
    a2 = pos[2] + size - box->col0[2];
    a3 = pos[3] + size - box->col0[3];
"""
REPL = {"cur": []}
REPL["S1"] = [(FN, FN + "    s32 size;\n"), (OLD, "    size = 1 << level;\n" + BODY_PS)]
REPL["S1b"] = [(FN, FN.replace("    s32 a0, a1, a2, a3;\n", "    s32 size;\n    s32 a0, a1, a2, a3;\n")), (OLD, "    size = 1 << level;\n" + BODY_PS)]
REPL["S2"] = [(OLD, "    {\n        s32 size = 1 << level;\n" + BODY_PS.replace("    a", "        a") + "    }\n")]
REPL["S3"] = [(OLD, "    a3 = 1 << level;\n" + BODY_PS.replace("size", "a3"))]
REPL["S3p"] = REPL["S3"] + [(FN, "#pragma opt_lifetimes off\n" + FN), (END, END + "#pragma opt_lifetimes reset\n")]
REPL["S1p"] = REPL["S1"] + [(FN, "#pragma opt_lifetimes off\n" + FN), (END, END + "#pragma opt_lifetimes reset\n")]
REPL["S5"] = [(OLD, OLD.replace("(1 << level) + pos[0]", "pos[0] + (1 << level)").replace("(1 << level) + pos[1]", "pos[1] + (1 << level)").replace("(1 << level) + pos[2]", "pos[2] + (1 << level)").replace("(1 << level) + pos[3]", "pos[3] + (1 << level)"))]
REPL["S6"] = [(OLD, "    a0 = 1 << level;\n" + BODY_PS.replace("size", "a0").replace("    a0 = pos[0] + a0", "    a0 = pos[0] + a0"))]
REPL["S7"] = [(OLD, "    a0 = 1 << level;\n    a1 = pos[1] + a0 - box->col0[1];\n    a2 = pos[2] + a0 - box->col0[2];\n    a3 = pos[3] + a0 - box->col0[3];\n    a0 = pos[0] + a0 - box->col0[0];\n")]
REPL["S8"] = [(OLD, "    a0 = 1 << level;\n    a0 = pos[0] + a0 - box->col0[0];\n    a1 = pos[1] + (1 << level) - box->col0[1];\n    a2 = pos[2] + (1 << level) - box->col0[2];\n    a3 = pos[3] + (1 << level) - box->col0[3];\n")]

S5 = REPL["S5"][0][1]
L1 = [l + "\n" for l in S5.rstrip("\n").split("\n")]
SEC = ["    a0 = pos[0] - box->col1[0];\n", "    a1 = pos[1] - box->col1[1];\n", "    a2 = pos[2] - box->col1[2];\n", "    a3 = pos[3] - box->col1[3];\n"]
SECOLD = "".join(SEC)
def first(order): return "".join(L1[i] for i in order)
def second(order): return "".join(SEC[i] for i in order)
for nm, fo, so in [("T1", (0,1,2,3), (1,2,3,0)), ("T2", (1,2,3,0), (0,1,2,3)), ("T3", (1,2,3,0), (1,2,3,0)),
                   ("T4", (0,1,2,3), (3,2,1,0)), ("T5", (3,2,1,0), (0,1,2,3)), ("T6", (3,2,1,0), (3,2,1,0)),
                   ("T7", (0,1,2,3), (1,0,2,3)), ("T8", (1,0,2,3), (0,1,2,3))]:
    REPL[nm] = [(OLD, first(fo)), (SECOLD, second(so))]

INL = """static inline s32 PalQuantPosWord(const s32 *pos) {
    s32 p;

    p = pos[0];
    return p;
}

"""
INL2 = """static inline s32 PalQuantPosWord(const s32 *pos) {
    return pos[0];
}

"""
F0 = "    a0 = pos[0] + (1 << level) - box->col0[0];\n"
S0 = "    a0 = pos[0] - box->col1[0];\n"
for nm, inl in (("U", INL), ("V", INL2)):
    REPL[nm + "1"] = [(OLD, S5.replace(F0, F0.replace("pos[0]", "PalQuantPosWord(pos)"))), ("/* Gives every leaf of a box", inl + "/* Gives every leaf of a box")]
    REPL[nm + "2"] = REPL[nm + "1"] + [(S0, S0.replace("pos[0]", "PalQuantPosWord(pos)"))]
    REPL[nm + "3"] = [(OLD, S5), (S0, S0.replace("pos[0]", "PalQuantPosWord(pos)")), ("/* Gives every leaf of a box", inl + "/* Gives every leaf of a box")]

SECIF = "    if (a0 >= 0 || a1 >= 0 || a2 >= 0 || a3 >= 0) {\n"
B = SECOLD.replace("    a", "    b")
for nm, decl in (("W1", "    s32 a0, a1, a2, a3;\n    s32 b0, b1, b2, b3;\n"), ("W2", "    s32 b0, b1, b2, b3;\n    s32 a0, a1, a2, a3;\n"),
                 ("W3", "    s32 a0, b0, a1, b1, a2, b2, a3, b3;\n")):
    for base, rep in (("U", REPL["U2"]), ("S", REPL["S5"]), ("c", [])):
        REPL[nm + base] = rep + [(FN, FN.replace("    s32 a0, a1, a2, a3;\n", decl)), (SECOLD, B), (SECIF, SECIF.replace("a", "b"))]
