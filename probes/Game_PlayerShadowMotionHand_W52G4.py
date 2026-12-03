"""Wave 52 (G4): MotionHandImpl::Load; @N budget (retail's "lte.bon" is @794, ours @795, ctor's
"MotionHand" @720 vs ours @719: two temporaries more between them) and the loader/address registers."""
SCORE = ["Load__Q36Player6Shadow14MotionHandImplFv"]
NL = chr(10)
G = "    fn_80078C4C(m_player.get());"
REPL = {
 "base": [],
 "nogets": [(G, "    fn_80078C4C(*(PlayerBase **)&m_player);")],
}
LF = [("    u32 i;" + NL + "    void *loader = fn_800122D4();", "    void *loader;" + NL + "    u32 i;" + NL + "    loader = fn_800122D4();")]
REPL["lf"] = LF
PR = ["opt_common_subs off", "opt_propagation off", "opt_lifetimes off", "opt_loop_invariants off", "opt_strength_reduction off", "opt_dead_assignments off"]
D = "void MotionHandImpl::Load() {"
for p in PR:
    k = p.split()[0][4:]
    REPL["p_" + k] = [(D, "#pragma " + p + NL + D)]
    REPL["lf_" + k] = LF + [(D, "#pragma " + p + NL + D)]
# walked offsets: the clump/anim slots through pointers stepped by hand
W = ("        m_anims[i] = 0;", "        m_anims[i] = 0;")
# webs: the outer counter reused by the second loop nest (a split web), and the loader reused
L2 = "    for (int slot = 0; slot < 4; slot++) {" + NL + "        for (int i = 0; i < 2; i++) {"
REPL["w_i_inner"] = [(L2, "    for (int slot = 0; slot < 4; slot++) {" + NL + "        for (i = 0; i < 2; i++) {")]
REPL["w_i_slot"] = [(L2, "    for (i = 0; i < 4; i++) {" + NL + "        for (int j = 0; j < 2; j++) {"),
                    ("            Hand *hand = &m_hands[slot][i];" + NL + "            s32 model = s_slotModels[slot][i];", "            Hand *hand = &m_hands[i][j];" + NL + "            s32 model = s_slotModels[i][j];")]
for k in ("w_i_inner", "w_i_slot"):
    REPL[k + "_lf"] = LF + REPL[k]
