# Wave 43: the box leaf walks (fn_8048E300, fn_8048E47C): the box tests' four differences in
# locals computed before each test.
SCORE = ["fn_8048E300"]
SYMBOLS = {"fn_8048E300": """void fn_8048E300(rwPalQuantNode *node, const s32 *pos, s32 level, const rwPalQuantBox *box,
                 u8 index) {"""}
LOOP = """                s32 i;

                for (i = 0; i < 16; i++) {
                    s32 sub[4];

                    sub[0] = pos[0] + (((i >> 3) & 1) << (level - 1));
                    sub[1] = pos[1] + (((i >> 2) & 1) << (level - 1));
                    sub[2] = pos[2] + (((i >> 1) & 1) << (level - 1));
                    sub[3] = pos[3] + ((i & 1) << (level - 1));
                    fn_8048E300(node->child[i], sub, level - 1, box, index);
                }
"""
INNER = """            if (!level) {
                node->leaf.index = index;
            } else {
""" + LOOP + """            }
"""
B = {}
B["sep"] = """    if (node) {
        s32 size = 1 << level;
        s32 a0 = pos[0] + size - box->col0[0];
        s32 a1 = pos[1] + size - box->col0[1];
        s32 a2 = pos[2] + size - box->col0[2];
        s32 a3 = pos[3] + size - box->col0[3];

        if (a0 > 0 && a1 > 0 && a2 > 0 && a3 > 0) {
            s32 b0 = pos[0] - box->col1[0];
            s32 b1 = pos[1] - box->col1[1];
            s32 b2 = pos[2] - box->col1[2];
            s32 b3 = pos[3] - box->col1[3];

            if (b0 < 0 && b1 < 0 && b2 < 0 && b3 < 0) {
""" + INNER.replace("\n            ", "\n                ") + """            }
        }
    }
"""
B["reuse"] = """    if (node) {
        s32 size = 1 << level;
        s32 d0, d1, d2, d3;

        d0 = pos[0] + size - box->col0[0];
        d1 = pos[1] + size - box->col0[1];
        d2 = pos[2] + size - box->col0[2];
        d3 = pos[3] + size - box->col0[3];
        if (d0 > 0 && d1 > 0 && d2 > 0 && d3 > 0) {
            d0 = pos[0] - box->col1[0];
            d1 = pos[1] - box->col1[1];
            d2 = pos[2] - box->col1[2];
            d3 = pos[3] - box->col1[3];
            if (d0 < 0 && d1 < 0 && d2 < 0 && d3 < 0) {
""" + INNER.replace("\n            ", "\n                ") + """            }
        }
    }
"""
B["arr"] = """    if (node) {
        s32 size = 1 << level;
        s32 d[4];

        d[0] = pos[0] + size - box->col0[0];
        d[1] = pos[1] + size - box->col0[1];
        d[2] = pos[2] + size - box->col0[2];
        d[3] = pos[3] + size - box->col0[3];
        if (d[0] > 0 && d[1] > 0 && d[2] > 0 && d[3] > 0) {
            d[0] = pos[0] - box->col1[0];
            d[1] = pos[1] - box->col1[1];
            d[2] = pos[2] - box->col1[2];
            d[3] = pos[3] - box->col1[3];
            if (d[0] < 0 && d[1] < 0 && d[2] < 0 && d[3] < 0) {
""" + INNER.replace("\n            ", "\n                ") + """            }
        }
    }
"""
B["early"] = """    s32 size;
    s32 a0, a1, a2, a3;

    if (!node) {
        return;
    }
    size = 1 << level;
    a0 = pos[0] + size - box->col0[0];
    a1 = pos[1] + size - box->col0[1];
    a2 = pos[2] + size - box->col0[2];
    a3 = pos[3] + size - box->col0[3];
    if (a0 <= 0 || a1 <= 0 || a2 <= 0 || a3 <= 0) {
        return;
    }
    a0 = pos[0] - box->col1[0];
    a1 = pos[1] - box->col1[1];
    a2 = pos[2] - box->col1[2];
    a3 = pos[3] - box->col1[3];
    if (a0 >= 0 || a1 >= 0 || a2 >= 0 || a3 >= 0) {
        return;
    }
""" + INNER.replace("\n            ", "\n    ").replace("            if (!level)", "    if (!level)")
BODIES = {"fn_8048E300": B}
# the position not const (reloaded behind the recursive call, as in retail): whole-function replacements
import os
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwPaletteQuantize.c"), encoding="utf-8").read()
_a = _src.index(SYMBOLS["fn_8048E300"])
NL = chr(10)
_b = _src.index(NL + "}" + NL, _a) + 3
OLDFN = _src[_a:_b]
SIGS = {
 "c": SYMBOLS["fn_8048E300"],
 "nc": """void fn_8048E300(rwPalQuantNode *node, s32 *pos, s32 level, const rwPalQuantBox *box,
                 u8 index) {""",
 "ncb": """void fn_8048E300(rwPalQuantNode *node, s32 *pos, s32 level, rwPalQuantBox *box,
                 u8 index) {""",
}
REPL = {}
for bk, bv in B.items():
    for sk, sv in SIGS.items():
        REPL["%s_%s" % (bk, sk)] = [(OLDFN, sv + NL + bv + "}" + NL)]
