import itertools
NL = chr(10)
ORIG = open("build/t/adpcm_502c.txt").read()
BODY_OLD = """            d = *src++;
            v1 = (d >> 4) * scale + ((k0 * s1 + k1 * s2) >> 12);
            CLIP16(v1);
            dst[0] = v1;
            v2 = lbl_80515A00[d & 0xF] * scale + ((k0 * v1 + k1 * s1) >> 12);
            CLIP16(v2);
            dst[1] = v2;
            s2 = v1;
            s1 = v2;
            dst += 2;
"""
MYBODIES = {
 "b0": BODY_OLD,
 "b1": """            d = *src++;
            v1 = (d >> 4) * scale + ((k0 * s1 + k1 * s2) >> 12);
            CLIP16(v1);
            dst[0] = v1;
            s2 = s1;
            s1 = v1;
            v1 = lbl_80515A00[d & 0xF] * scale + ((k0 * s1 + k1 * s2) >> 12);
            CLIP16(v1);
            dst[1] = v1;
            s2 = s1;
            s1 = v1;
            dst += 2;
""",
 "b2": """            d = *src++;
            v1 = (d >> 4) * scale + ((k0 * s1 + k1 * s2) >> 12);
            CLIP16(v1);
            dst[0] = v1;
            s2 = s1;
            s1 = v1;
            v2 = lbl_80515A00[d & 0xF] * scale + ((k0 * s1 + k1 * s2) >> 12);
            CLIP16(v2);
            dst[1] = v2;
            s2 = s1;
            s1 = v2;
            dst += 2;
""",
 "b3": BODY_OLD.replace("v2 = lbl_80515A00[d & 0xF] * scale + ((k0 * v1 + k1 * s1) >> 12);", "v2 = lbl_80515A00[d & 0xF] * scale + ((k1 * s1 + k0 * v1) >> 12);"),
 "b4": BODY_OLD.replace("v2 = lbl_80515A00[d & 0xF] * scale + ((k0 * v1 + k1 * s1) >> 12);", "v2 = scale * lbl_80515A00[d & 0xF] + ((k0 * v1 + k1 * s1) >> 12);"),
}
SC_OLD = "        scale = (s16)(((scale ^ *key) & 0x1FFF) + 1);"
REPL = {}
for bk, bv in MYBODIES.items():
    for t in ("s16", "s32"):
        for hist in ("h0", "h1"):
            txt = ORIG.replace(BODY_OLD, bv).replace("    s32 scale;", "    %s scale;" % t)
            if hist == "h1":
                txt = txt.replace("    s1 = hist[0];\n    s2 = hist[1];\n", "    s2 = hist[1];\n    s1 = hist[0];\n")
            REPL[bk + t + hist] = [(ORIG, txt)]
SCORE = ["fn_803C502C"]
REPL = {}
for dt in ("s32", "s8", "s16", "int"):
    for s12 in ("s32", "s16", "int"):
        for hist in ("h0", "h1"):
            txt = ORIG.replace("    s32 scale;", "    s16 scale;").replace("    s32 d;", "    %s d;" % dt).replace("    s32 s1;", "    %s s1;" % s12).replace("    s32 s2;", "    %s s2;" % s12)
            if hist == "h1":
                txt = txt.replace("    s1 = hist[0];\n    s2 = hist[1];\n", "    s2 = hist[1];\n    s1 = hist[0];\n")
            REPL[dt + "_" + s12 + hist] = [(ORIG, txt)]
REPL = {}
DL = "    s32 j;\n    s32 s1;\n    s32 s2;\n    s32 i;\n    s32 scale;\n    s32 d;\n    s32 v1;\n    s32 v2;\n"
T = {"j": "s32", "s1": "s32", "s2": "s32", "i": "s32", "scale": "s16", "d": "s8", "v1": "s32", "v2": "s32"}
for perm in itertools.permutations(["s1", "s2", "i", "j"]):
    for rest in (["scale", "d", "v1", "v2"], ["v1", "v2", "scale", "d"]):
        order = list(perm) + rest
        txt = ORIG.replace(DL, "".join("    %s %s;\n" % (T[n], n) for n in order))
        REPL["_".join(order)] = [(ORIG, txt)]
