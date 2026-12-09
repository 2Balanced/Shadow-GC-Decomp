"""adx_adpcm wave 64 (X5, tools/spillsim.py what-ifs): source forms of the two graph changes that
give fn_803C4D3C retail's full allocation from W63C9's addr_pa in the model:
(1) the third prediction's shift ((k0 * s2L + k1 * s1L) >> 12, v132) or its sum (v131) read by a
    dead instruction after s1L's sum (round 0 only: a dead multiply kept by opt_dead_assignments
    off, deleted by the allocator's dead-code pass after round 0's liveness), and
(2) s2L's history load after nblk's sum dies (no edge s2L - v74)."""
import os
_W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_adpcm_W63C9.py")
_g = {"__file__": _W}
exec(open(_W).read(), _g)
F2, P, T3 = _g["F2"], _g["P"], _g["T3"]
SCORE = ["fn_803C4D3C"]
C1 = "            CLIP16(s1L);\n"
assert P.count(T3 + C1) == 1
PDA = "#pragma opt_dead_assignments off\n"
PDB = "#pragma opt_dead_assignments reset\n"
FIRST = "    s32 s2L;\n"
LAST = "    s32 j;\n"
HL = "    s1L = histL[0];\n    s2L = histL[1];\n    s1R = histR[0];\n    s2R = histR[1];\n"
assert P.count(FIRST) == 1 and P.count(LAST) == 1 and P.count(HL) == 1


def dz(t="t", where="first", d="dL", what="shift", pragma=True, after="clip", f=None):
    """the shift (or sum) named t and read by a dead `d = t * 3;` after s1L's sum or its clamp."""
    s = f or P
    if what == "shift":
        new = "            s1L = dL * scaleL + (%s = (k0 * s2L + k1 * s1L) >> 12);\n" % t
    else:
        new = "            s1L = dL * scaleL + ((%s = k0 * s2L + k1 * s1L) >> 12);\n" % t
    dead = "            %s = %s * 3;\n" % (d, t)
    s = s.replace(T3 + C1, new + (C1 + dead if after == "clip" else dead + C1))
    decl = ""
    if t not in ("v1R",):
        decl += "    s32 %s;\n" % t
    if d not in ("dL", "v1R"):
        decl += "    s32 %s;\n" % d
    if decl:
        s = s.replace(FIRST, decl + FIRST) if where == "first" else s.replace(LAST, LAST + decl)
    return (PDA + s + PDB) if pragma else s


S2LAST = "    s1L = histL[0];\n    s1R = histR[0];\n    s2R = histR[1];\n    s2L = histL[1];\n"
REPL = {"base": []}
REPL["dz_tf"] = [(F2, dz())]
REPL["dz_tl"] = [(F2, dz(where="last"))]
REPL["dz_tf_np"] = [(F2, dz(pragma=False))]
REPL["dz_tf_mid"] = [(F2, dz(after="sum"))]
REPL["dz_sum_tf"] = [(F2, dz(what="sum"))]
REPL["dz_sum_tl"] = [(F2, dz(what="sum", where="last"))]
REPL["dz_v1R"] = [(F2, dz(t="v1R"))]
REPL["dz_kd_tl"] = [(F2, dz(d="kd", where="last"))]
REPL["s2last"] = [(F2, P.replace(HL, S2LAST))]
REPL["dz_tf_s2last"] = [(F2, dz(f=P.replace(HL, S2LAST)))]
REPL["dz_tl_s2last"] = [(F2, dz(where="last", f=P.replace(HL, S2LAST)))]
REPL["pd_only"] = [(F2, PDA + P + PDB)]
