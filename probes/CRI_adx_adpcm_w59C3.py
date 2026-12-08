"""Wave 59 (C3): fn_803C4ADC: dead assignments to the history pointers (and k0/k1) after their last
use under opt_dead_assignments off (wave 58 C1's lever): a definition the allocator deletes, which
could give histL/histR a variable (node) of their own coalesced into r6/r8, the two live-everywhere
coalesced nodes colsim asked for in wave 58."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
_a = _s.index(HEAD)
_b = _s.index("\n}\n", _a) + 3
OFN = _s[_a:_b]
END = "    histR[1] = s2R;\n"
REPL = {"base": [(OFN, OFN)]}
def dead(stmts, pr=("opt_dead_assignments",), where=END):
    f = OFN.replace(where, where + "".join("    %s\n" % s for s in stmts))
    pre = "".join("#pragma %s off\n" % p for p in pr)
    post = "".join("#pragma %s reset\n" % p for p in pr)
    return [(OFN, pre + f + post)]
REPL["hLR0"] = dead(["histL = 0;", "histR = 0;"])
REPL["hRL0"] = dead(["histR = 0;", "histL = 0;"])
REPL["hL0"] = dead(["histL = 0;"])
REPL["hR0"] = dead(["histR = 0;"])
REPL["hLR0lt"] = dead(["histL = 0;", "histR = 0;"], ("opt_dead_assignments", "opt_lifetimes"))
REPL["hLRk0"] = dead(["histL = 0;", "histR = 0;", "k0 = 0;", "k1 = 0;"])
REPL["k0k1"] = dead(["k0 = 0;", "k1 = 0;"])
REPL["hLR0np"] = dead(["histL = 0;", "histR = 0;"], ("opt_dead_assignments", "opt_propagation"))
REPL["nopr"] = dead([], ("opt_dead_assignments",))
