"""Wave 56 (C3): fn_803C4ADC with the coefficients in s32 locals declared last (w56C3b L*): every
order of the histories, the new samples and the two sample bytes."""
import os, importlib.util, itertools
SCORE = ["fn_803C4ADC"]
_sp = importlib.util.spec_from_file_location("b", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_adpcm_w56C3b.py"))
_b = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_b)
DECL = """    s32 s2L;
    s32 s1L;
    s32 s2R;
    s32 s1R;
    s32 scaleL;
    s32 scaleR;
    s32 dL;
    s32 dR;
    s32 v1L;
    s32 v1R;
    s32 v2L;
    s32 v2R;
"""
REPL = {}
for hp in itertools.permutations(["s2L", "s1L", "s2R", "s1R"]):
    for vp in itertools.permutations(["v1L", "v1R", "v2L", "v2R"]):
        for dp in (("dL", "dR"), ("dR", "dL")):
            d = "".join("    s32 %s;\n" % h for h in hp) + "    s32 scaleL;\n    s32 scaleR;\n" + "".join("    s32 %s;\n" % h for h in dp) + "".join("    s32 %s;\n" % h for h in vp)
            k = "".join(h[1] + h[2].lower() for h in hp) + "_" + "".join(v[1] + v[2].lower() for v in vp) + "_" + dp[0][1].lower()
            REPL[k] = [(DECL, d)] + _b.mk2([], ["c0", "c1"], "", _b.LASTD)
