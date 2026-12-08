"""Wave 59 (C3): fn_803C4ADC: retail's graph colours exactly like ours with K = 27 (colsim: 52
wrong -> 24, 7 after a declaration-order climb), i.e. two more never-pushed neighbours on every
value live across the block loop. Candidates: per-block copies of the stepped pointers (the inner
loop walks a copy set at the top of the block and written back at its end; both copies coalesce
into the argument register and stay neighbours)."""
import os, re
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
TOP = "    for (i = 0; i < nblk; i++) {\n"
INNER = "        for (j = 0; j < 16; j++) {\n"
BEND = "        src += 0x12;\n    }\n"
DECL = "    s32 dL;\n"
REPL = {"base": [(OFN, OFN)]}
def make(ptrs, at="top", back="end", decl_first=False):
    head, body = OFN.split("{\n", 1)
    i = body.index(TOP)
    pre, loop = body[:i], body[i:]
    k = loop.index(INNER)
    e = loop.index(BEND)
    blockhead, inner, tail = loop[:k], loop[k:e], loop[e:]
    names = {"dstL": "oL", "dstR": "oR", "src": "p"}
    decl = "".join("    %s *%s;\n" % ("s8" if p == "src" else "s16", names[p]) for p in ptrs)
    cp = "".join("        %s = %s;\n" % (names[p], p) for p in ptrs)
    bk = "".join("        %s = %s;\n" % (p, names[p]) for p in ptrs)
    for p in ptrs:
        inner = re.sub(r"\b%s\b" % p, names[p], inner)
    if at == "top":
        blockhead = blockhead.replace(TOP, TOP + cp)
    else:
        inner = cp + inner
    if back == "end":
        tail = bk + tail
    else:
        tail = tail.replace(BEND, BEND.replace("    }\n", bk + "    }\n"))
    if decl_first:
        pre = decl + pre
    else:
        pre = pre.replace(DECL, DECL + decl)
    return [(OFN, head + "{\n" + pre + blockhead + inner + tail)]
for ptrs in (("dstL", "dstR"), ("dstR", "dstL"), ("src",), ("dstL",)):
    for at in ("top", "inner"):
        for df in (0, 1):
            REPL["%s_%s_%d" % ("".join(p[-1] for p in ptrs), at, df)] = make(ptrs, at, "end", df)
