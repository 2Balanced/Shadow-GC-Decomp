# Wave 44: RtCharsetSetColors (fn_80478C14): W44's form without a helper (24 rows): every local at
# function scope in sampled declaration orders. Run with build/t/rs.py.
import os, itertools, random, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RtCharset_W44.py")
_s = importlib.util.spec_from_file_location("w44", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80478C14"]
def GEN():
    rng = random.Random(44044)
    seen = set()
    while len(seen) < 6000:
        l = list("sxricwnypfl"); rng.shuffle(l); decl = "".join(l)
        init = rng.choice(["chain", "sep", "sep2"])
        key = decl + "_" + init
        if key in seen: continue
        seen.add(key)
        yield key, [(_m.OLD, _m.body(decl, "do1", init, 1, 1, "c"))]
