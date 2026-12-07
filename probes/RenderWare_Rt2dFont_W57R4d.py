"""Wave 57 (R4): fn_80471A54 matches with the cell's bottom edge a local of the glyph block, but
that costs two @N numbers after its constants (post 87, retail 85; pre 154 as retail). Other
places for the bottom edge, scored on rows; @N read with build/t/numfiles.py."""
SCORE = ["fn_80471A54"]
B0 = "                                s32 bottom = row + cellHeight;\n\n"
R3 = "glyph->rect[3] = ((f32)bottom - 0.5f) * invHeight;"
WD = "glyph->width = (f32)(cellWidth - 3) / (f32)(bottom - row - 3);"
GB = "                                cursor += n;\n"
CB = "                            s32 cellWidth = x - start;\n                            s32 n;\n"
TB = "            s32 bpp;\n            s32 cellHeight;\n"
FL = "    s32 lineHeight;\n"
RB = "                    s32 x;\n                    s32 start = 0;\n"
REPL = {"cur": []}
REPL["nb"] = [(B0, ""), (R3, "glyph->rect[3] = ((f32)(row + cellHeight) - 0.5f) * invHeight;"),
              (WD, "glyph->width = (f32)(cellWidth - 3) / (f32)(row + cellHeight - row - 3);")]
REPL["bg_set"] = [(B0, "                                s32 bottom;\n\n"), (GB, GB + "                                bottom = row + cellHeight;\n")]
REPL["bcell"] = [(B0, ""), (CB, CB + "                            s32 bottom;\n"), (GB, "                                bottom = row + cellHeight;\n" + GB)]
REPL["bcell0"] = [(B0, ""), (CB, "                            s32 bottom;\n" + CB), (GB, "                                bottom = row + cellHeight;\n" + GB)]
REPL["brow"] = [(B0, ""), (RB, RB + "                    s32 bottom;\n"), (GB, "                                bottom = row + cellHeight;\n" + GB)]
REPL["btex"] = [(B0, ""), (TB, TB + "            s32 bottom;\n"), (GB, "                                bottom = row + cellHeight;\n" + GB)]
REPL["bfn"] = [(B0, ""), (FL, FL + "    s32 bottom;\n"), (GB, "                                bottom = row + cellHeight;\n" + GB)]
# bfn above anchored on METRICS1's declarations (build failed); fn_80471A54's own anchors:
del REPL["bfn"]
FE = "    RwChar *cursor;\n    s32 lineHeight;\n"
FR = "    s32 row;\n    s32 code;\n"
FS = "    s32 len;\n    Rt2dFontGlyph *glyph;\n"
SETB = (GB, "                                bottom = row + cellHeight;\n" + GB)
REPL["bfn_end"] = [(B0, ""), (FE, FE + "    s32 bottom;\n"), SETB]
REPL["bfn_row"] = [(B0, ""), (FR, "    s32 row;\n    s32 bottom;\n    s32 code;\n"), SETB]
REPL["bfn_2"] = [(B0, ""), (FS, "    s32 len;\n    s32 bottom;\n    Rt2dFontGlyph *glyph;\n"), SETB]
# The cell's edges named as METRICS1 names them (top a copy of the row).
REPL["tb"] = [(B0, "                                s32 top = row;\n                                s32 bottom = row + cellHeight;\n\n"),
              (WD, "glyph->width = (f32)(cellWidth - 3) / (f32)(bottom - top - 3);")]
# The bottom edge set with the cell's width (cell block) or in the x loop's body.
REPL["bc_init"] = [(B0, ""), (CB, "                            s32 cellWidth = x - start;\n                            s32 bottom = row + cellHeight;\n                            s32 n;\n")]
REPL["bc_init2"] = [(B0, ""), (CB, "                            s32 bottom = row + cellHeight;\n                            s32 cellWidth = x - start;\n                            s32 n;\n")]
REPL["bc_set"] = [(B0, ""), (CB, CB + "                            s32 bottom;\n"),
                  ("                            if (cellWidth == 1) {\n", "                            bottom = row + cellHeight;\n                            if (cellWidth == 1) {\n")]
XL = "                    for (x = 1; x < width && result == font; x++) {\n"
REPL["bx"] = [(B0, ""), (XL, XL + "                        s32 bottom = row + cellHeight;\n\n")]
