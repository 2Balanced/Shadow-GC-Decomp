# Wave 43: the box sum walk (fn_8048E47C): the position non-const, the box tests' differences in
# locals before each test (early returns), and the inner box test's spellings.
import os, itertools
NL = chr(10)
SCORE = ["fn_8048E47C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwPaletteQuantize.c"), encoding="utf-8").read()
_a2 = _src.index("void fn_8048E47C(rwPalQuantNode *node, const s32 *pos, s32 level, const rwPalQuantBox *box,")
_b2 = _src.index(NL + "}" + NL, _a2) + 3
OLDFN2 = _src[_a2:_b2]
SIG = """void fn_8048E47C(rwPalQuantNode *node, s32 *pos, s32 level, const rwPalQuantBox *box,
                 rwPalQuantLeaf *sum) {"""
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
def g(name, fmt):
    return "".join(("    %s%d = " % (name, k)) + fmt.format(k=k) + ";" + NL for k in range(4))
PS = "pos[{k}] + (1 << level)"
SP = "(1 << level) + pos[{k}]"
def body(form, decl, inner):
    up = PS if form == "ps" else SP
    g1 = g("a", up + " - box->col0[{k}]")
    g2 = g("a", "pos[{k}] - box->col1[{k}]")
    if inner == "ab":
        g3 = g("a", "pos[{k}] - box->col0[{k}]") + g("b", "box->col1[{k}] - (" + up + ")")
        test = "    if (a0 >= 0 && a1 >= 0 && a2 >= 0 && a3 >= 0 && b0 >= 0 && b1 >= 0 && b2 >= 0 && b3 >= 0) {" + NL
    elif inner == "ba":
        g3 = g("b", "pos[{k}] - box->col0[{k}]") + g("a", "box->col1[{k}] - (" + up + ")")
        test = "    if (b0 >= 0 && b1 >= 0 && b2 >= 0 && b3 >= 0 && a0 >= 0 && a1 >= 0 && a2 >= 0 && a3 >= 0) {" + NL
    else:  # bc: two new sets
        g3 = g("b", "pos[{k}] - box->col0[{k}]") + g("c", "box->col1[{k}] - (" + up + ")")
        test = "    if (b0 >= 0 && b1 >= 0 && b2 >= 0 && b3 >= 0 && c0 >= 0 && c1 >= 0 && c2 >= 0 && c3 >= 0) {" + NL
    return decl + NL + "    if (!node) {" + NL + "        return;" + NL + "    }" + NL + g1 + \
        "    if (a0 <= 0 || a1 <= 0 || a2 <= 0 || a3 <= 0) {" + NL + "        return;" + NL + "    }" + NL + g2 + \
        "    if (a0 >= 0 || a1 >= 0 || a2 >= 0 || a3 >= 0) {" + NL + "        return;" + NL + "    }" + NL + g3 + test + \
        "        fn_8048D9C8(sum, sum, &node->leaf);" + NL + "    } else if (level > 0) {" + NL + LOOP47 + "    }" + NL
DECLS = {
 "ab": "    s32 a0, a1, a2, a3;\n    s32 b0, b1, b2, b3;\n",
 "ba": "    s32 b0, b1, b2, b3;\n    s32 a0, a1, a2, a3;\n",
 "abc": "    s32 a0, a1, a2, a3;\n    s32 b0, b1, b2, b3;\n    s32 c0, c1, c2, c3;\n",
 "cba": "    s32 c0, c1, c2, c3;\n    s32 b0, b1, b2, b3;\n    s32 a0, a1, a2, a3;\n",
}
REPL = {}
for form in ("ps", "sp"):
    for inner in ("ab", "ba"):
        for dk in ("ab", "ba"):
            REPL["%s_%s_%s" % (form, inner, dk)] = [(OLDFN2, SIG + NL + body(form, DECLS[dk], inner) + "}" + NL)]
    for dk in ("abc", "cba"):
        REPL["%s_bc_%s" % (form, dk)] = [(OLDFN2, SIG + NL + body(form, DECLS[dk], "bc") + "}" + NL)]
