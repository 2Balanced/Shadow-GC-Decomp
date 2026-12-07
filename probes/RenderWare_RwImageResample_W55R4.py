"""Wave 55 (R4): fn_8048A96C. colsim wants copy 1's pixel and srcYEnd numbered below copy 2's
expansion locals; as optimizer temporaries (CSE / invariant / induction) both copies' would be
numbered below the inline locals. srcYEnd and pixel as expressions instead of named locals."""
SCORE = ["fn_8048A790", "fn_8048A96C"]
DY = "    s32 srcYEnd;\n"
SY = "        srcYEnd = srcY + yStep - 1;\n"
CALL = "fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcYEnd, &color);"
CALLE = "fn_8048A50C(sourceImage, srcX, srcX + xStep - 1, srcY, srcY + yStep - 1, &color);"
NOY = [(DY, ""), (SY, ""), (CALL, CALLE)]
DP = "    u8 *pixel;\n"
PIX0 = "        pixel = base + destImage->stride * y;\n"
A3 = "            pixel[3] = 255.0f * color.alpha + 0.5f;\n"
INC = A3 + "            pixel += 4;\n"
def nop(expr):
    r = [(DP, ""), (PIX0, ""), (INC, A3)]
    for i in range(4):
        r.append(("            pixel[%d] = " % i, "            " + expr % i + " = "))
    return r
REPL = {
 "noy": NOY,
 "nop": nop("base[destImage->stride * y + x * 4 + %d]"),
 "noyp": NOY + nop("base[destImage->stride * y + x * 4 + %d]"),
 "nop2": nop("(base + destImage->stride * y)[x * 4 + %d]"),
 "noyp2": NOY + nop("(base + destImage->stride * y)[x * 4 + %d]"),
 "nop3": nop("base[destImage->stride * y + %d + x * 4]"),
 "noyp3": NOY + nop("base[destImage->stride * y + %d + x * 4]"),
}
FOR = "        for (x = 0; x < destWidth; x++) {\n"
def rowform(store, decl="    u8 *row;\n", init="        row = base + destImage->stride * y;\n", pre=""):
    r = [(DP, decl), (PIX0, init), (INC, A3)]
    if pre:
        r.append((FOR, FOR + pre))
    for i in range(4):
        r.append(("            pixel[%d] = " % i, "            " + store % i + " = "))
    return r
for tag, ny in (("", []), ("y", NOY)):
    REPL["row1" + tag] = ny + rowform("row[x * 4 + %d]")
    REPL["row2" + tag] = ny + rowform("*(row + x * 4 + %d)")
    REPL["row3" + tag] = ny + rowform("pixel[%d]", decl="    u8 *row;\n    u8 *pixel;\n", pre="            pixel = row + x * 4;\n")
    REPL["row4" + tag] = ny + rowform("pixel[%d]", decl="    u8 *pixel;\n    u8 *row;\n", pre="            pixel = row + x * 4;\n")
    REPL["row5" + tag] = ny + rowform("row[%d + x * 4]")
PRAG = [("#pragma opt_propagation off\nRwImage *fn_8048A790", "RwImage *fn_8048A790"), ("#pragma opt_propagation reset\n", "")]
NOBASE = [("    u8 *base;\n", ""), ("        base = destImage->cpPixels;\n        row = base + ", "        row = destImage->cpPixels + ")]
for k in ("row1y", "row2y", "row3y", "row5y"):
    REPL[k + "_np"] = REPL[k] + PRAG
    REPL[k + "_npnb"] = REPL[k] + PRAG + NOBASE
    REPL[k + "_nb"] = REPL[k] + NOBASE
