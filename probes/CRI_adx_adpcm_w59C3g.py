"""Wave 59 (C3): fn_803C4ADC from the save/restore form (w59C3f bend_nopr) with the climbed
declaration order (33 rows): the low-nibble table through a declared pointer, so its address is
numbered among the declared locals (below the entry conversions of k0/k1) and pushed before them
(colsim: the table's addi takes r9 from k0 because it is pushed after it)."""
import os, re
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
def fn(path):
    t = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    a = t.index(HEAD)
    return t[a:t.index("\n}\n", a) + 3]
ROFN = fn(os.path.join(_root, "src", "CRI", "adx_adpcm.c"))
OFN = fn(os.path.join(_root, "build", "t", "v1_ref.c"))
DECLS = re.match(r"((?:    [^\n=(]*[ *]\w+( = [^;]*)?;\n)+)\n", OFN[len(HEAD):]).group(1).splitlines(keepends=True)
REST = OFN[len(HEAD) + len("".join(DECLS)):]
REPL = {"base": [(ROFN, OFN)]}
for cq in ("const s32", "s32"):
    for init in ("decl", "top"):
        for pos in range(0, len(DECLS) + 1):
            d = DECLS[:]
            if init == "decl":
                d.insert(pos, "    %s *tbl = lbl_80515A00;\n" % cq)
                rest = REST
            else:
                d.insert(pos, "    %s *tbl;\n" % cq)
                rest = REST.replace("    nblk = nsmpl / 2;\n", "    tbl = lbl_80515A00;\n    nblk = nsmpl / 2;\n", 1)
            rest = rest.replace("lbl_80515A00[", "tbl[")
            REPL["%s_%s_%d" % (cq.replace(" ", ""), init, pos)] = [(ROFN, HEAD + "".join(d) + rest)]
