"""Wave 43: AcceptHit (retail: the filter r31, the candidate r30, the collider r29) - parts removed
to find what moves the candidate up (not matching code: a search for the trigger)."""
SCORE = ["AcceptHit__FP32UnkPlayerColliCandidate_80099088"]
PL = """        if (filter->m_player.px != 0) {
            CharaColliBaseCharInfo *charCollider = dynamic_cast<CharaColliBaseCharInfo *>(candidate->m_collider);
            if (charCollider != 0) {
                boost::shared_ptr<CharInfo> owner = fn_800586EC(charCollider).lock();
                if (owner.get() != 0) {
                    s32 team = owner->field_0x5C;
                    if (team == 1 || team == 2) {
                        s32 own = filter->m_player.px->field_0x5C;
                        if (own != team && own != 3) {
                            return false;
                        }
                        if (fn_8006CD78(World(filter->m_player.px)->m_stateBits, 8)) {
                            return false;
                        }
                    }
                }
            }
        }
"""
LOOP = """        for (; it != filter->m_ignore.end(); it++) {
            if (collider == (*it).get()) {
                return false;
            }
        }
"""
FIRST = """    if (candidate->m_attributes & filter->m_exclude) {
        return false;
    }
"""
REPL = {
    "base": [],
    "d_player": [(PL, "")],
    "d_loop": [(LOOP, "")],
    "d_first": [(FIRST, "")],
    "d_owner": [(PL, PL.replace("                boost::shared_ptr<CharInfo> owner = fn_800586EC(charCollider).lock();\n", "                CharInfo *owner_ = (CharInfo *)charCollider;\n").replace("owner.get()", "owner_").replace("owner->", "owner_->"))],
}
REPL["const_param"] = [("static bool AcceptHit(UnkPlayerColliCandidate_80099088 *candidate) {", "static bool AcceptHit(const UnkPlayerColliCandidate_80099088 *candidate) {")]
SCORE = ["AcceptHit__FP32UnkPlayerColliCandidate_80099088"]
REPL["param_topconst"] = [("static bool AcceptHit(UnkPlayerColliCandidate_80099088 *candidate) {", "static bool AcceptHit(UnkPlayerColliCandidate_80099088 *const candidate) {")]
