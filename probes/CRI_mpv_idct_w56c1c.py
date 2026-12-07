# Wave 56 (agent C1), fn_803DF3A0 under opt_common_subs off: pragma subsets and call forms.
exec(open("probes/CRI_mpv_idct_w56c1a.py", encoding="utf-8").read())
REPL = {"cur": []}
_CALLS_3N = """    mc->stride = sC;
    mc->coef = coef;
    src0 = ref->u + offC;
    mc->src = src0;
    mc->src2 = src0 + (sC + hc);
    funcC(mc);
    mc->coef = coef + 0x20;
    src1 = ref->v + offC;
    mc->src = src1;
    mc->src2 = src1 + (sC + hc);
    funcC(mc);
    mc->stride = sY;
    mc->coef = coef + 0x40;
    src2 = ref->y + offY;
    mc->src = src2;
    mc->src2 = src2 + (sY + hy);
    funcY(mc);
"""
_CALLS_3D = _CALLS_3S
_CALLS_3E = _CALLS_3N.replace("    mc->src2 = src0 + (sC + hc);\n", "    {\n        s32 d = sC + hc;\n        mc->src2 = src0 + d;\n    }\n").replace("    mc->src2 = src1 + (sC + hc);\n", "    {\n        s32 d = sC + hc;\n        mc->src2 = src1 + d;\n    }\n")
_PR = {"cs": "opt_common_subs", "da": "opt_dead_assignments", "pr": "opt_propagation", "lt": "opt_lifetimes"}
import itertools as _it
for _k in range(0, 4):
    for _sub in _it.combinations(["da", "pr", "lt"], _k):
        _ps = ("cs",) + _sub
        _pre = "".join("#pragma %s off\n" % _PR[p] for p in _ps)
        _post = "".join("#pragma %s reset\n" % _PR[p] for p in _ps)
        _nm = "_".join(_ps)
        REPL[_nm + "_N"] = V(_pre, _D3, _TOP + _MID_T3 + _CALLS_3N, _post)
        REPL[_nm + "_D"] = V(_pre, _D3, _TOP + _MID_T3 + _CALLS_3D, _post)
        REPL[_nm + "_E"] = V(_pre, _D3, _TOP + _MID_T3 + _CALLS_3E, _post)
