A = """    x = mv->x;
    y = mv->y;
    cx = x / 2;
    cy = y / 2;
    hy = x & 1;
    funcY = (void (*)(MpvMcArgs *))tY[y & 1][x & 1];
    funcC = (void (*)(MpvMcArgs *))tC[cy & 1][cx & 1];
    hc = (cx & 1) & set;
    hy &= set;
    offC = pos->offC + ((cx >> 1) + (cy >> 1) * sC);
    offY = pos->offY + ((x >> 1) + (y >> 1) * sY);
"""
XY = "    x = mv->x;\n    y = mv->y;\n"
OY = "    offY = pos->offY + ((x >> 1) + (y >> 1) * sY);\n"
OC = "    offC = pos->offC + ((cx >> 1) + (cy >> 1) * sC);\n"
rest = A[len(XY):].replace(OY, "")
REPL = {
 "y1": [(A, XY + OY + rest)],
 "y2": [(A, XY + "    cx = x / 2;\n    cy = y / 2;\n" + OY + rest.replace("    cx = x / 2;\n    cy = y / 2;\n", ""))],
 "y3": [(A, XY + "    offY = (x >> 1) + (y >> 1) * sY;\n" + rest.replace(OC, OC + "    offY = pos->offY + offY;\n"))],
 "y4": [(A, XY + "    offY = (x >> 1) + (y >> 1) * sY;\n    cx = x / 2;\n    cy = y / 2;\n    offC = (cx >> 1) + (cy >> 1) * sC;\n" + rest.replace("    cx = x / 2;\n    cy = y / 2;\n", "").replace(OC, "    offC = pos->offC + offC;\n    offY = pos->offY + offY;\n"))],
 "y5": [(A, XY + "    cx = x / 2;\n    cy = y / 2;\n" + OY + OC + rest.replace("    cx = x / 2;\n    cy = y / 2;\n", "").replace(OC, ""))],
 "y6": [(A, XY + OY + OC.replace("((cx >> 1) + (cy >> 1) * sC)", "(((x / 2) >> 1) + ((y / 2) >> 1) * sC)") + rest.replace(OC, ""))],
}
SCORE = ["fn_803DF3A0"]
