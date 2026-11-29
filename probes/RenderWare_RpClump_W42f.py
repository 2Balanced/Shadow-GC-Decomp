"""Wave 42, RenderWare/RpClump: fn_804566D0 (RpAtomicGetWorldBoundingSphere) with the sphere resync
(fn_80456560) declared inline and called."""
SCORE = ["fn_804566D0", "fn_80456560"]
SRC = open("src/RenderWare/RpClump.c", newline="").read().replace("\r\n", "\n")
a = SRC.index("u32 *fn_804566D0(u8 *object) {")
b = SRC.index("    if (fn_80486CF0(child) != 0 || (object[3] & 1) != 0) {", a)
OLD = SRC[a:b]
NEW1 = """u32 *fn_804566D0(u8 *object) {
    u32 *fields = (u32 *)object;
    u32 *child = (u32 *)fields[1];
    if ((fields[19] & 2) != 0) {
        fn_80456560(object);
    }
"""
REPL = {"i1": [(OLD, NEW1), ("\nvoid fn_80456560(u8 *object) {", "\ninline void fn_80456560(u8 *object) {")]}
SC_OLD = """            f32 *m = (f32 *)matrix;
            f32 first = m[4] * m[4] + m[5] * m[5] + m[6] * m[6];
            f32 second = m[8] * m[8] + m[9] * m[9] + m[10] * m[10];
            f32 third = m[0] * m[0] + m[1] * m[1] + m[2] * m[2];
            f32 best = second >= first ? first : second;
            if (third >= best) {
                third = second >= first ? first : second;
            }
            ((f32 *)object)[14] = ((f32 *)object)[10] * fn_80482340(third);
"""
assert SC_OLD in SRC
def sc(order, sumform):
    exprs = {"up": (4, 5, 6), "at": (8, 9, 10), "right": (0, 1, 2)}
    lines = ["            f32 *m = (f32 *)matrix;\n"]
    decl = {"up": "up", "at": "at", "right": "right"}
    for o in order:
        a, b, c = exprs[o]
        if sumform == 0:
            e = "m[%d] * m[%d] + m[%d] * m[%d] + m[%d] * m[%d]" % (a, a, b, b, c, c)
        elif sumform == 1:
            e = "m[%d] * m[%d] + (m[%d] * m[%d] + m[%d] * m[%d])" % (c, c, a, a, b, b)
        else:
            e = "(m[%d] * m[%d] + m[%d] * m[%d]) + m[%d] * m[%d]" % (a, a, b, b, c, c)
        lines.append("            f32 %s = %s;\n" % (o, e))
    lines.append("            ((f32 *)object)[14] = ((f32 *)object)[10] * fn_80482340(CLUMP_MAX(right, CLUMP_MAX(up, at)));\n")
    return "".join(lines)
MAXDEF = ("u32 *fn_804566D0(u8 *object) {", "#define CLUMP_MAX(a, b) ((a) >= (b) ? (a) : (b))\n\nu32 *fn_804566D0(u8 *object) {")
import itertools
REPL = {}
for order in itertools.permutations(["up", "at", "right"]):
    for sf in range(3):
        REPL["s%d_%s" % (sf, "-".join(order))] = [(OLD, NEW1), ("\nvoid fn_80456560(u8 *object) {", "\ninline void fn_80456560(u8 *object) {"), (SC_OLD, sc(order, sf)), MAXDEF]
