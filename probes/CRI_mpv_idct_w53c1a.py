OC = "    offC = pos->offC + ((cx >> 1) + (cy >> 1) * sC);\n    offY = pos->offY + ((x >> 1) + (y >> 1) * sY);\n"
REPL = {
 "a1": [(OC, "    offC = (cx >> 1) + (cy >> 1) * sC;\n    offY = (x >> 1) + (y >> 1) * sY;\n    offC = pos->offC + offC;\n    offY = pos->offY + offY;\n")],
 "a2": [(OC, "    offC = (cx >> 1) + (cy >> 1) * sC;\n    offC = pos->offC + offC;\n    offY = (x >> 1) + (y >> 1) * sY;\n    offY = pos->offY + offY;\n")],
 "a3": [(OC, "    offC = (cx >> 1) + (cy >> 1) * sC;\n    offC += pos->offC;\n    offY = (x >> 1) + (y >> 1) * sY;\n    offY += pos->offY;\n")],
 "a4": [(OC, "    offY = (x >> 1) + (y >> 1) * sY;\n    offC = (cx >> 1) + (cy >> 1) * sC;\n    offY = pos->offY + offY;\n    offC = pos->offC + offC;\n")],
 "a5": [(OC, "    offC = pos->offC;\n    offC += (cx >> 1) + (cy >> 1) * sC;\n    offY = pos->offY;\n    offY += (x >> 1) + (y >> 1) * sY;\n")],
}
SCORE = ["fn_803DF3A0"]
