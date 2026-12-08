"""Wave 59 (R3): fn_804754F4's chord-test declarations: every variable declared plainly (the reads
kept in retail's order as assignments), x1 declared at each position."""
SCORE = ["fn_804754F4"]
OLD = """        f32 x1;
        f32 bx;
        f32 by;
        f32 blen;
        f32 ax;
        f32 ay;
        f32 dot;
        f32 y0 = p[0].y;
        RwBool flat;
        f32 tolerance = lbl_805E1950.flatDepth;
        f32 y1 = p[1].y;
        f32 x0 = p[0].x;
        x1 = p[1].x;
"""
ASSIGN = """        y0 = p[0].y;
        tolerance = lbl_805E1950.flatDepth;
        y1 = p[1].y;
        x0 = p[0].x;
        x1 = p[1].x;
"""
DECL = ["x1", "bx", "by", "blen", "ax", "ay", "dot", "y0", "flat", "tolerance", "y1", "x0"]


def decl(order):
    return "".join("        %s %s;\n" % ("RwBool" if v == "flat" else "f32", v) for v in order)


REPL = {"plain": [(OLD, decl(DECL) + ASSIGN)]}
rest = DECL[1:]
for k in range(len(rest) + 1):
    order = rest[:k] + ["x1"] + rest[k:]
    REPL["x1_at%d" % k] = [(OLD, decl(order) + ASSIGN)]
