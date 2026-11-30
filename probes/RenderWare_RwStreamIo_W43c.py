# Wave 43: RwStreamOpen (fn_80481368): copies of the initialiser's parameters as locals of their own.
import os, itertools
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwStreamIo.c"), encoding="utf-8").read()
_a = _src.index("static inline RwStream *StreamInitialize(")
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
SCORE = ["fn_80481368"]
REPL = {}
HEAD = "    RwStream *result = NULL;\n"
for sel in range(1, 16):
    names = [n for i, n in enumerate(("type", "accessType", "data", "stream")) if sel & (1 << i)]
    for pos in ("before", "after"):
        body = OLD
        decl = ""
        for n in names:
            ty = {"type": "s32", "accessType": "s32", "data": "const void *", "stream": "RwStream *"}[n]
            decl += "    %s %s%s = %s_;\n" % (ty, "" if ty.endswith("*") else " ", n, n)
        # rename the parameters
        sig = body[:body.index("{") + 1]
        rest = body[body.index("{") + 1:]
        for n in names:
            sig = sig.replace(" %s," % n, " %s_," % n).replace("*%s," % n, "*%s_," % n).replace("*%s)" % n, "*%s_)" % n)
        if pos == "before":
            rest = rest.replace(HEAD, decl + HEAD, 1)
        else:
            rest = rest.replace(HEAD, HEAD + decl, 1)
        REPL["cp_%s_%s" % ("".join(n[0] for n in names), pos)] = [(OLD, sig + rest)]
