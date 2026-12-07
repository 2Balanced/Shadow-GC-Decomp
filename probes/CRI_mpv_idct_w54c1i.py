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
assert True
XY = "    x = mv->x;\n    y = mv->y;\n"
MID = """    cx = x / 2;
    cy = y / 2;
    hy = x & 1;
    funcY = (void (*)(MpvMcArgs *))tY[y & 1][x & 1];
    funcC = (void (*)(MpvMcArgs *))tC[cy & 1][cx & 1];
    hc = (cx & 1) & set;
    hy &= set;
"""
OC = "    offC = (cx >> 1) + (cy >> 1) * sC;\n"
OY = "    offY = (x >> 1) + (y >> 1) * sY;\n"
PC = "    offC = pos->offC + offC;\n"
PY = "    offY = pos->offY + offY;\n"
PC2 = "    offC += pos->offC;\n"
PY2 = "    offY += pos->offY;\n"
REPL = {
 "o1": [(A, XY + MID + OC + OY + PC + PY)],
 "o2": [(A, XY + MID + OC + PC + OY + PY)],
 "o3": [(A, XY + OY + MID + OC + PC + PY)],
 "o4": [(A, XY + OY + MID + OC + PY + PC)],
 "o5": [(A, XY + MID + OY + OC + PY + PC)],
 "o6": [(A, XY + MID + OC + OY + PC2 + PY2)],
 "o7": [(A, XY + OY + MID + OC + PC2 + PY2)],
 "o8": [(A, XY + MID + OY + PY + OC + PC)],
 "o9": [(A, XY + OY + PY + MID + OC + PC)],
}
SCORE = ["fn_803DF3A0"]
