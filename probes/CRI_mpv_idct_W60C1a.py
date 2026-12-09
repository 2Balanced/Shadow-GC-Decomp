# Wave 60 C1: fn_803DF3A0 from the wave 56-59 source (39 rows).  Alias-object levers (wave 59 G5:
# a pointer-to-const parameter gets an alias object of its own; char * aliases everything) on the
# parameters, and the tables indexed through hy/hc (wave 56's n1 form, which puts x & 1 and cx & 1
# in hy's and hc's own nodes as retail's colours imply).  Rows and colour-wrong counts (build/t
# dataflow match) are in the wave 60 notes at the end of this file.
_t = open("src/CRI/mpv_idct.c", encoding="utf-8").read().replace("\r\n", "\n")
_a = _t.index("#pragma opt_propagation off\n#pragma opt_lifetimes off\nvoid fn_803DF3A0(")
_b = _t.index("#pragma opt_lifetimes reset\n", _a) + len("#pragma opt_lifetimes reset\n")
CUR = _t[_a:_b]
SCORE = ["fn_803DF3A0"]
PROTO = "void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv)"

def P(new):
    return [(PROTO + ";", new + ";"), (PROTO + " {", new + " {")]

# n1: the tables indexed through hy/hc before the & set (wave 56/57).
N1 = [("    hy = x & 1;\n    hy &= set;\n", "    hy = x & 1;\n"),
      ("    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];\n",
       "    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];\n    hy &= set;\n"),
      ("    hc = cx & 1;\n    hc &= set;\n", "    hc = cx & 1;\n"),
      ("    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];\n",
       "    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][hc];\n    hc &= set;\n")]

REPL = {
    "cur": [],
    "n1x": N1,
    "cref": P(PROTO.replace("MpvPlanes *ref", "const MpvPlanes *ref")),
    "cmv": P(PROTO.replace("MpvMotion *mv", "const MpvMotion *mv")),
    "cboth": P(PROTO.replace("MpvPlanes *ref", "const MpvPlanes *ref").replace("MpvMotion *mv", "const MpvMotion *mv")),
    "n1x_cref": N1 + P(PROTO.replace("MpvPlanes *ref", "const MpvPlanes *ref")),
    "n1x_cmv": N1 + P(PROTO.replace("MpvMotion *mv", "const MpvMotion *mv")),
    "n1x_cboth": N1 + P(PROTO.replace("MpvPlanes *ref", "const MpvPlanes *ref").replace("MpvMotion *mv", "const MpvMotion *mv")),
}

# Wave 60 C1 measured (rows from tools/pprobe.py; wrong = values in a register other than retail's,
# by build/t's dataflow match against retail):
#   cur 39 rows, 21 of 68 wrong          n1x 40 rows, 20 of 66 wrong
#   cref 96 rows (the strideY reload is CSE'd away: an instruction mismatch)
#   cmv 134 rows, 55 wrong               cboth 139 rows (no match)
#   n1x_cref 83 rows (no match)          n1x_cmv 131 rows, 50 wrong      n1x_cboth 141 rows (no match)
# const on ref or mv (alias objects of their own) is ruled out: it removes a load or moves the whole
# schedule.
