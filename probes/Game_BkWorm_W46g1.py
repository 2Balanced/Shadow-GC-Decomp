"""Wave 46 (g1): CreateLockons. alloctrace: with the weapon declared first the counter has 29
neighbours (12 physical, 7 coalesced copies, the WeaponType chain ahead of the loop), so it is set
aside and coloured first; one neighbour fewer would give retail's order (this, offset, address,
weapon, counter)."""
SCORE = ["CreateLockons__10BkWormBaseFv"]
NL = chr(10)
I = "    int i;" + NL
W = "    const WormWeapon &weapon = lbl_804C97C0[m_params.WeaponType];" + NL
WF = [(I + W, W + I)]
TGT_OLD = "            if (base.get() != 0 && base->m_target != 0) {" + NL + "                m_lockons[i]->SetTarget(fn_80206574(base->m_target));"
TGT_NEW = "            Player::PlayerTargetBase *target;" + NL + "            if (base.get() != 0 && (target = base->m_target) != 0) {" + NL + "                m_lockons[i]->SetTarget(fn_80206574(target));"
NEW_OLD = "        m_lockons[i] = boost::shared_ptr<Weapon::LockonTarget>(new Weapon::LockonTarget());"
NEW_NEW = "        Weapon::LockonTarget *lockon = new Weapon::LockonTarget();" + NL + "        m_lockons[i] = boost::shared_ptr<Weapon::LockonTarget>(lockon);"
REPL = {
    "wf": WF,
    "wf_tgt": WF + [(TGT_OLD, TGT_NEW)],
    "wf_get1": WF + [("m_lockons[i]->SetTarget", "m_lockons[i].get()->SetTarget")],
    "wf_get2": WF + [("m_lockons[i]->fn_80060F70", "m_lockons[i].get()->fn_80060F70")],
    "wf_star1": WF + [("m_lockons[i]->SetTarget", "(*m_lockons[i]).SetTarget")],
    "wf_star2": WF + [("m_lockons[i]->fn_80060F70", "(*m_lockons[i]).fn_80060F70")],
    "wf_new": WF + [(NEW_OLD, NEW_NEW)],
    "wf_player": WF + [("boost::weak_ptr<CharInfo> player = fn_800A8B74(fn_80074194(), lbl_805EE588);", "boost::weak_ptr<CharInfo> player(fn_800A8B74(fn_80074194(), lbl_805EE588));")],
}
REF = "        boost::shared_ptr<Weapon::LockonTarget> &lockon = m_lockons[i];" + NL
REPL.update({
    "wf_ref": WF + [(NEW_OLD, REF + "        lockon = boost::shared_ptr<Weapon::LockonTarget>(new Weapon::LockonTarget());"), ("m_lockons[i]->", "lockon->")],
    "ref": [(NEW_OLD, REF + "        lockon = boost::shared_ptr<Weapon::LockonTarget>(new Weapon::LockonTarget());"), ("m_lockons[i]->", "lockon->")],
    "wf_ref2": WF + [("m_lockons[i]->SetTarget", "boost::shared_ptr<Weapon::LockonTarget> &lockon = m_lockons[i];" + NL + "                lockon->SetTarget"), ("m_lockons[i]->fn_80060F70", "lockon->fn_80060F70")],
    "ref2": [("m_lockons[i]->SetTarget", "boost::shared_ptr<Weapon::LockonTarget> &lockon = m_lockons[i];" + NL + "                lockon->SetTarget"), ("m_lockons[i]->fn_80060F70", "lockon->fn_80060F70")],
})
REPL.update({
    "wf_px1": WF + [("m_lockons[i]->SetTarget", "m_lockons[i].px->SetTarget")],
    "wf_px2": WF + [("m_lockons[i]->fn_80060F70", "m_lockons[i].px->fn_80060F70")],
    "wf_px12": WF + [("m_lockons[i]->SetTarget", "m_lockons[i].px->SetTarget"), ("m_lockons[i]->fn_80060F70", "m_lockons[i].px->fn_80060F70")],
    "wf_basepx": WF + [("base.get() != 0 && base->m_target != 0", "base.px != 0 && base.px->m_target != 0"), ("fn_80206574(base->m_target)", "fn_80206574(base.px->m_target)")],
})
P1 = "#pragma opt_propagation off" + NL
P2 = "#pragma opt_propagation reset" + NL
REPL.update({
    "np_wf_px1": [(P1, ""), (P2, "")] + REPL["wf_px1"],
    "np_px1": [(P1, ""), (P2, ""), ("m_lockons[i]->SetTarget", "m_lockons[i].px->SetTarget")],
})