BODIES = {}
# the cell size not in a local
E2 = B["early"].replace("    s32 size;\n", "").replace("    size = 1 << level;\n", "").replace("+ size -", "+ (1 << level) -")
B2 = {"early2": E2}
E3 = B["early"].replace("    s32 size;\n    s32 a0, a1, a2, a3;\n", "    s32 a0, a1, a2, a3;\n    s32 size;\n")
B2["early3"] = E3
for bk, bv in B2.items():
    for sk, sv in SIGS.items():
        REPL["%s_%s" % (bk, sk)] = [(OLDFN, sv + NL + bv + "}" + NL)]
B3 = {}
B3["e4"] = """    if (!node) {
        return;
    }
    if (pos[0] + (1 << level) - box->col0[0] <= 0 || pos[1] + (1 << level) - box->col0[1] <= 0 ||
        pos[2] + (1 << level) - box->col0[2] <= 0 || pos[3] + (1 << level) - box->col0[3] <= 0) {
        return;
    }
    if (pos[0] - box->col1[0] >= 0 || pos[1] - box->col1[1] >= 0 || pos[2] - box->col1[2] >= 0 ||
        pos[3] - box->col1[3] >= 0) {
        return;
    }
""" + INNER.replace(NL + "            ", NL + "    ").replace("            if (!level)", "    if (!level)")
B3["e5"] = E2.replace("    s32 a0, a1, a2, a3;\n", "    s32 a0;\n    s32 a1;\n    s32 a2;\n    s32 a3;\n")
B3["e6"] = E2.replace("    s32 a0, a1, a2, a3;\n", "    s32 a3, a2, a1, a0;\n")
for bk, bv in B3.items():
    for sk, sv in SIGS.items():
        if sk == "ncb":
            continue
        REPL["%s_%s" % (bk, sk)] = [(OLDFN, sv + NL + bv + "}" + NL)]
B4 = {}
B4["e7"] = B["early"].replace("    s32 size;\n", "").replace("    size = 1 << level;\n", "")
for k in range(4):
    B4["e7"] = B4["e7"].replace("a%d = pos[%d] + size - box->col0[%d];" % (k, k, k), "a%d = (1 << level) + pos[%d] - box->col0[%d];" % (k, k, k))
B4["e8"] = B["early"].replace("    size = 1 << level;\n", "")
B4["e8"] = B4["e8"].replace("    s32 size;\n    s32 a0, a1, a2, a3;\n\n    if (!node) {\n        return;\n    }\n", "    s32 size;\n    s32 a0, a1, a2, a3;\n\n    if (!node) {\n        return;\n    }\n    size = 1 << level;\n")
for k in range(4):
    B4["e8"] = B4["e8"].replace("a%d = pos[%d] + size - box->col0[%d];" % (k, k, k), "a%d = size + pos[%d] - box->col0[%d];" % (k, k, k))
for bk, bv in B4.items():
    REPL["%s_nc" % bk] = [(OLDFN, SIGS["nc"] + NL + bv + "}" + NL)]
B5 = {}
P_BODY = """    if (!node) {
        return;
    }
@DECL@    if (p0 + (1 << level) - box->col0[0] <= 0 || p1 + (1 << level) - box->col0[1] <= 0 ||
        p2 + (1 << level) - box->col0[2] <= 0 || p3 + (1 << level) - box->col0[3] <= 0) {
        return;
    }
    if (p0 - box->col1[0] >= 0 || p1 - box->col1[1] >= 0 || p2 - box->col1[2] >= 0 || p3 - box->col1[3] >= 0) {
        return;
    }
"""
EARLY_TAIL = E2[E2.index("    if (!level)"):]
B5["p1"] = P_BODY.replace("@DECL@", "    p0 = pos[0];\n    p1 = pos[1];\n    p2 = pos[2];\n    p3 = pos[3];\n") + EARLY_TAIL
B5["p1"] = "    s32 p0, p1, p2, p3;\n\n" + B5["p1"]
B5["p2"] = "    s32 p0, p1, p2, p3;\n    s32 a0, a1, a2, a3;\n\n" + E2[E2.index("    if (!node)"):].replace("pos[0] + (1", "p0 + (1").replace("pos[1] + (1", "p1 + (1").replace("pos[2] + (1", "p2 + (1").replace("pos[3] + (1", "p3 + (1").replace("pos[0] - box", "p0 - box").replace("pos[1] - box", "p1 - box").replace("pos[2] - box", "p2 - box").replace("pos[3] - box", "p3 - box").replace("    a0 = p0 + (1", "    p0 = pos[0];\n    p1 = pos[1];\n    p2 = pos[2];\n    p3 = pos[3];\n    a0 = p0 + (1", 1)
for bk, bv in B5.items():
    REPL["%s_nc" % bk] = [(OLDFN, SIGS["nc"] + NL + bv + "}" + NL)]
