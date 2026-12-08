"""Wave 59 (C3): fn_803C4ADC from v2 (save/restore of the history pointers, table through a
declared pointer, 30 rows): retail colours the table's address after scaleR (r22), i.e. it is
pushed before the block-loop locals, which a back-end temporary (index above every local) never
is. A copy coalesced into it would give it the lower index (wave 57 C5: coalesced copies keep
the lower index), so these keep `tbl` a declared local fed by a copy: through an inline's result,
under opt_propagation off, or with a second definition."""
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
REPL = {"base": [(ROFN, OFN)]}
INL = "static inline const s32 *AdpcmTable(void) {\n    return lbl_80515A00;\n}\n\n"
TD = "    const s32 *tbl = lbl_80515A00;\n"
def V(decls, rest, pr=(), pre=""):
    p1 = "".join("#pragma %s off\n" % p for p in pr)
    p2 = "".join("#pragma %s reset\n" % p for p in pr)
    return [(ROFN, pre + p1 + HEAD + "".join(decls) + rest + p2)]
for pos in (0, len(DECLS)):
    d0 = [x for x in DECLS if x != TD]
    for form in ("np", "inl", "inlnp", "twice"):
        d = d0[:]
        rest = REST
        pre = ""
        pr = ()
        if form == "np":
            d.insert(pos, TD); pr = ("opt_propagation",)
        elif form == "inl":
            d.insert(pos, "    const s32 *tbl = AdpcmTable();\n"); pre = INL
        elif form == "inlnp":
            d.insert(pos, "    const s32 *tbl = AdpcmTable();\n"); pre = INL; pr = ("opt_propagation",)
        elif form == "twice":
            d.insert(pos, "    const s32 *tbl;\n")
            rest = rest.replace("    nblk = nsmpl / 2;\n", "    tbl = lbl_80515A00;\n    nblk = nsmpl / 2;\n", 1)
            rest = rest.replace("        histL = hL;\n", "        tbl = lbl_80515A00;\n        histL = hL;\n")
        REPL["%s_%d" % (form, pos)] = V(d, rest, pr, pre)
# the table's own save/restore: tbl keeps a declared local's index, t2 is one more coalesced copy
for pos in (0, 7, len(DECLS) - 1):
    for t2pos in ("after", "end"):
        d0 = [x for x in DECLS if x != TD]
        d = d0[:]
        d.insert(pos, TD)
        if t2pos == "after":
            d.insert(pos + 1, "    const s32 *t2 = tbl;\n")
        else:
            d.append("    const s32 *t2 = tbl;\n")
        rest = REST.replace("        histL = hL;\n", "        tbl = t2;\n        histL = hL;\n")
        REPL["sr_%d_%s" % (pos, t2pos)] = V(d, rest)
        rest2 = REST.replace("        histL = hL;\n", "        histL = hL;\n        histR = hR;\n        tbl = t2;\n").replace("        histL = hL;\n        histR = hR;\n        histR = hR;\n", "        histL = hL;\n        histR = hR;\n")
        REPL["sr2_%d_%s" % (pos, t2pos)] = V(d, rest2)
