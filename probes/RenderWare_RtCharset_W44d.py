# Wave 44: RtCharsetSetColors (fn_80478C14): W44b's helper form with strength reduction off has
# retail's instructions (44 rows, saved registers only). Declaration orders of the helper's and
# the caller's locals and the helper's parameter orders, sampled. Run with build/t/rs.py.
import os, itertools, random, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RtCharset_W44b.py")
_s = importlib.util.spec_from_file_location("w44b", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_80478C14"]
def GEN():
    rng = random.Random(4404)
    seen = set()
    hds = ["".join(p) for p in itertools.permutations("cwnypl")]
    cds = ["".join(p) for p in itertools.permutations("sxrif")]
    while len(seen) < 6000:
        hd = rng.choice(hds); cd = rng.choice(cds); ppos = rng.choice(["xs", "sx", "fdxs", "fdsx"]); fa = rng.choice(["call", "loc"])
        key = "%s_%s_%s_%s" % (hd, ppos, cd, fa)
        if key in seen: continue
        seen.add(key)
        new = "#pragma opt_strength_reduction off\n" + _m.helper(hd, "do1", "c", ppos) + _m.caller(cd, 1, fa, ppos) + "#pragma opt_strength_reduction reset\n"
        yield key, [(_m.OLD, new)]
