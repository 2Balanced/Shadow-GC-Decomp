"""Wave 43: EffectShimmerRW3::Draw (retail: this in r28; GC/2.7: r31) with this through a const
local pointer (wave 40: a const copy is not merged back into what it copies)."""
import os, re
SCORE = ["Draw__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp"), encoding="utf-8").read()
S = "void EffectShimmerRW3::Draw() {\n"
i = _src.index(S)
j = _src.index("\n}\n", i) + 3
FN = _src[i:j]
body = FN[len(S):]
selfbody = re.sub(r"(?<![\w.>])(m_\w+)", r"self->\1", body)
V1 = S + "    EffectShimmerRW3 *const self = this;\n" + selfbody
V2 = S + "    const EffectShimmerRW3 *const self = this;\n" + selfbody
def lt(t):
    return "#pragma opt_lifetimes off\n" + t + "#pragma opt_lifetimes reset\n"
REPL = {
    "base": [],
    "self": [(FN, V1)],
    "cself": [(FN, V2)],
    "self_lt": [(FN, lt(V1))],
    "cself_lt": [(FN, lt(V2))],
    "lt": [(FN, lt(FN))],
}
