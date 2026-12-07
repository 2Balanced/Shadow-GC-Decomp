"""Wave 54 (R4): fn_8048A790/fn_8048A96C prologue statement orders (scores both: the standalone
matches, the first inlined copy in fn_8048A96C pins the source loads behind the flag store)."""
SCORE = ["fn_8048A790", "fn_8048A96C"]
import itertools as _it
S = {"dw": "    destWidth = destImage->width;\n",
     "dh": "    destHeight = destImage->height;\n",
     "sy": "    srcY = 0;\n",
     "fl": "    destImage->flags |= sourceImage->flags & 2;\n",
     "xs": "    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);\n",
     "h": "    height = sourceImage->height;\n",
     "ys": "    yStep = 65536.0f * ((f32)height / (f32)destHeight);\n"}
ORIG = ["dw", "dh", "sy", "fl", "xs", "h", "ys"]
OLD = "".join(S[k] for k in ORIG)
REPL = {}
for p in _it.permutations(ORIG):
    i = p.index
    if i("dw") > i("xs") or i("dh") > i("ys") or i("h") > i("ys"):
        continue
    if list(p) == ORIG:
        continue
    REPL["_".join(p)] = [(OLD, "".join(S[k] for k in p))]
