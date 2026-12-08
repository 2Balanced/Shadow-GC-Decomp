# Wave 58 C1: fn_803DF3A0 with dead assignments (kept by opt_dead_assignments off, on the variable's own
# node under opt_lifetimes off): the dead `li` reaches the allocator (which deletes it), takes a slot in
# the first scheduling pass and gives the variable interference at its place.  `V = 0;` after V's last
# use (_a), before the first call (_e), or at the top (_s).
_t = open("src/CRI/mpv_idct.c", encoding="utf-8").read()
_a = _t.index("#pragma opt_propagation off\n#pragma opt_lifetimes off\nvoid fn_803DF3A0(")
_b = _t.index("#pragma opt_lifetimes reset\n", _a) + len("#pragma opt_lifetimes reset\n")
CUR = _t[_a:_b]
SCORE = ["fn_803DF3A0"]
PR = CUR.replace("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes off\n#pragma opt_dead_assignments off\n", 1) + "#pragma opt_dead_assignments reset\n"
LAST = {
    "row": "    pos->offY = (col << 4) + (row << 4) * ref->strideY;\n",
    "col": "    pos->offY = (col << 4) + (row << 4) * ref->strideY;\n",
    "set": "    hc &= set;\n",
    "x": "    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];\n",
    "y": "    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];\n",
    "cx": "    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];\n",
    "cy": "    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];\n",
    "t": "    offC = t + (cy >> 1) * sC;\n",
}
CALL = "    mc->src2 = src0 + sC + hc;\n    funcC(mc);\n"
TOP = "    mc = &h->sub078.mc;\n"
assert all(v in CUR for v in LAST.values()) and CALL in CUR and TOP in CUR
REPL = {"cur": [], "dax": [(CUR, PR)]}
for v, line in LAST.items():
    REPL[v + "_a"] = [(CUR, PR.replace(line, line + "    %s = 0;\n" % v, 1))]
    REPL[v + "_e"] = [(CUR, PR.replace(CALL, "    mc->src2 = src0 + sC + hc;\n    %s = 0;\n    funcC(mc);\n" % v, 1))]
for v in ["cx", "cy", "t", "x", "y", "hy", "hc", "offC", "offY"]:
    REPL[v + "_s"] = [(CUR, PR.replace(TOP, "    %s = 0;\n" % v + TOP, 1))]
