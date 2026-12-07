"""Wave 54 (R4): fn_8048A96C's first copy pins the source loads behind the flag store; the source
width and height read into declared locals ahead of the flag update (standalone must stay 0)."""
SCORE = ["fn_8048A790", "fn_8048A96C"]
import itertools as _it
S = {"dw": "    destWidth = destImage->width;\n",
     "dh": "    destHeight = destImage->height;\n",
     "sy": "    srcY = 0;\n",
     "fl": "    destImage->flags |= sourceImage->flags & 2;\n",
     "w": "    width = sourceImage->width;\n",
     "xs": "    xStep = 65536.0f * ((f32)width / (f32)destWidth);\n",
     "h": "    height = sourceImage->height;\n",
     "ys": "    yStep = 65536.0f * ((f32)height / (f32)destHeight);\n"}
OLD = "".join(S[k] for k in ["dw", "dh", "sy", "fl"]) + "    xStep = 65536.0f * ((f32)sourceImage->width / (f32)destWidth);\n" + S["h"] + S["ys"]
HD = "    s32 height;\n"
REPL = {}
for p in _it.permutations(["dw", "dh", "sy", "fl", "w", "h"]):
    i = p.index
    if i("w") > i("fl") and i("h") > i("fl"):
        continue
    body = "".join(S[k] for k in p) + S["xs"] + S["ys"]
    for dn, dd in {"wa": HD + "    s32 width;\n", "wb": "    s32 width;\n" + HD}.items():
        REPL["_".join(p) + "_" + dn] = [(OLD, body), (HD, dd)]
