A = """    x = mv->x;
    y = mv->y;
    cx = x / 2;
    cy = y / 2;
    hy = x & 1;
    funcY = (void (*)(MpvMcArgs *))tY[y & 1][x & 1];
    funcC = (void (*)(MpvMcArgs *))tC[cy & 1][cx & 1];
    hc = (cx & 1) & set;
    hy &= set;
    offC = (cx >> 1) + (cy >> 1) * sC;
    offY = (x >> 1) + (y >> 1) * sY;
    offC += pos->offC;
    offY += pos->offY;
"""
XY = "    x = mv->x;\n    y = mv->y;\n"
OY = "    offY = (x >> 1) + (y >> 1) * sY;\n"
OC1 = "    cx = x / 2;\n    offC = cx >> 1;\n    cy = y / 2;\n    offC += (cy >> 1) * sC;\n"
OC2 = "    cx = x / 2;\n    offC = cx >> 1;\n    cy = y / 2;\n    offC = offC + (cy >> 1) * sC;\n"
OC3 = "    offC = ((x / 2) >> 1) + ((y / 2) >> 1) * sC;\n    cx = x / 2;\n    cy = y / 2;\n"
FN = """    hy = x & 1;
    funcY = (void (*)(MpvMcArgs *))tY[y & 1][x & 1];
    funcC = (void (*)(MpvMcArgs *))tC[cy & 1][cx & 1];
    hc = (cx & 1) & set;
    hy &= set;
"""
PP = "    offY += pos->offY;\n    offC += pos->offC;\n"
PP2 = "    offC += pos->offC;\n    offY += pos->offY;\n"
REPL = {
 "base": [],
 "a1": [(A, XY + OY + OC1 + FN + PP)],
 "a2": [(A, XY + OY + OC2 + FN + PP)],
 "a3": [(A, XY + OY + OC3 + FN + PP)],
 "a4": [(A, XY + OY + OC1 + FN + PP2)],
 "a5": [(A, XY + OY + OC3 + FN + PP2)],
}
SCORE = ["fn_803DF3A0"]
