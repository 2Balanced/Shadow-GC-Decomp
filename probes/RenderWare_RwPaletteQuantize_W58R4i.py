# Wave 58 R4: fn_8048F5D0 (150 rows): retail loads pq->root ahead of the position's zeroing and the
# leaf's clearing before each box sum, as an argument evaluated before an inline helper's body.
SCORE = ["fn_8048F5D0", "fn_8048E748", "fn_8048E300", "fn_8048F1E4", "fn_8048DAC8"]
HELPER = """/* Sums a box's leaves into a cleared leaf. */
static inline void PalQuantBoxSum(rwPalQuantNode *root, rwPalQuantBox *box, rwPalQuantLeaf *leaf) {
    s32 pos[4];

    pos[0] = 0;
    pos[1] = 0;
    pos[2] = 0;
    pos[3] = 0;
    fn_8048D880(leaf);
    fn_8048E47C(root, pos, palQuantDepth, box, leaf);
}

"""
HELPER2 = """/* Gives a box's leaves its palette index. */
static inline void PalQuantBoxIndex(rwPalQuantNode *root, rwPalQuantBox *box, s32 index) {
    s32 pos[4];

    pos[0] = 0;
    pos[1] = 0;
    pos[2] = 0;
    pos[3] = 0;
    fn_8048E300(root, pos, palQuantDepth, box, index);
}

"""
_ANCH = "/* _rwPalQuantResolvePalette: up to maxColors colours, every leaf when there are few enough. */\n"
B1_OLD = """        {
            s32 pos[4];

            pq->Mbox[0].col0[0] = 0;
            pq->Mbox[0].col0[1] = 0;
            pq->Mbox[0].col0[2] = 0;
            pq->Mbox[0].col0[3] = 0;
            pq->Mbox[0].col1[0] = 1 << palQuantDepth;
            pq->Mbox[0].col1[1] = 1 << palQuantDepth;
            pq->Mbox[0].col1[2] = 1 << palQuantDepth;
            pq->Mbox[0].col1[3] = 1 << palQuantDepth;
            pos[0] = 0;
            pos[1] = 0;
            pos[2] = 0;
            pos[3] = 0;
            fn_8048D880(&pq->Mvol[0]);
            fn_8048E47C(pq->root, pos, palQuantDepth, &pq->Mbox[0], &pq->Mvol[0]);
            pq->Mvv[0] = pq->Mvol[0].var;
        }
"""
B1_NEW = """        pq->Mbox[0].col0[0] = 0;
        pq->Mbox[0].col0[1] = 0;
        pq->Mbox[0].col0[2] = 0;
        pq->Mbox[0].col0[3] = 0;
        pq->Mbox[0].col1[0] = 1 << palQuantDepth;
        pq->Mbox[0].col1[1] = 1 << palQuantDepth;
        pq->Mbox[0].col1[2] = 1 << palQuantDepth;
        pq->Mbox[0].col1[3] = 1 << palQuantDepth;
        PalQuantBoxSum(pq->root, &pq->Mbox[0], &pq->Mvol[0]);
        pq->Mvv[0] = pq->Mvol[0].var;
"""
B2_OLD = """            if (fn_8048E988(pq->root, &pq->Mvol[next], &pq->Mbox[next], &pq->Mbox[i])) {
                s32 pos1[4];
                s32 pos2[4];

                pos1[0] = 0;
                pos1[1] = 0;
                pos1[2] = 0;
                pos1[3] = 0;
                fn_8048D880(&pq->Mvol[next]);
                fn_8048E47C(pq->root, pos1, palQuantDepth, &pq->Mbox[next], &pq->Mvol[next]);
                pos2[0] = 0;
                pos2[1] = 0;
                pos2[2] = 0;
                pos2[3] = 0;
                fn_8048D880(&pq->Mvol[i]);
                fn_8048E47C(pq->root, pos2, palQuantDepth, &pq->Mbox[i], &pq->Mvol[i]);
"""
B2_NEW = """            if (fn_8048E988(pq->root, &pq->Mvol[next], &pq->Mbox[next], &pq->Mbox[i])) {
                PalQuantBoxSum(pq->root, &pq->Mbox[next], &pq->Mvol[next]);
                PalQuantBoxSum(pq->root, &pq->Mbox[i], &pq->Mvol[i]);
"""
B3_OLD = """        for (i = 0; i < maxColors; i++) {
            s32 pos[4];

            pos[0] = 0;
            pos[1] = 0;
            pos[2] = 0;
            pos[3] = 0;
            fn_8048E300(pq->root, pos, palQuantDepth, &pq->Mbox[i], i);
"""
B3_NEW = """        for (i = 0; i < maxColors; i++) {
            PalQuantBoxIndex(pq->root, &pq->Mbox[i], i);
"""
E_OLD = """        pos[0] = 0;
        pos[1] = 0;
        pos[2] = 0;
        pos[3] = 0;
        fn_8048D880(&lower);
        fn_8048E47C(root, pos, palQuantDepth, &half, &lower);
"""
E_NEW = "        PalQuantBoxSum(root, &half, &lower);\n"
H1 = [(_ANCH, HELPER + _ANCH), (B1_OLD, B1_NEW), (B2_OLD, B2_NEW)]
REPL = {"cur": [], "h1": H1, "h2": H1 + [(_ANCH, HELPER2 + _ANCH), (B3_OLD, B3_NEW)]}
# The count as a local copied from maxColors (retail colours it after i and before next; a
# parameter is numbered below every local).
import os as _os, re as _re
_SRC = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "src", "RenderWare",
                          "RwPaletteQuantize.c"), "rb").read().decode().replace("\r\n", "\n")
