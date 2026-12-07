"""Wave 53 (R4): fn_8048A790. srcX (v34) has 29 neighbours: 12 physical, the other locals, the
row address's two temporaries and the four converted bytes (v67..v70, one node each). Retail
pushes srcX in the first pass, so it has one fewer: the converted bytes as one reused scratch
variable (opt_lifetimes off: one node per name)."""
SCORE = ["fn_8048A790"]
OLD = """            pixel[0] = 255.0f * color.red + 0.5f;
            pixel[1] = 255.0f * color.green + 0.5f;
            pixel[2] = 255.0f * color.blue + 0.5f;
            pixel[3] = 255.0f * color.alpha + 0.5f;
"""
NEW = """            c = 255.0f * color.red + 0.5f;
            pixel[0] = c;
            c = 255.0f * color.green + 0.5f;
            pixel[1] = c;
            c = 255.0f * color.blue + 0.5f;
            pixel[2] = c;
            c = 255.0f * color.alpha + 0.5f;
            pixel[3] = c;
"""
FN = "RwImage *fn_8048A790(RwImage *destImage, const RwImage *sourceImage) {\n"
ROW = "        s32 srcX;\n"
OUTER = "    RwRGBAReal color;\n"
PRAG = "#pragma opt_lifetimes off\n"
END = "    return destImage;\n}\n"
REPL = {"cur": []}
for t in ("s32", "u32", "u8", "int"):
    for place, (anchor, rep) in {"row": (ROW, ROW + "        %s c;\n" % t), "rowf": (ROW, "        %s c;\n" % t + ROW),
                                 "out": (OUTER, OUTER + "    %s c;\n" % t), "outf": (FN, FN + "    %s c;\n" % t)}.items():
        for pg in ("p", "n"):
            r = [(OLD, NEW), (anchor, rep)]
            if pg == "p":
                r += [(FN, PRAG + FN), (END, END + "#pragma opt_lifetimes reset\n")]
            REPL["%s_%s_%s" % (pg, t, place)] = r
REPL["p_only"] = [(FN, PRAG + FN), (END, END + "#pragma opt_lifetimes reset\n")]