def body2(form, decl, names, style):
    up = PS if form == "ps" else SP
    n1, n2, n3, n4 = names
    g1 = g(n1, up + " - box->col0[{k}]")
    g2 = g(n2, "pos[{k}] - box->col1[{k}]")
    g3 = g(n3, "pos[{k}] - box->col0[{k}]")
    g4 = g(n4, "box->col1[{k}] - (" + up + ")")
    def all_(n, op):
        return " && ".join("%s%d %s 0" % (n, k, op) for k in range(4))
    def any_(n, op):
        return " || ".join("%s%d %s 0" % (n, k, op) for k in range(4))
    head = decl + NL + "    if (!node) {" + NL + "        return;" + NL + "    }" + NL + g1 + \
        "    if (" + any_(n1, "<=") + ") {" + NL + "        return;" + NL + "    }" + NL + g2 + \
        "    if (" + any_(n2, ">=") + ") {" + NL + "        return;" + NL + "    }" + NL
    if style == "nest":
        mid = g3 + "    if (" + all_(n3, ">=") + ") {" + NL + g4.replace("    ", "        ", 4) if False else None
        mid = g3 + "    if (" + all_(n3, ">=") + ") {" + NL + "".join("    " + l + NL for l in g4.rstrip(NL).split(NL)) + \
            "        if (" + all_(n4, ">=") + ") {" + NL + "            fn_8048D9C8(sum, sum, &node->leaf);" + NL + \
            "            return;" + NL + "        }" + NL + "    }" + NL
        tail = "    if (level > 0) {" + NL + LOOP47 + "    }" + NL
        return head + mid + tail
    if style == "goto":
        mid = g3 + "    if (" + all_(n3, ">=") + ") {" + NL + "".join("    " + l + NL for l in g4.rstrip(NL).split(NL)) + \
            "        if (" + all_(n4, ">=") + ") {" + NL + "            fn_8048D9C8(sum, sum, &node->leaf);" + NL + \
            "            return;" + NL + "        }" + NL + "    }" + NL
        return head + mid + "    if (level <= 0) {" + NL + "        return;" + NL + "    }" + NL + "    {" + NL + LOOP47 + "    }" + NL
D2 = {
 "a1": ("    s32 a0, a1, a2, a3;\n", "aaaa"),
 "a2": ("    s32 a0, a1, a2, a3;\n    s32 b0, b1, b2, b3;\n", "aaab"),
 "a3": ("    s32 a0, a1, a2, a3;\n    s32 b0, b1, b2, b3;\n", "aabb"),
 "a4": ("    s32 b0, b1, b2, b3;\n    s32 a0, a1, a2, a3;\n", "aabb"),
 "a5": ("    s32 a0, a1, a2, a3;\n    s32 b0, b1, b2, b3;\n", "abab"),
 "a6": ("    s32 a0, a1, a2, a3;\n    s32 b0, b1, b2, b3;\n", "aaba"),
}
for form in ("ps", "sp"):
    for dk, (decl, nm) in D2.items():
        for style in ("nest", "goto"):
            REPL["n_%s_%s_%s" % (form, dk, style)] = [(OLDFN2, SIG + NL + body2(form, decl, list(nm), style) + "}" + NL)]
# nest: with a size local, and the fourth group's spelling
def body3(sizevar, g4form, decl):
    up = "pos[{k}] + size" if sizevar else PS
    g1 = g("a", up + " - box->col0[{k}]")
    g2 = g("a", "pos[{k}] - box->col1[{k}]")
    g3 = g("a", "pos[{k}] - box->col0[{k}]")
    if g4form == "paren":
        g4 = g("a", "box->col1[{k}] - (" + up + ")")
    else:
        g4 = g("a", "box->col1[{k}] - pos[{k}] - " + ("size" if sizevar else "(1 << level)"))
    def all_(op):
        return " && ".join("a%d %s 0" % (k, op) for k in range(4))
    def any_(op):
        return " || ".join("a%d %s 0" % (k, op) for k in range(4))
    pre = decl + NL + "    if (!node) {" + NL + "        return;" + NL + "    }" + NL
    if sizevar:
        pre += "    size = 1 << level;" + NL
    return pre + g1 + "    if (" + any_("<=") + ") {" + NL + "        return;" + NL + "    }" + NL + g2 + \
        "    if (" + any_(">=") + ") {" + NL + "        return;" + NL + "    }" + NL + \
        g3 + "    if (" + all_(">=") + ") {" + NL + "".join("    " + l + NL for l in g4.rstrip(NL).split(NL)) + \
        "        if (" + all_(">=") + ") {" + NL + "            fn_8048D9C8(sum, sum, &node->leaf);" + NL + \
        "            return;" + NL + "        }" + NL + "    }" + NL + "    if (level > 0) {" + NL + LOOP47 + "    }" + NL
for sv in (0, 1):
    for gf in ("paren", "flat"):
        for dk, decl in {"s1": "    s32 size;\n    s32 a0, a1, a2, a3;\n", "s2": "    s32 a0, a1, a2, a3;\n    s32 size;\n"}.items():
            if not sv:
                decl = "    s32 a0, a1, a2, a3;\n"
            REPL["m_%d_%s_%s" % (sv, gf, dk)] = [(OLDFN2, SIG + NL + body3(sv, gf, decl) + "}" + NL)]
