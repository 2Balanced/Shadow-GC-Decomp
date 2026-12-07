import itertools
SCORE = ["BuildVertices__Q36Effect3RW314EffectLocusRW3Fv"]
XT = "inline u8 ScaleByte(float k, u8 c) {\n    return k * c;\n}\n\ninline u8 GetByte(const u8 *p) {\n    return *p;\n}\n\nnamespace Effect {\nnamespace RW3 {\n"
NS = "namespace Effect {\nnamespace RW3 {\n"
CH = "rgba"
K = {"r": 0, "g": 1, "b": 2, "a": 3}
REPL = {"cur": []}
for n in range(1, 5):
    for sub in itertools.combinations("gbar", n):
        r = [(NS, XT)]
        for c in sub:
            old = "            u8 w%s = k%d * c%s;\n" % (c, K[c], c)
            r.append((old, "            u8 w%s = ScaleByte(k%d, c%s);\n" % (c, K[c], c)))
        REPL["sc_" + "".join(sub)] = r
for n in range(1, 5):
    for sub in itertools.combinations("rgba", n):
        r = [(NS, XT)]
        for c in sub:
            old = "            u8 c%s = section->m_color[%d];\n" % (c, K[c])
            r.append((old, "            u8 c%s = GetByte(&section->m_color[%d]);\n" % (c, K[c])))
        REPL["ld_" + "".join(sub)] = r
