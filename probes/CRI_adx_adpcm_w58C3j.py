"""Wave 58 (C3): both stereo decoders walking local copies of the source and output pointers.
Retail's graphs behave as if two or three more coalesced nodes were live through the whole
function (colsim with phantom neighbours: 26 wrong registers -> 2-4); a pointer copied from a
parameter and then stepped is coalesced into the parameter's node, which is coalesced into the
argument register, and both keep their neighbours."""
import os, itertools
SCORE = ["fn_803C4ADC", "fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
def body(name):
    h = "s32 %s(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n" % name
    a = _s.index(h)
    return _s[a:_s.index("\n}\n", a) + 3]
A = body("fn_803C4ADC")
D = body("fn_803C4D3C")
import re
def cp(f, which, first):
    decl, init = [], []
    if "p" in which:
        decl.append("    s8 *p;\n"); init.append("    p = src;\n")
        f = re.sub(r"\bsrc\b", "p", f.split("{\n", 1)[1]); f = None if f is None else f
    return decl, init
def make(f, which, first):
    head, rest = f.split("{\n", 1)
    decl, init = [], []
    if "p" in which:
        decl.append("    s8 *p;\n"); init.append("    p = src;\n")
        rest = re.sub(r"\bsrc\b", "p", rest)
    if "o" in which:
        decl += ["    s16 *oL;\n", "    s16 *oR;\n"]; init += ["    oL = dstL;\n", "    oR = dstR;\n"]
        rest = re.sub(r"\bdstL\b", "oL", rest); rest = re.sub(r"\bdstR\b", "oR", rest)
    if "k" in which:
        decl.append("    s16 *pk;\n"); init.append("    pk = key;\n")
        rest = re.sub(r"\*key\b", "*pk", rest)
    i = rest.index("\n\n")
    d = rest[:i + 1]
    rest = rest[i + 1:]
    d = ("".join(decl) + d) if first else (d + "".join(decl))
    j = rest.index("    nblk = nsmpl / 2;\n")
    rest = rest[:j] + "".join(init) + rest[j:]
    return head + "{\n" + d + rest
REPL = {"base": [(A, A)]}
for w in ("p", "o", "po", "pk", "pok", "k", "ok"):
    for first in (0, 1):
        REPL["a%s%d" % (w, first)] = [(A, make(A, w, first))]
        REPL["d%s%d" % (w, first)] = [(D, make(D, w, first))]
