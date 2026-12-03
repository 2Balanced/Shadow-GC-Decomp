"""Wave 50 round 2 (S1): fn_80408740's entry block (scheduled after allocation only, as every entry
block) has the Cb/Cr addi ahead of the hoisted float constants in its input; retail's schedule fits
the constants first. Pointers formed inside the loop (hoisted after the constants?)."""
SCORE = ["fn_80408740"]
NL = chr(10)
H = ("void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {" + NL + "    CftEnt *cb = tbl + 0x100;" + NL +
     "    CftEnt *cr = tbl + 0x200;" + NL + "    Sint32 i;" + NL + "    Float32 v;" + NL + "    for (i = 0; i < 256; i++) {" + NL)
H2 = ("void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {" + NL + "    Sint32 i;" + NL + "    Float32 v;" + NL +
      "    for (i = 0; i < 256; i++) {" + NL)
REPL = {
 "inloop": [(H, H2 + "        CftEnt *cb = tbl + 0x100;" + NL + "        CftEnt *cr = tbl + 0x200;" + NL)],
 "inloop2": [(H, H2.replace("    Sint32 i;", "    CftEnt *cb;" + NL + "    CftEnt *cr;" + NL + "    Sint32 i;") + "        cb = tbl + 0x100;" + NL + "        cr = tbl + 0x200;" + NL)],
 "inloopc": [(H, H2 + "        CftEnt *const cb = tbl + 0x100;" + NL + "        CftEnt *const cr = tbl + 0x200;" + NL)],
}
B = "    CftEnt *cb;" + NL + "    CftEnt *cr;" + NL + "    Sint32 i;" + NL + "    Float32 v;" + NL
F = "void fn_80408740(CftEnt *tbl, Uint8 a0, Uint8 a1, Uint8 a2) {" + NL
REPL["i0first"] = [(H, F + B + "    i = 0;" + NL + "    cb = tbl + 0x100;" + NL + "    cr = tbl + 0x200;" + NL + "    for (; i < 256; i++) {" + NL)]
REPL["i0mid"] = [(H, F + B + "    cb = tbl + 0x100;" + NL + "    i = 0;" + NL + "    cr = tbl + 0x200;" + NL + "    for (; i < 256; i++) {" + NL)]
REPL["v0"] = [(H, F + B + "    v = 0.0f;" + NL + "    cb = tbl + 0x100;" + NL + "    cr = tbl + 0x200;" + NL + "    for (i = 0; i < 256; i++) {" + NL)]
REPL["mask"] = [(H, F + B + "    cb = tbl + 0x100;" + NL + "    cr = tbl + 0x200;" + NL + "    for (i = 0; i < 256; i++) {" + NL), ("        cb[i][3] = 2.017f * (Float32)(i - 128) + 0.5f;", "        cb[i][3] = 2.017f * (Float32)((i & 0x7FFFFFFF) - 128) + 0.5f;")]
REPL["inloopu"] = [(H, H2 + "        CftEnt *cb = (CftEnt *)((Uint32)tbl + 0x1000);" + NL + "        CftEnt *cr = (CftEnt *)((Uint32)tbl + 0x2000);" + NL)]
REPL["tail"] = [(H, F + B + "    for (i = 0; i < 256; i++) {" + NL + "        if (i == 0) {" + NL + "            cb = tbl + 0x100;" + NL + "            cr = tbl + 0x200;" + NL + "        }" + NL)]
