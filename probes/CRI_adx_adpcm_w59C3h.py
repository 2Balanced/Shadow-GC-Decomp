"""Wave 59 (C3): fn_803C4ADC from w59C3g (save/restore of the history pointers, the table read
through a declared pointer): colsim says the table's address must be pushed before the block-loop
locals (it takes r31 when pushed last); a declared pointer with one definition is substituted by
the front end, so these give it a second definition (to keep it a declared local with a local's
index), combined with the declaration order colsim derives from retail's colours (s2L, s2R, s1R,
s1L, i, dL, dR, scaleL, scaleR first to last)."""
import os, re, itertools
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
def fn(path):
    t = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    a = t.index(HEAD)
    return t[a:t.index("\n}\n", a) + 3]
ROFN = fn(os.path.join(_root, "src", "CRI", "adx_adpcm.c"))
OFN = fn(os.path.join(_root, "build", "t", "v2.c"))
DECLS = re.match(r"((?:    [^\n=(]*[ *]\w+( = [^;]*)?;\n)+)\n", OFN[len(HEAD):]).group(1).splitlines(keepends=True)
REST = OFN[len(HEAD) + len("".join(DECLS)):]
D = {re.search(r"(\w+)( = [^;]*)?;", d).group(1): d for d in DECLS}
REPL = {"base": [(ROFN, OFN)]}
CORE = ["s2L", "s2R", "s1R", "s1L", "i", "dL", "dR", "scaleL", "scaleR"]
TOP = "    for (i = 0; i < nblk; i++) {\n"
BEND = "        histL = hL;\n"
def body(order, tblform):
    d = [D[n] for n in order]
    rest = REST
    if tblform == "sub":
        d = [x if not x.strip().startswith("const s32 *tbl") else x for x in d]
    elif tblform == "twice_top":
        d = [("    const s32 *tbl;\n" if "tbl" in x else x) for x in d]
        rest = rest.replace("    nblk = nsmpl / 2;\n", "    tbl = lbl_80515A00;\n    nblk = nsmpl / 2;\n", 1)
        rest = rest.replace(TOP, TOP + "        tbl = lbl_80515A00;\n")
    elif tblform == "twice_bend":
        rest = rest.replace(BEND, "        tbl = lbl_80515A00;\n" + BEND)
    elif tblform == "twice_btop":
        rest = rest.replace(TOP, TOP + "        tbl = lbl_80515A00;\n")
    return HEAD + "".join(d) + rest
others = ["nblk", "j", "v1R", "hL", "hR"]
for tblform in ("sub", "twice_top", "twice_bend", "twice_btop"):
    for k, pos in enumerate((0, 4, 9)):
        for tpos in ("last", "first"):
            o = CORE[:]
            for n in reversed(others):
                o.insert(pos, n)
            o = o + ["tbl"] if tpos == "last" else ["tbl"] + o
            REPL["%s_p%d_%s" % (tblform, pos, tpos)] = [(ROFN, body(o, tblform))]
