# Wave 44: the DVD read (fn_8047AC10): copy propagation off (and with dead assignments off), the
# position and length as locals of the loop or the function in both declaration orders, used or
# not by the refill.
import itertools, importlib.util, os
def _load(n):
    p = os.path.join(os.path.dirname(__file__), n + ".py")
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_m = _load("RenderWare_RtFSystDVD_W44"); _b = _load("RenderWare_RtFSystDVD_W44b"); _c = _load("RenderWare_RtFSystDVD_W44c"); _d = _load("RenderWare_RtFSystDVD_W44d")
SCORE = ["fn_8047AC10"]
H = "        fn_80377BC0();\n"
REPL = {}
for pk in ("prop", "prop+dead", "prop+life"):
    pre = "".join("#pragma %s %s\n" % _d.PR[k] for k in pk.split("+"))
    post = "".join("#pragma %s reset\n" % _d.PR[k][0] for k in pk.split("+"))
    PRAG = [(_d.HEAD, pre + _d.HEAD), (_d.TAIL, post + _d.TAIL)]
    for scope in ("loop", "fn"):
        for lenlocal in (0, 1, 2):
            for form in ("or",):
                for usepos in (0, 1):
                    for uselen in ((0, 1) if lenlocal else (0,)):
                        t = _c.test(scope, 1 if lenlocal else 0, form)
                        if lenlocal == 2:
                            t = t.replace("        s64 position;\n        s64 length;\n", "        s64 length;\n        s64 position;\n")
                        rep = [(_m.TOLD, t), (_m.ROLD, _c.refill(usepos, uselen)), (_b.COLD, _b.C["c1"])] + PRAG
                        if scope == "fn":
                            dl = {0: "    s64 position;\n", 1: "    s64 position;\n    s64 length;\n", 2: "    s64 length;\n    s64 position;\n"}[lenlocal]
                            rep.append((_c.FD, _c.FD + dl))
                        REPL["%s_%s_l%d_p%d_u%d" % (pk, scope, lenlocal, usepos, uselen)] = rep
