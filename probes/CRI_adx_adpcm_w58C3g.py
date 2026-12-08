"""Wave 58 (C3): fn_803C4ADC under single optimizer pragmas (graph probes for coalesced nodes)."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
REPL = {}
for p in ("opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants", "opt_dead_assignments", "opt_strength_reduction"):
    REPL[p.replace("opt_", "")] = [(OFN, "#pragma %s off\n%s#pragma %s reset\n" % (p, OFN, p))]
