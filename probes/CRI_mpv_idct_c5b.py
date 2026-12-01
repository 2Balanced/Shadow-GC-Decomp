OLD = """    MpvMbPos pos;
    s32 strideY = h->strideY;

    pos.offC = h->mbCol * 8 + h->mbRow * 8 * h->strideC;
    pos.offY = h->mbCol * 16 + h->mbRow * 16 * strideY;
    h->blocks[0].dst = h->bufU + pos.offC;
    h->blocks[1].dst = h->bufV + pos.offC;
    h->blocks[2].dst = h->bufY + pos.offY;
    h->blocks[3].dst = h->blocks[2].dst + 8;
    h->blocks[4].dst = h->blocks[2].dst + strideY * 8;
    h->blocks[5].dst = h->blocks[4].dst + 8;
"""
A = """    MpvMbPos pos;

    pos.offC = h->mbCol * 8 + h->mbRow * 8 * h->strideC;
    pos.offY = h->mbCol * 16 + h->mbRow * 16 * h->strideY;
    MPV_SET_BLOCKS(h, pos);
"""
B = """    s32 offC;
    s32 offY;

    offC = h->mbCol * 8 + h->mbRow * 8 * h->strideC;
    offY = h->mbCol * 16 + h->mbRow * 16 * h->strideY;
    h->blocks[0].dst = h->bufU + offC;
    h->blocks[1].dst = h->bufV + offC;
    h->blocks[2].dst = h->bufY + offY;
    h->blocks[3].dst = h->blocks[2].dst + 8;
    h->blocks[4].dst = h->blocks[2].dst + h->strideY * 8;
    h->blocks[5].dst = h->blocks[4].dst + 8;
"""
C = A.replace("    MPV_SET_BLOCKS(h, pos);\n", OLD[OLD.index("    h->blocks[0]"):].replace("strideY * 8", "h->strideY * 8"))
D = B.replace("    h->blocks[0]", "    {\n    MpvBlockDst *b_ = h->blocks;\n    h->blocks[0]").replace("h->blocks[", "b_[").replace("b_ = b_[", "b_ = h->blocks[") 
REPL = {"a": [(OLD, A)], "b": [(OLD, B)], "c": [(OLD, C)]}
SCORE = ["fn_803DF8FC"]
E = OLD.replace("    s32 strideY = h->strideY;\n", "    s32 strideY = h->strideY;\n    MpvBlockDst *b_;\n").replace("    h->blocks[0]", "    b_ = h->blocks;\n    h->blocks[0]")
E = E[:E.index("    h->blocks[0]")] + E[E.index("    h->blocks[0]"):].replace("h->blocks[", "b_[")
def mul(s, c, y):
    s = s.replace("h->mbRow * 8 * h->strideC", c)
    return s.replace("h->mbRow * 16 * strideY", y)
REPL = {
  "e": [(OLD, E)],
  "e1": [(OLD, mul(E, "h->strideC * (h->mbRow * 8)", "strideY * (h->mbRow * 16)"))],
  "e2": [(OLD, mul(E, "h->strideC * h->mbRow * 8", "strideY * h->mbRow * 16"))],
  "e3": [(OLD, mul(E, "h->mbRow * h->strideC * 8", "h->mbRow * strideY * 16"))],
  "e4": [(OLD, mul(E, "8 * h->mbRow * h->strideC", "16 * h->mbRow * strideY"))],
}
G = """    s32 row = h->mbRow;
    s32 sC = h->strideC;
    s32 col = h->mbCol;
    s32 sY = h->strideY;
    MpvBlockDst *b_;
    s32 offC;
    s32 offY;

    offC = (col << 3) + (row << 3) * sC;
    offY = (col << 4) + (row << 4) * sY;
    b_ = h->blocks;
    b_[0].dst = h->bufU + offC;
    b_[1].dst = h->bufV + offC;
    b_[2].dst = h->bufY + offY;
    b_[3].dst = b_[2].dst + 8;
    b_[4].dst = b_[2].dst + sY * 8;
    b_[5].dst = b_[4].dst + 8;
"""
G2 = G.replace("    MpvBlockDst *b_;\n    s32 offC;\n    s32 offY;\n", "    MpvBlockDst *b_;\n    MpvMbPos pos;\n").replace("offC = ", "pos.offC = ").replace("offY = ", "pos.offY = ").replace("+ offC;", "+ pos.offC;").replace("+ offY;", "+ pos.offY;")
G3 = G2.replace("    s32 sC = h->strideC;\n", "").replace("* sC;", "* h->strideC;")
G4 = G2.replace("    s32 row = h->mbRow;\n    s32 sC = h->strideC;\n    s32 col = h->mbCol;\n", "").replace("(col << 3) + (row << 3) * sC", "(h->mbCol << 3) + (h->mbRow << 3) * h->strideC").replace("(col << 4) + (row << 4)", "(h->mbCol << 4) + (h->mbRow << 4)")
REPL.update({"g": [(OLD, G)], "g2": [(OLD, G2)], "g3": [(OLD, G3)], "g4": [(OLD, G4)]})
def wrap(s, open_, close):
    i = s.index("    b_ = h->blocks;\n")
    return s[:i] + open_ + s[i:] + close
G5 = wrap(G4, "    do {\n", "    } while (0);\n")
G6 = wrap(G4.replace("    MpvBlockDst *b_;\n", ""), "    {\n    MpvBlockDst *b_;\n", "    }\n")
G7 = wrap(G4.replace("    MpvBlockDst *b_;\n", ""), "    do {\n    MpvBlockDst *b_;\n", "    } while (0);\n")
REPL.update({"g5": [(OLD, G5)], "g6": [(OLD, G6)], "g7": [(OLD, G7)]})
