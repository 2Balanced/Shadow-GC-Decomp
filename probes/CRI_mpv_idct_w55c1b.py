# Wave 55 (agent C1), fn_803DF3A0 from the 56-row source: retail's adds for the chroma offset
# (cx >> 1 its own value, pos->offC the first operand into the same register) under
# opt_lifetimes/opt_propagation off: 62 rows (registers); see the file comment and research-notes.
REPL = {
 "cur": [],
 "t3pl": [('    x = mv->x;\n    y = mv->y;\n    hy = x & 1;\n    hy &= set;\n    offY = (x >> 1) + (y >> 1) * sY;\n    cx = x / 2;\n    offC = cx >> 1;\n    cy = y / 2;\n    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];\n    offC += (cy >> 1) * sC;\n    hc = cx & 1;\n    offC += pos->offC;\n    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];\n    hc &= set;\n    offY += pos->offY;\n', '    x = mv->x;\n    y = mv->y;\n    hy = x & 1;\n    hy &= set;\n    offY = (x >> 1) + (y >> 1) * sY;\n    cx = x / 2;\n    t = cx >> 1;\n    cy = y / 2;\n    offC = t + (cy >> 1) * sC;\n    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];\n    hc = cx & 1;\n    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];\n    hc &= set;\n    offY = pos->offY + offY;\n    offC = pos->offC + offC;\n'), ('    s32 hc;\n', '    s32 hc;\n    s32 t;\n'), ('#pragma opt_dead_assignments off\nvoid fn_803DF3A0(', '#pragma opt_dead_assignments off\n#pragma opt_propagation off\n#pragma opt_lifetimes off\nvoid fn_803DF3A0('), ('}\n#pragma opt_dead_assignments reset\n', '}\n#pragma opt_dead_assignments reset\n#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n')],
}
SCORE = ["fn_803DF3A0"]
