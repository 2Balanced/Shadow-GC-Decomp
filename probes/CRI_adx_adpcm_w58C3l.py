"""Wave 58 (C3): both stereo decoders under optimizer pragmas, alone and in pairs (adxb.c, the
neighbouring ADX file, needs opt_lifetimes/opt_common_subs/opt_propagation off for one function).
The trace says retail's histL/histR behave like parameter variables of their own (two more
coalesced nodes live through the function: colsim 52 wrong registers -> 24, 7 with a new local
order), which is what propagating the argument registers into their uses removes here."""
import os, itertools
SCORE = ["fn_803C4ADC", "fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
def body(name):
    h = "s32 %s(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n" % name
    a = _s.index(h)
    return _s[a:_s.index("\n}\n", a) + 3]
A = body("fn_803C4ADC")
D = body("fn_803C4D3C")
P = ["opt_propagation", "opt_lifetimes", "opt_common_subs", "opt_loop_invariants", "opt_dead_assignments",
     "opt_strength_reduction", "opt_dead_code", "peephole", "scheduling"]
def wrap(f, ps, extra=""):
    on = "".join("#pragma %s off\n" % p for p in ps) + extra
    off = "".join("#pragma %s reset\n" % p for p in ps)
    return on + f + off
REPL = {"base": [(A, A)]}
for p in P:
    REPL[p.replace("opt_", "")] = [(A, wrap(A, [p])), (D, wrap(D, [p]))]
for p, q in itertools.combinations(P[:6], 2):
    REPL[p.replace("opt_", "")[:6] + "+" + q.replace("opt_", "")[:6]] = [(A, wrap(A, [p, q])), (D, wrap(D, [p, q]))]
for lv in (1, 2, 3):
    REPL["ol%d" % lv] = [(A, "#pragma optimization_level %d\n%s#pragma optimization_level reset\n" % (lv, A)),
                         (D, "#pragma optimization_level %d\n%s#pragma optimization_level reset\n" % (lv, D))]
REPL["adxb3"] = [(A, wrap(A, P[:3])), (D, wrap(D, P[:3]))]
