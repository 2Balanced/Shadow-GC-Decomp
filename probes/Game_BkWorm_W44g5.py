"""Wave 44 (g5): BkWormBase::CreateLockons without the propagation pragma. Retail's order (this,
offset, address, weapon, counter) reads as: this set aside (19 or more neighbours), the two
strength-reduction temporaries, then the weapon ahead of the counter."""
SCORE = ["CreateLockons__10BkWormBaseFv"]
NL = chr(10)
P1 = "#pragma opt_propagation off" + NL
P2 = "#pragma opt_propagation reset" + NL
D = "    int i;" + NL + "    const WormWeapon &weapon = lbl_804C97C0[m_params.WeaponType];" + NL
F = "void BkWormBase::CreateLockons() {"
H1 = "static inline const WormWeapon &WeaponOf(const BkWormBase *worm) {" + NL + "    return lbl_804C97C0[worm->m_params.WeaponType];" + NL + "}" + NL
H2 = "static inline int WeaponTypeOf(const BkWormBase *worm) {" + NL + "    return worm->m_params.WeaponType;" + NL + "}" + NL
NOP = [(P1, ""), (P2, "")]
REPL = {
    "nopragma": NOP,
    "np_weapon_first": NOP + [(D, "    const WormWeapon &weapon = lbl_804C97C0[m_params.WeaponType];" + NL + "    int i;" + NL)],
    "np_inl_weapon": NOP + [(F, H1 + F), (D, "    int i;" + NL + "    const WormWeapon &weapon = WeaponOf(this);" + NL)],
    "np_inl_weapon_first": NOP + [(F, H1 + F), (D, "    const WormWeapon &weapon = WeaponOf(this);" + NL + "    int i;" + NL)],
    "np_inl_type": NOP + [(F, H2 + F), (D, "    int i;" + NL + "    const WormWeapon &weapon = lbl_804C97C0[WeaponTypeOf(this)];" + NL)],
    "np_inl_type_first": NOP + [(F, H2 + F), (D, "    const WormWeapon &weapon = lbl_804C97C0[WeaponTypeOf(this)];" + NL + "    int i;" + NL)],
    "np_ptr": NOP + [(D, "    const WormWeapon *weapon = &lbl_804C97C0[m_params.WeaponType];" + NL + "    int i;" + NL), ("weapon.count", "weapon->count")],
    "np_count_inl": NOP + [(F, "static inline int CountOf(const WormWeapon &weapon) {" + NL + "    return weapon.count;" + NL + "}" + NL + F), ("i < weapon.count", "i < CountOf(weapon)")],
}

W1 = "    const WormWeapon &weapon = lbl_804C97C0[m_params.WeaponType];" + NL
REPL.update({
    "p_weapon_first": [(D, W1 + "    int i;" + NL)],
    "p_inl_weapon": [(F, H1 + F), (D, "    int i;" + NL + "    const WormWeapon &weapon = WeaponOf(this);" + NL)],
    "p_inl_weapon_first": [(F, H1 + F), (D, "    const WormWeapon &weapon = WeaponOf(this);" + NL + "    int i;" + NL)],
    "p_for_decl": [(D, W1), ("    for (i = 0;", "    for (int i = 0;")],
    "p_const_ptr": [(D, "    int i;" + NL + "    const WormWeapon *const weapon = &lbl_804C97C0[m_params.WeaponType];" + NL), ("weapon.count", "weapon->count")],
    "p_const_ptr_first": [(D, "    const WormWeapon *const weapon = &lbl_804C97C0[m_params.WeaponType];" + NL + "    int i;" + NL), ("weapon.count", "weapon->count")],
    "p_i_init": [(D, W1 + "    int i = 0;" + NL), ("    for (i = 0;", "    for (;")],
    "p_i_init2": [(D, "    int i = 0;" + NL + W1), ("    for (i = 0;", "    for (;")],
})

WF = NOP + [(D, W1 + "    int i;" + NL)]
HT = "static inline PlayerTargetBase *TargetOf(Player::PlayerBase *base) {" + NL + "    return base->m_target;" + NL + "}" + NL
HP = "static inline int PlayerIndex() {" + NL + "    return lbl_805EE588;" + NL + "}" + NL
REPL.update({
    "wf_target": WF + [(F, HT + F), ("fn_80206574(base->m_target)", "fn_80206574(TargetOf(base.get()))")],
    "wf_target2": WF + [(F, HT + F), ("fn_80206574(base->m_target)", "fn_80206574(TargetOf(base.get()))"), ("base->m_target != 0", "TargetOf(base.get()) != 0")],
    "wf_player": WF + [(F, HP + F), ("fn_800A8B74(fn_80074194(), lbl_805EE588)", "fn_800A8B74(fn_80074194(), PlayerIndex())")],
    "wf_player_target": WF + [(F, HP + HT + F), ("fn_800A8B74(fn_80074194(), lbl_805EE588)", "fn_800A8B74(fn_80074194(), PlayerIndex())"), ("fn_80206574(base->m_target)", "fn_80206574(TargetOf(base.get()))")],
    "wf_guard": WF + [("    for (i = 0; i < weapon.count; i++) {", "    if (weapon.count <= 0) {" + NL + "        return;" + NL + "    }" + NL + "    for (i = 0; i < weapon.count; i++) {")],
})
