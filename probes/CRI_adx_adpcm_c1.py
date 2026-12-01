import itertools
NL = chr(10)
FN = open("build/t/adpcm_4adc.txt").read()
FN2 = open("build/t/adpcm_4d3c.txt").read()
def vary(fn, st, tb, dr, dec):
    t = fn
    if st:
        t = t.replace("    s32 scaleL;\n    s32 scaleR;\n", "    s16 scaleL;\n    s16 scaleR;\n")
    if tb:
        for c in "LR":
            t = t.replace("            v2%s = lbl_80515A00[d%s & 0xF] * scale%s + " % (c, c, c),
                          "            d%s = lbl_80515A00[d%s & 0xF];\n            v2%s = d%s * scale%s + " % (c, c, c, c, c))
    if tb == 2:
        # move the R table read next to the L one
        t = t.replace("            dR = lbl_80515A00[dR & 0xF];\n", "")
        t = t.replace("            dL = lbl_80515A00[dL & 0xF];\n", "            dL = lbl_80515A00[dL & 0xF];\n            dR = lbl_80515A00[dR & 0xF];\n")
    if dec == 1:
        t = t.replace("    s32 s1L;\n    s32 s2L;\n    s32 s1R;\n    s32 s2R;\n", "    s32 s2L;\n    s32 s1L;\n    s32 s2R;\n    s32 s1R;\n")
    elif dec == 2:
        t = t.replace("    s32 s1L;\n    s32 s2L;\n    s32 s1R;\n    s32 s2R;\n", "    s32 s2R;\n    s32 s1R;\n    s32 s2L;\n    s32 s1L;\n")
    elif dec == 3:
        t = t.replace("    s32 s1L;\n    s32 s2L;\n    s32 s1R;\n    s32 s2R;\n", "    s32 s1R;\n    s32 s2R;\n    s32 s1L;\n    s32 s2L;\n")
    return t
REPL = {}
for st, tb, dec in itertools.product((0, 1), (0, 1, 2), (0, 1, 2, 3)):
    REPL["a%d%d%d" % (st, tb, dec)] = [(FN, vary(FN, st, tb, 0, dec))]
SCORE = ["fn_803C4ADC"]
REPL = {}
for st, tb, dec in itertools.product((0, 1), (0, 1, 2), (0, 1, 2, 3)):
    REPL["b%d%d%d" % (st, tb, dec)] = [(FN2, vary(FN2, st, tb, 0, dec))]
SCORE = ["fn_803C4D3C"]
