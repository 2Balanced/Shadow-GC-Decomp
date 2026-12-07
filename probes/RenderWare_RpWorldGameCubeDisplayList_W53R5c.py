"""Wave 53 (R5): fn_8046E3E0 - the strip's vertex count as one value shared by the header and the running count."""
SCORE = ["fn_8046E3E0"]
BS = chr(92)
W = ("#define WRITE_STRIP()                                              " + BS + "\n"
     "    do {                                                           " + BS + "\n"
     "        u8 *head = out + numStrips * 3 + numVertices * vertexSize;  " + BS + "\n"
     "        head[0] = command;                                         " + BS + "\n"
     "        *(u16 *)(head + 1) = run + 2;                              " + BS + "\n"
     "    } while (0)\n")
E = ("        WRITE_STRIP();          " + BS + "\n"
     "        numVertices += run + 2; " + BS + "\n"
     "        run = 0;                " + BS + "\n"
     "        numStrips++;            " + BS + "\n")
def mk(body_w, body_e):
    return [(W, "#define WRITE_STRIP() " + BS + "\n    do { " + BS + "\n" + body_w + "    } while (0)\n"), (E, body_e)]
def lines(*ls):
    return "".join("        %s " % l + BS + "\n" for l in ls)
HW = lines("u8 *head = out + numStrips * 3 + numVertices * vertexSize;", "head[0] = command;", "*(u16 *)(head + 1) = run + 2;")
REPL = {
 "n_after": mk(HW, lines("WRITE_STRIP();", "{ u32 n = run + 2;", "numVertices += n; }", "run = 0;", "numStrips++;")),
 "n_v2": mk(HW, lines("WRITE_STRIP();", "numVertices += run;", "numVertices += 2;", "run = 0;", "numStrips++;")),
 "n_sb": mk(HW, lines("WRITE_STRIP();", "numStrips++;", "numVertices += run + 2;", "run = 0;")),
 "n_rb": mk(HW, lines("WRITE_STRIP();", "numVertices += run + 2;", "numStrips++;", "run = 0;")),
 "n_v2b": mk(HW, lines("WRITE_STRIP();", "numVertices += run;", "run = 0;", "numVertices += 2;", "numStrips++;")),
 "n_v2c": mk(HW, lines("WRITE_STRIP();", "numVertices += run;", "run = 0;", "numStrips++;", "numVertices += 2;")),
 "n_v2d": mk(HW, lines("WRITE_STRIP();", "numVertices = numVertices + run + 2;", "run = 0;", "numStrips = numStrips + 1;")),
}