REPL = {}
V2O = "            v2 = lbl_80515A00[d & 0xF] * scale + ((k0 * v1 + k1 * s1) >> 12);"
V1O = "            v1 = (d >> 4) * scale + ((k0 * s1 + k1 * s2) >> 12);"
V2S = {
 "x0": V2O,
 "x1": "            v2 = lbl_80515A00[d & 0xF] * scale + ((k1 * s1 + k0 * v1) >> 12);",
 "x2": "            v2 = ((k0 * v1 + k1 * s1) >> 12) + lbl_80515A00[d & 0xF] * scale;",
 "x3": "            v2 = scale * lbl_80515A00[d & 0xF] + ((k0 * v1 + k1 * s1) >> 12);",
 "x4": "            v2 = ((k1 * s1 + k0 * v1) >> 12) + lbl_80515A00[d & 0xF] * scale;",
 "x5": "            v2 = scale * lbl_80515A00[d & 0xF] + ((k1 * s1 + k0 * v1) >> 12);",
}
V1S = {
 "y0": V1O,
 "y1": "            v1 = ((k0 * s1 + k1 * s2) >> 12) + (d >> 4) * scale;",
 "y2": "            v1 = scale * (d >> 4) + ((k0 * s1 + k1 * s2) >> 12);",
 "y3": "            v1 = (d >> 4) * scale + ((k1 * s2 + k0 * s1) >> 12);",
}
base = ORIG.replace("    s32 scale;", "    s16 scale;").replace("    s32 d;", "    s8 d;")
for (a, av), (b, bv) in itertools.product(V1S.items(), V2S.items()):
    REPL[a + b] = [(ORIG, base.replace(V1O, av).replace(V2O, bv))]
REPL = {}
base2 = base.replace(V2O, V2S["x1"])
REPL["sw"] = [(ORIG, base2.replace("    s32 s1;\n    s32 s2;\n", "    s32 s2;\n    s32 s1;\n"))]
REPL["nosw"] = [(ORIG, base2)]
REPL = {}
V2S.update({
 "x6": "            v2 = lbl_80515A00[d & 0xF] * scale + ((k1 * s1 + k0 * v1) >> 12);",
 "x7": "            v2 = (k1 * s1 + k0 * v1 >> 12) + scale * lbl_80515A00[d & 0xF];",
 "x8": "            v2 = (s32)lbl_80515A00[d & 0xF] * scale + ((k1 * s1 + k0 * v1) >> 12);",
 "x9": "            v2 = lbl_80515A00[d & 0xF] * (s32)scale + ((k1 * s1 + k0 * v1) >> 12);",
 "xa": "            v2 = lbl_80515A00[d & 0xF] * scale + ((s1 * k1 + v1 * k0) >> 12);",
 "xb": "            v2 = lbl_80515A00[d & 0xF] * scale + ((k1 * s1 + v1 * k0) >> 12);",
 "xc": "            v2 = lbl_80515A00[d & 0xF] * scale + ((s1 * k1 + k0 * v1) >> 12);",
})
bsw = base.replace("    s32 s1;\n    s32 s2;\n", "    s32 s2;\n    s32 s1;\n")
for (a, av), (b, bv) in itertools.product(V1S.items(), V2S.items()):
    REPL[a + b] = [(ORIG, bsw.replace(V1O, av).replace(V2O, bv))]
REPL = {}
DV = {
 "d0": "            d = lbl_80515A00[d & 0xF];\n            v2 = d * scale + ((k1 * s1 + k0 * v1) >> 12);",
 "d1": "            d = lbl_80515A00[d & 0xF];\n            v2 = d * scale + ((k0 * v1 + k1 * s1) >> 12);",
 "d2": "            d = lbl_80515A00[d & 0xF];\n            v2 = scale * d + ((k1 * s1 + k0 * v1) >> 12);",
}
for dt in ("s8", "s32", "int", "s16"):
    for k, v in DV.items():
        for sw in (0, 1):
            b = ORIG.replace("    s32 scale;", "    s16 scale;").replace("    s32 d;", "    %s d;" % dt)
            if sw:
                b = b.replace("    s32 s1;\n    s32 s2;\n", "    s32 s2;\n    s32 s1;\n")
            REPL["%s%s%d" % (dt, k, sw)] = [(ORIG, b.replace(V2O, v))]
REPL = {}
b = ORIG.replace("    s32 scale;", "    s16 scale;").replace("    s32 s1;\n    s32 s2;\n", "    s32 s2;\n    s32 s1;\n").replace(V2O, DV["d1"])
DR = {
 "r0": "            d = *src++;",
 "r1": "            d = *src;\n            src++;",
 "r2": "            d = (s8)*src++;",
 "r3": "            d = *(u8 *)src++;\n            d = (s8)d;",
 "r4": "            d = src[0];\n            src++;",
 "r5": "            d = *src++;\n            d = d;",
}
for k, v in DR.items():
    REPL[k] = [(ORIG, b.replace("            d = *src++;", v))]
