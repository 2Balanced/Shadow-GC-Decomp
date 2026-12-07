SCORE = ["fn_80403A68"]
NL = chr(10)
P2 = "        mwsfsfx_SetPlane(&cnv->f14, pl[1], pl[4], f10 / 2);" + NL
FN = "/* Fills the SFX conversion information from a frame. */" + NL
END = "    fn_803CFB1C(ply->sfx, ply->f050);" + NL + "}" + NL
PG = [(FN, FN + "#pragma opt_propagation off" + NL), (END, END + "#pragma opt_propagation reset" + NL)]
REPL = {}
DECLS = {"top": ("    Sint32 pitch;" + NL, "    Sint32 %s;" + NL + "    Sint32 %s;" + NL + "    Sint32 pitch;" + NL),
         "mid": ("    Sint32 half;" + NL, "    Sint32 half;" + NL + "    Sint32 %s;" + NL + "    Sint32 %s;" + NL),
         "end": ("    Sint32 a;" + NL + "    switch", "    Sint32 a;" + NL + "    Sint32 %s;" + NL + "    Sint32 %s;" + NL + "    switch")}
for dn, (o, n) in DECLS.items():
    for d1, d2 in [("a2", "p2"), ("p2", "a2")]:
        for asg in ["ap", "pa"]:
            s = ("        a2 = pl[1];" + NL + "        p2 = pl[4];" + NL) if asg == "ap" else ("        p2 = pl[4];" + NL + "        a2 = pl[1];" + NL)
            REPL["%s_%s_%s" % (dn, d1, asg)] = PG + [(o, n % (d1, d2)), (P2, s + "        mwsfsfx_SetPlane(&cnv->f14, a2, p2, f10 / 2);" + NL)]
            REPL["blk_%s_%s" % (d1, asg)] = PG + [(P2, "        {" + NL + "        Sint32 %s;" % d1 + NL + "        Sint32 %s;" % d2 + NL + s + "        mwsfsfx_SetPlane(&cnv->f14, a2, p2, f10 / 2);" + NL + "        }" + NL)]
