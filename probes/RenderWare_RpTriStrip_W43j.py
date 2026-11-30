r'''RenderWare/RpTriStrip.c (wave 43): fn_8045CA38 (the triangle comparator): statement orders of the
index comparisons (retail keeps the index fields in r27-r31 in another order).'''
import itertools
OLD = r'''    left_value |= (*(u16 *)((u8 *)*left_argument + 16) > *(u16 *)((u8 *)*right_argument + 16)) ? 8 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 16) < *(u16 *)((u8 *)*right_argument + 16)) ? 8 : 0;
    left_value |= (*(u16 *)((u8 *)*left_argument + 18) > *(u16 *)((u8 *)*right_argument + 18)) ? 4 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 18) < *(u16 *)((u8 *)*right_argument + 18)) ? 4 : 0;
    left_value |= (*(u16 *)((u8 *)*left_argument + 14) > *(u16 *)((u8 *)*right_argument + 14)) ? 2 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 14) < *(u16 *)((u8 *)*right_argument + 14)) ? 2 : 0;
    left_value |= (*(u16 *)((u8 *)*left_argument + 12) > *(u16 *)((u8 *)*right_argument + 12)) ? 1 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 12) < *(u16 *)((u8 *)*right_argument + 12)) ? 1 : 0;
'''
F = [(16, 8), (18, 4), (14, 2), (12, 1)]
def L(off, bit, form):
    a = "*(u16 *)((u8 *)*left_argument + %d)" % off
    b = "*(u16 *)((u8 *)*right_argument + %d)" % off
    if form == 0:
        return "    left_value |= (%s > %s) ? %d : 0;\n" % (a, b, bit)
    return "    left_value |= (%s < %s) ? %d : 0;\n" % (b, a, bit)
def R(off, bit, form):
    a = "*(u16 *)((u8 *)*left_argument + %d)" % off
    b = "*(u16 *)((u8 *)*right_argument + %d)" % off
    if form == 0:
        return "    right_value |= (%s < %s) ? %d : 0;\n" % (a, b, bit)
    return "    right_value |= (%s > %s) ? %d : 0;\n" % (b, a, bit)
REPL = {}
for bits in itertools.product((0, 1), repeat=4):
    for form in (0, 1):
        s = ""
        for (off, bit), rl in zip(F, bits):
            s += (R(off, bit, form) + L(off, bit, form)) if rl else (L(off, bit, form) + R(off, bit, form))
        REPL["o%s_f%d" % ("".join(map(str, bits)), form)] = [(OLD, s)]
# all lefts first / all rights first
for form in (0, 1):
    REPL["allL_f%d" % form] = [(OLD, "".join(L(o, b, form) for o, b in F) + "".join(R(o, b, form) for o, b in F))]
    REPL["allR_f%d" % form] = [(OLD, "".join(R(o, b, form) for o, b in F) + "".join(L(o, b, form) for o, b in F))]
SCORE = ["fn_8045CA38"]
