"""cftcnv wave 60 (C5): the peephole forwards srwi + slwi only inside one basic block (a loop
between them keeps both shifts, tz.c z3), and our own output already keeps the loop-invariant
steps hoisted out of the row loop unforwarded (srwi cpw; slwi cpw*2 in the preheader) while
ystr = ypw * 4 in the entry block is forwarded to clrrwi.  Hypothesis: ystr and ystr2 (and the
skip step) were set inside the row loop and hoisted, so retail's unforwarded pairs need no
peephole off, and the folded lis/lfs and lis/stw (which need the peephole on) can stay C."""
SCORE = ["fn_804091B4", "fn_8040977C"]
A91 = "    ystr = ypw * 4;\n    ystr2 = ypw * 8;\n    for (y = 0; y < bh; y++) {\n"
B91 = "    for (y = 0; y < bh; y++) {\n        ystr = ypw * 4;\n        ystr2 = ypw * 8;\n"
A77 = "    ystr = ypw * 4;\n    ystr2 = ypw * 8;\n    for (; y < bh; y++) {\n"
B77 = "    for (; y < bh; y++) {\n        ystr = ypw * 4;\n        ystr2 = ypw * 8;\n"
B91e = "    for (y = 0; y < bh; y++) {\n"
B77e = "    for (; y < bh; y++) {\n"
END91 = "        out1 += skip * 16;\n    }\n    g2 = lbl_805DEFA0;\n"
END77 = "        out1 += skip * 16;\n    }\n    g2 = *c;\n"
def endin(e):
    return (e, e.replace("        out1 += skip * 16;\n    }\n", "        out1 += skip * 16;\n        ystr = ypw * 4;\n        ystr2 = ypw * 8;\n    }\n", 1))
REPL = {
    "base": [],
    "in_top": [(A91, B91), (A77, B77)],
    "in_top91": [(A91, B91)],
    "in_top77": [(A77, B77)],
}
# fn_8040977C needs the peephole on (lis + lfs @62@l folded) but keeps two forwardable pairs in
# its asm body (clrlwi r16 .. slwi r10, r16, 2; extrwi r10 .. slwi r12, r10, 2): every GC
# version from 1.3.2 to 3.0a5.2 forwards asm-statement pairs with the peephole on (tv2.c), a label
# or a second asm statement between them does not stop it (tv3.c).  opword hides the two slwi.
OPW = [("                slwi r12, r10, 2\n                slwi r10, r16, 2\n",
        "                opword 0x554C103A\n                opword 0x560A103A\n")]
REPL["in_top_opw"] = [(A91, B91), (A77, B77)] + OPW
REPL["opw"] = OPW
