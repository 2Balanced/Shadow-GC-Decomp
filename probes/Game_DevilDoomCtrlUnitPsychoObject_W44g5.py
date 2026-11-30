"""Wave 44 (g5): PsychoObjectControl::Tick (total r31, this r30, first r29, group base r28 in
retail). By the colouring rule the total is set aside with this (19 or more neighbours); variants
add values inside its range (an inline function's result as a call argument is one)."""
import os
SCORE = ["Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf"]
NL = chr(10)
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "DevilDoomCtrlUnitPsychoObject.cpp"), newline="").read().replace(chr(13) + NL, NL)
F = "int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {"
_a = _src.index(F); _b = _src.index("        int left = total;", _a)
BODY = _src[_a:_b]
_e = _src.index(NL + "}" + NL, _b) + 3
END = _src[_e - 40:_e]
HELP = "static inline DevilDoomVarParam *OwnerOf(DevilDoomCtrlUnit_PsychoObjectControl *self) {" + NL + "    return self->m_owner;" + NL + "}" + NL + NL
W = "fn_803358D0(m_owner, new"
def own(k):
    return BODY.replace(W, W.replace("m_owner", "OwnerOf(this)"), k)
W2 = "(" + NL + "                                     m_owner, &list"
def own2(k):
    return own(4).replace(W2, W2.replace("m_owner", "OwnerOf(this)"), k)
PRE = "#pragma opt_common_subs off" + NL
POST = [(END, END + "#pragma opt_common_subs reset" + NL)]
REPL = {"cse": [(BODY, PRE + BODY)] + POST}
for k in (1, 2, 3, 4):
    REPL["o%d" % k] = [(BODY, HELP + own(k))]
    REPL["o%d_cse" % k] = [(BODY, HELP + PRE + own(k))] + POST
for k in (1, 2, 3):
    REPL["o4n%d" % k] = [(BODY, HELP + own2(k))]
    REPL["o4n%d_cse" % k] = [(BODY, HELP + PRE + own2(k))] + POST
