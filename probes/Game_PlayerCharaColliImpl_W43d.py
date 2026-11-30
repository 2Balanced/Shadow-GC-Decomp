"""Wave 43: AcceptHit with common subexpressions off plus the reuses retail makes, by hand."""
SCORE = ["AcceptHit__FP32UnkPlayerColliCandidate_80099088"]
_src = open("src/Game/PlayerCharaColliImpl.cpp", encoding="utf-8").read()
_F = "static bool AcceptHit(UnkPlayerColliCandidate_80099088 *candidate) {\n"
_s = _src.index(_F)
_e = _src.index("\n}\n", _s) + 3
FN = _src[_s:_e]
def cs(fn):
    return "#pragma opt_common_subs off\n" + fn + "#pragma opt_common_subs reset\n"
OWN = """                    if (team == 1 || team == 2) {
                        s32 own = filter->m_player.px->field_0x5C;
                        if (own != team && own != 3) {
                            return false;
                        }
                        if (fn_8006CD78(World(filter->m_player.px)->m_stateBits, 8)) {
                            return false;
                        }
                    }
"""
assert OWN in FN
OWN2 = OWN.replace("                        s32 own = filter->m_player.px->field_0x5C;\n", "                        PlayerBase *self = filter->m_player.px;\n                        s32 own = self->field_0x5C;\n").replace("World(filter->m_player.px)", "World(self)")
REPL = {
    "cs": [(FN, cs(FN))],
    "cs_own": [(FN, cs(FN.replace(OWN, OWN2)))],
}
