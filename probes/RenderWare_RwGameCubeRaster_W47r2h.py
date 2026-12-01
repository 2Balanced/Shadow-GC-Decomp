"""Wave 47 (r2): fn_8049572C's 32-bit row set-up: the zero shared (copied zero)."""
SCORE = ["fn_8049572C"]
OLD = """            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            tileOffset = 0;
"""
FOR = "            for (x = 0; x < width; x++) {\n                if ((x & 3) == 0) tileOffset"
B = OLD.replace("            offset = 0;\n", "").replace("            tileOffset = 0;\n", "")
REPL = {
 "a": [(OLD, "            tileOffset = offset = 0;\n" + B)],
 "b": [(OLD, "            offset = tileOffset = 0;\n" + B)],
 "c": [(OLD, "            offset = 0;\n" + B + "            tileOffset = offset;\n")],
 "d": [(OLD, B + "            tileOffset = offset = 0;\n")],
 "e": [(OLD, B + "            offset = tileOffset = 0;\n")],
 "f": [(OLD, "            offset = 0;\n" + B + "            tileOffset = 0;\n"), (FOR, FOR.replace("x = 0;", "x = offset;"))],
 "g": [(OLD, "            offset = 0;\n" + B), (FOR, FOR.replace("x = 0;", "x = tileOffset = offset;"))],
 "h": [(OLD, "            offset = 0;\n" + B + "            tileOffset = 0;\n"), (FOR, FOR.replace("x = 0;", "x = offset, tileOffset = 0;"))],
 "i": [(OLD, "            offset = 0;\n            tileOffset = offset;\n" + B)],
}
