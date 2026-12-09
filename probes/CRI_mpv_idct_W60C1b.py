# Wave 60 C1: fn_803DF3A0, statement orders from the build-local model anneal (build/t/gann.py: pass-0
# order and temp numbering by statement group, scored against retail's colours on the n1 IR).
# Groups: 0 pos->offC, 1 pos->offY, 2 offY = (x>>1)+(y>>1)*sY, 3 cx = x/2, 4 cy = y/2,
# 5 offC = t + (cy>>1)*sC, 6 offY = pos->offY + offY, 7 funcY, 8 funcC, 9 offC = pos->offC + offC.
# Rows and colour-wrong counts are in the notes at the end of this file.
_t = open("src/CRI/mpv_idct.c", encoding="utf-8").read().replace("\r\n", "\n")
_a = _t.index("#pragma opt_propagation off\n#pragma opt_lifetimes off\nvoid fn_803DF3A0(")
_b = _t.index("#pragma opt_lifetimes reset\n", _a) + len("#pragma opt_lifetimes reset\n")
CUR = _t[_a:_b]
SCORE = ["fn_803DF3A0"]

_MID_CUR = """    x = mv->x;
    y = mv->y;
    hy = x & 1;
    hy &= set;
    offY = (x >> 1) + (y >> 1) * sY;
    cx = x / 2;
    t = cx >> 1;
    cy = y / 2;
    offC = t + (cy >> 1) * sC;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];
    hc = cx & 1;
    hc &= set;
    offY = pos->offY + offY;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];
    offC = pos->offC + offC;
"""
assert _MID_CUR in CUR

def M(mid):
    return [(_MID_CUR, mid)]

# perm 0 1 2 7 3 4 5 8 9 6 (model: 1 wrong, (x & 1) << 2 in r11 for r12)
G1 = """    x = mv->x;
    y = mv->y;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    hy &= set;
    cx = x / 2;
    t = cx >> 1;
    cy = y / 2;
    offC = t + (cy >> 1) * sC;
    hc = cx & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][hc];
    hc &= set;
    offC = pos->offC + offC;
    offY = pos->offY + offY;
"""
REPL = {
    "cur": [],
    "g1": M(G1),
}

# Wave 60 C1 measured:
#   cur 39 rows, 21 of 68 wrong
#   g1  51 rows, 21 of 66 wrong.  The free-order model said 1 wrong, but the real pass-0 scheduler does
#       not produce that order.  build/t/sim.py now simulates the pass-0 scheduler exactly (all three
#       traces cur, n1 and g1 reproduce; the gekko machine model behaves as MachineInfo 0x5D5B68:
#       IU1 + IU2, mullw IU1 only, 6-entry completion ring, mtctr serialising), and build/t/pipe.py
#       predicts n1 20 wrong and g1 21 wrong, as measured.