for _o, _n in REPL["h2"]:
    _SRC = _SRC.replace(_o, _n, 1)
_FN0 = "s32 fn_8048F5D0(RwRGBA *palette, s32 maxColors, rwPalQuant *pq) {\n"
_I = _SRC.index(_FN0)
_FN = _SRC[_I:_SRC.index("\n}\n", _I) + 3]
def _count(decls, name="count"):
    body = _FN[len(_FN0):]
    body = body.replace("    s32 numColors;\n    s32 i;\n", "@@DECL@@")
    body = body.replace("    numColors = fn_8048EEFC(pq->root, palQuantDepth);\n    if (numColors <= maxColors) {\n        maxColors = numColors;\n",
                        "    leaves = fn_8048EEFC(pq->root, palQuantDepth);\n    if (leaves <= %s) {\n        %s = leaves;\n" % (name, name))
    body = _re.sub(r"\bmaxColors\b", name, body)
    body = body.replace("@@DECL@@", decls)
    return REPL["h2"] + [(_FN, _FN0 + body)]
REPL["c1"] = _count("    s32 count = maxColors;\n    s32 leaves;\n    s32 i;\n")
REPL["c2"] = _count("    s32 leaves;\n    s32 count = maxColors;\n    s32 i;\n")
REPL["c3"] = _count("    s32 leaves;\n    s32 i;\n    s32 count = maxColors;\n")
REPL["c4"] = _count("    s32 i;\n    s32 count = maxColors;\n    s32 leaves;\n")
# The final loop: the leaf colour's expansion (fn_8048DAC8's body gives green/alpha swapped and the
# constants in another order; PalQuantLeafColour's is the one fn_8048F1E4's expansions match) and
# fn_8048E300's index as s32 (retail passes i unconverted).
_C1 = REPL["c1"]
_PLC = [("            fn_8048DAC8(&palette[i], &pq->Mvol[i]);\n", "            PalQuantLeafColour(&palette[i], &pq->Mvol[i]);\n")]
_IDX = [("static inline void PalQuantBoxIndex(rwPalQuantNode *root, rwPalQuantBox *box, s32 index) {",
         "static inline void PalQuantBoxIndex(rwPalQuantNode *root, rwPalQuantBox *box, u8 index) {")]
_E300 = [("void fn_8048E300(rwPalQuantNode *node, s32 *pos, s32 level, const rwPalQuantBox *box,\n                 u8 index) {",
          "void fn_8048E300(rwPalQuantNode *node, s32 *pos, s32 level, const rwPalQuantBox *box,\n                 s32 index) {")]
REPL["d_plc"] = _C1 + _PLC
REPL["d_e300"] = _C1 + _E300
REPL["d_both"] = _C1 + _PLC + _E300
REPL["d_idx"] = _C1 + _IDX
