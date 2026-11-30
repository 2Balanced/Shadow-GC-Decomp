# Wave 44: the perspective frustum (fn_804842C8) with copy propagation off (its loop and planes
# still match, W44e): the head through scalars (W44c's and W44d's options together), sampled
# declaration orders. Run with build/t/rs.py, then build/t/climb.py.
import os, random, importlib.util
def _load(n):
    p = os.path.join(os.path.dirname(__file__), n + ".py")
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_c = _load("RenderWare_RwCamera_W44c"); _d = _load("RenderWare_RwCamera_W44d"); _e = _load("RenderWare_RwCamera_W44e")
_m = _c._m
SCORE = ["fn_804842C8"]
OLD = "@@never@@"
SEP = "\n/*MID*/\n"
def pairs(decl, body):
    head, mid = body.split(SEP)
    return [(_m.D_OLD, "@@D@@"), (_c.HEAD_OLD, head), (_c.MID_OLD, mid), (_c.LOOP_OLD, _d.LOOP), ("@@D@@", decl)] + _e.REPL["prop"]
PAIRS = pairs
def GEN():
    rng = random.Random(4409)
    seen = set()
    while len(seen) < 9000:
        d1, head = _c.variant(rng)
        d2, mid = _d.variant(rng)
        names = sorted(set(d1.split("\n") + d2.split("\n")) - {""})
        rng.shuffle(names)
        decl = "\n".join(names) + "\n"
        k = decl + "\n" + head + SEP + mid.lstrip("\n")
        if k in seen: continue
        seen.add(k)
        yield k, pairs(decl, head + SEP + mid.lstrip("\n"))
