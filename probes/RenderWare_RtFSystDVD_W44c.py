# Wave 44: the DVD read (fn_8047AC10): the loop's position as a local (retail keeps its high word
# in r0 from the test to the refill), used or not by the refill, at loop and function scope.
import itertools, importlib.util, os
def _load(n):
    p = os.path.join(os.path.dirname(__file__), n + ".py")
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load("RenderWare_RtFSystDVD_W44"); _b = _load("RenderWare_RtFSystDVD_W44b")
SCORE = ["fn_8047AC10"]
H = "        fn_80377BC0();\n"
FD = "    s32 retries;\n"
def test(scope, lenlocal, form):
    d = ""
    if scope == "loop":
        d = "        s64 position;\n" + ("        s64 length;\n" if lenlocal else "") + "\n"
    L = "length" if lenlocal else "file->length"
    out = d + H + "        position = file->position;\n"
    if form == "or":
        if lenlocal: out += "        length = file->length;\n"
        out += "        if (position < 0 || !(position < %s)) {\n            return 0;\n        }\n" % L
    else:
        out += "        if (position < 0) {\n            return 0;\n        }\n"
        if lenlocal: out += "        length = file->length;\n"
        out += "        if (!(position < %s)) {\n            return 0;\n        }\n" % L
    return out
def refill(usepos, uselen):
    P = "position" if usepos else "file->position"
    L = "length" if uselen else "file->length"
    return "            s32 end = (%s + 31) & ~31;\n            s32 offset = %s - fileMisalign;\n            s32 count = file->bufferSize;\n" % (L, P)
REPL = {}
for scope in ("loop", "fn"):
    for lenlocal in (0, 1):
        for form in ("or", "two"):
            for usepos in (0, 1):
                for uselen in ((0, 1) if lenlocal else (0,)):
                    rep = [(_m.TOLD, test(scope, lenlocal, form)), (_m.ROLD, refill(usepos, uselen)), (_b.COLD, _b.C["c1"])]
                    if scope == "fn":
                        rep.append((FD, FD + "    s64 position;\n" + ("    s64 length;\n" if lenlocal else "")))
                    REPL["%s_l%d_%s_p%d_u%d" % (scope, lenlocal, form, usepos, uselen)] = rep