# fn_8048E47C in the same style
_a2 = _src.index("void fn_8048E47C(rwPalQuantNode *node, const s32 *pos, s32 level, const rwPalQuantBox *box,")
_b2 = _src.index(NL + "}" + NL, _a2) + 3
OLDFN2 = _src[_a2:_b2]
SIG47 = {"c": """void fn_8048E47C(rwPalQuantNode *node, const s32 *pos, s32 level, const rwPalQuantBox *box,
                 rwPalQuantLeaf *sum) {""",
         "nc": """void fn_8048E47C(rwPalQuantNode *node, s32 *pos, s32 level, const rwPalQuantBox *box,
                 rwPalQuantLeaf *sum) {"""}
LOOP47 = """        s32 i;

        for (i = 0; i < 16; i++) {
            s32 sub[4];

            sub[0] = pos[0] + (((i >> 3) & 1) << (level - 1));
            sub[1] = pos[1] + (((i >> 2) & 1) << (level - 1));
            sub[2] = pos[2] + (((i >> 1) & 1) << (level - 1));
            sub[3] = pos[3] + ((i & 1) << (level - 1));
            fn_8048E47C(node->child[i], sub, level - 1, box, sum);
        }
"""
def body47(form):
    g1 = "".join("    a%d = %s - box->col0[%d];\n" % (k, ("(1 << level) + pos[%d]" if form == "sp" else "pos[%d] + (1 << level)") % k, k) for k in range(4))
    g2 = "".join("    a%d = pos[%d] - box->col1[%d];\n" % (k, k, k) for k in range(4))
    g3 = "".join("    a%d = pos[%d] - box->col0[%d];\n" % (k, k, k) for k in range(4))
    g4 = "".join("    b%d = box->col1[%d] - (%s);\n" % (k, k, ("(1 << level) + pos[%d]" if form == "sp" else "pos[%d] + (1 << level)") % k) for k in range(4))
    return """    s32 a0, a1, a2, a3;
    s32 b0, b1, b2, b3;

    if (!node) {
        return;
    }
""" + g1 + """    if (a0 <= 0 || a1 <= 0 || a2 <= 0 || a3 <= 0) {
        return;
    }
""" + g2 + """    if (a0 >= 0 || a1 >= 0 || a2 >= 0 || a3 >= 0) {
        return;
    }
""" + g3 + g4 + """    if (a0 >= 0 && a1 >= 0 && a2 >= 0 && a3 >= 0 && b0 >= 0 && b1 >= 0 && b2 >= 0 && b3 >= 0) {
        fn_8048D9C8(sum, sum, &node->leaf);
    } else if (level > 0) {
""" + LOOP47 + """    }
"""
def body47b(form):
    # the inner group as two tests in turn
    g1 = "".join("    a%d = %s - box->col0[%d];\n" % (k, ("(1 << level) + pos[%d]" if form == "sp" else "pos[%d] + (1 << level)") % k, k) for k in range(4))
    g2 = "".join("    a%d = pos[%d] - box->col1[%d];\n" % (k, k, k) for k in range(4))
    g3 = "".join("        a%d = pos[%d] - box->col0[%d];\n" % (k, k, k) for k in range(4))
    g4 = "".join("        a%d = box->col1[%d] - (%s);\n" % (k, k, ("(1 << level) + pos[%d]" if form == "sp" else "pos[%d] + (1 << level)") % k) for k in range(4))
    return """    s32 a0, a1, a2, a3;

    if (!node) {
        return;
    }
""" + g1 + """    if (a0 <= 0 || a1 <= 0 || a2 <= 0 || a3 <= 0) {
        return;
    }
""" + g2 + """    if (a0 >= 0 || a1 >= 0 || a2 >= 0 || a3 >= 0) {
        return;
    }
    {
        s32 inside = 0;

""" + g3 + """        if (a0 >= 0 && a1 >= 0 && a2 >= 0 && a3 >= 0) {
""" + g4.replace("        a", "            a") + """            if (a0 >= 0 && a1 >= 0 && a2 >= 0 && a3 >= 0) {
                inside = 1;
            }
        }
        if (inside) {
            fn_8048D9C8(sum, sum, &node->leaf);
            return;
        }
    }
    if (level > 0) {
""" + LOOP47 + """    }
"""
for fk in ("ps", "sp"):
    for sk, sv in SIG47.items():
        REPL["s47_%s_%s" % (fk, sk)] = [(OLDFN2, sv + NL + body47(fk) + "}" + NL)]
        REPL["t47_%s_%s" % (fk, sk)] = [(OLDFN2, sv + NL + body47b(fk) + "}" + NL)]
SCORE = ["fn_8048E300", "fn_8048E47C"]
