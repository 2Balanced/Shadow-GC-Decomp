"""Wave 43: PlayerCharaColliImpl::Update (retail: contacts r31, manager r30, this r29)."""
SCORE = ["Update__Q26Player20PlayerCharaColliImplFv"]
INNER = """                            switch (chara->GetKind()) {
                            case 0x1B:
                            case 0x33:
                            case 0x34:
                            case 0x86:
                                m_nearest = chara;
                                nearest = distance;
                                break;
                            }
"""
DIST = "                        float distance = fn_8040D180(chara.get(), m_player.get());\n"
NEAR = "        float nearest;\n"
TOP = "    UnkColliContacts_8001EE04 *contacts;\n    void *manager;\n"
REPL = {
    "base": [],
    "inner_default": [(INNER, INNER.replace("                                break;\n                            }\n", "                                break;\n                            default:\n                                break;\n                            }\n"))],
    "dist_copy": [(DIST, "                        float d = fn_8040D180(chara.get(), m_player.get());\n                        float distance = d;\n")],
    "near_top": [(NEAR, ""), (TOP, TOP + "    float nearest;\n")],
    "near_first": [(NEAR, ""), (TOP, "    float nearest;\n" + TOP)],
    "mgr_first": [(TOP, "    void *manager;\n    UnkColliContacts_8001EE04 *contacts;\n")],
    "no72": [("                case 0x72:\n                    break;\n", "")],
}
_src = open("src/Game/PlayerCharaColliImpl.cpp", encoding="utf-8").read()
_F = "void PlayerCharaColliImpl::Update() {\n"
_s = _src.index(_F)
_e = _src.index("\n}\n", _s) + 3
UFN = _src[_s:_e]
def da(fn):
    return "#pragma opt_dead_assignments off\n" + fn + "#pragma opt_dead_assignments reset\n"
D0 = "fn_8040D180(chara.get(), m_player.get())"
assert D0 in UFN
REPL["da"] = [(UFN, da(UFN))]
REPL["da_ppx"] = [(UFN, da(UFN.replace(D0, "fn_8040D180(chara.get(), m_player.px)")))]
REPL["da_cpx"] = [(UFN, da(UFN.replace(D0, "fn_8040D180(chara.px, m_player.get())")))]
REPL["da_bothpx"] = [(UFN, da(UFN.replace(D0, "fn_8040D180(chara.px, m_player.px)")))]
REPL["da_local"] = [(UFN, da(UFN.replace("                        float distance = " + D0 + ";\n", "                        CharInfo *c = chara.get();\n                        float distance = fn_8040D180(c, m_player.get());\n")))]
