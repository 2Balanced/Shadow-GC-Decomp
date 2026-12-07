"""Wave 54 (agent G4): fn_80024AC8 under CSE on: the edge cases' differences written out (CSE
temporaries instead of named locals)."""
SCORE = ["fn_80024AC8"]
A1 = """            float fx = e1.x - e2.x;
            float fy = e1.y - e2.y;
            float fz = e1.z - e2.z;
            if (e2.x * fx + e2.y * fy + e2.z * fz > 0.0f) {
                float wx = dx - e2.x;
                float wy = dy - e2.y;
                float wz = dz - e2.z;
                if (e2.x * wx + e2.y * wy + e2.z * wz < 0.0f) {
                    region = 4;
                } else if (fx * wx + fy * wy + fz * wz > 0.0f) {"""
A2 = A1.replace("e1", "E1").replace("e2", "e1").replace("E1", "e2").replace("region = 4", "region = 2")
def out(a, f, w):
    b = a
    for c in "xyz":
        if f:
            b = b.replace("            float f%s = e%s.%s - e%s.%s;\n" % (c, "1" if "e1.x - e2.x" in a else "2", c, "2" if "e1.x - e2.x" in a else "1", c), "")
        if w:
            b = b.replace("                float w%s = d%s - e%s.%s;\n" % (c, c, "2" if "e1.x - e2.x" in a else "1", c), "")
    first, second = ("1", "2") if "e1.x - e2.x" in a else ("2", "1")
    for c in "xyz":
        if f:
            b = b.replace("f%s" % c if False else " f%s " % c, " (e%s.%s - e%s.%s) " % (first, c, second, c)).replace("(f%s *" % c, "((e%s.%s - e%s.%s) *" % (first, c, second, c))
            b = b.replace("* f%s " % c, "* (e%s.%s - e%s.%s) " % (first, c, second, c)).replace("* f%s)" % c, "* (e%s.%s - e%s.%s))" % (first, c, second, c))
        if w:
            b = b.replace("* w%s " % c, "* (d%s - e%s.%s) " % (c, second, c)).replace("* w%s)" % c, "* (d%s - e%s.%s))" % (c, second, c))
    return b
REPL = {"cur": []}
for name, f, w in (("f", 1, 0), ("w", 0, 1), ("fw", 1, 1)):
    REPL[name] = [(A1, out(A1, f, w)), (A2, out(A2, f, w))]
if __name__ == "__main__":
    print(out(A1, 1, 1)); print(out(A2, 1, 1))
