"""Wave 43: fn_8009339C. Retail copies the fields pointer (r31) into r4 in the statements that use it
twice, as GC/2.7 does for an inline call's result CSE'd with an earlier one (BossSonicDesireMove:
the results of two target-> calls were merged across the vector calls). The fields pointer as the
result of inline get() calls."""
SCORE = ["fn_8009339C"]
BODY = """    fn_800091D0(&Fields(player->px)->m_groundUp, up);
    UnkPlayerFields_800930AC *fields = Fields(player->px);
    fn_8007A34C(&fields->field_0x1D4, &(const Quatf &)fn_800934FC(&fields->m_groundUp));
    Fields(player->operator->())->field_0x1E4 =
        fn_8040B228(&Fields(player->operator->())->field_0x1D4);
    float rate = 15.0f * (lbl_805FAD38 / 180.0f) /
                 fn_80015D68(fn_8040CF90(&fields->field_0x17C, &fields->m_groundUp));
    rate = fn_800704AC(rate, s_maxTilt);
    fn_8007A34C(&fields->field_0x188,
                &(const Quatf &)fn_8040C3EC(&fields->field_0x188, &fields->field_0x1D4, rate));
"""
G = "Fields(player->get())"
def mk(decl, s34, s6, s8):
    b = BODY
    b = b.replace("    UnkPlayerFields_800930AC *fields = Fields(player->px);\n", decl)
    b = b.replace("&fields->field_0x1D4, &(const Quatf &)fn_800934FC(&fields->m_groundUp)",
                  "&%s->field_0x1D4, &(const Quatf &)fn_800934FC(&%s->m_groundUp)" % (s34, s34))
    b = b.replace("fn_8040CF90(&fields->field_0x17C, &fields->m_groundUp)", "fn_8040CF90(&%s->field_0x17C, &%s->m_groundUp)" % (s6, s6))
    b = b.replace("    fn_8007A34C(&fields->field_0x188,\n                &(const Quatf &)fn_8040C3EC(&fields->field_0x188, &fields->field_0x1D4, rate));\n",
                  "    fn_8007A34C(&%s->field_0x188,\n                &(const Quatf &)fn_8040C3EC(&%s->field_0x188, &%s->field_0x1D4, rate));\n" % (s8, s8, s8))
    return [(BODY, b)]
FD_GET = "    UnkPlayerFields_800930AC *fields = Fields(player->get());\n"
FD_PX = "    UnkPlayerFields_800930AC *fields = Fields(player->px);\n"
REPL = {
    "base": [],
    "A_get_all": mk(FD_GET, "fields", G, G),
    "B_px_get": mk(FD_PX, "fields", G, G),
    "C_noloc": mk("", G, G, G),
    "D_get_decl_only": mk(FD_GET, "fields", "fields", "fields"),
    "E_get_s6": mk(FD_GET, "fields", G, "fields"),
    "F_get_s8": mk(FD_GET, "fields", "fields", G),
}
# fields as a reference; the slerp's destination evaluated first through an inline wrapper whose
# destination is the last parameter (an inline function's arguments go right to left).
RB = BODY.replace("    UnkPlayerFields_800930AC *fields = Fields(player->px);\n", "    UnkPlayerFields_800930AC &f = *Fields(player->px);\n").replace("fields->", "f.")
F = "extern \"C\" void fn_8009339C(boost::shared_ptr<PlayerBase> *player, const Vec3f *up) {\n"
WR = ("inline void AssignQuatTo_(const Quatf &value, Quatf *rotation) {\n    fn_8007A34C(rotation, &value);\n}\n\n"
      "inline void AssignQuat_(Quatf *rotation, const Quatf &value) {\n    fn_8007A34C(rotation, &value);\n}\n\n")
S8 = "    fn_8007A34C(&fields->field_0x188,\n                &(const Quatf &)fn_8040C3EC(&fields->field_0x188, &fields->field_0x1D4, rate));\n"
REPL.update({
    "R_ref": [(BODY, RB)],
    "W_to": [(F, WR + F), (S8, "    AssignQuatTo_(fn_8040C3EC(&fields->field_0x188, &fields->field_0x1D4, rate), &fields->field_0x188);\n")],
    "W_plain": [(F, WR + F), (S8, "    AssignQuat_(&fields->field_0x188, fn_8040C3EC(&fields->field_0x188, &fields->field_0x1D4, rate));\n")],
})
# The slerp's float parameter declared ahead of the quaternions (the EABI keeps it in f1; the
# arguments are generated in the declared order, the lever that finished Game/Coaster.cpp).
SD = "Quatf fn_8040C3EC(const Quatf *from, const Quatf *to, float t);"
SC = "fn_8040C3EC(&fields->field_0x188, &fields->field_0x1D4, rate)"
REPL.update({
    "sl_t_first": [(SD, "Quatf fn_8040C3EC(float t, const Quatf *from, const Quatf *to);"), (SC, "fn_8040C3EC(rate, &fields->field_0x188, &fields->field_0x1D4)")],
    "sl_t_mid": [(SD, "Quatf fn_8040C3EC(const Quatf *from, float t, const Quatf *to);"), (SC, "fn_8040C3EC(&fields->field_0x188, rate, &fields->field_0x1D4)")],
})
# An inline call among a call's arguments is evaluated first (BossSonicDesireMove): the slerp's
# destination through an inline function, so that it is formed before the slerp's call.
HT = ("inline Quatf *Tilt_(UnkPlayerFields_800930AC *f) {\n    return &f->field_0x188;\n}\n\n"
      "inline Vec3f *GroundUp_(UnkPlayerFields_800930AC *f) {\n    return &f->m_groundUp;\n}\n\n")
S8B = "    fn_8007A34C(&fields->field_0x188,\n                &(const Quatf &)fn_8040C3EC(&fields->field_0x188, &fields->field_0x1D4, rate));\n"
DOT = "fn_8040CF90(&fields->field_0x17C, &fields->m_groundUp)"
REPL.update({
    "it_dst": [(F, HT + F), (S8B, "    fn_8007A34C(Tilt_(fields),\n                &(const Quatf &)fn_8040C3EC(&fields->field_0x188, &fields->field_0x1D4, rate));\n")],
    "it_dst_from": [(F, HT + F), (S8B, "    fn_8007A34C(Tilt_(fields),\n                &(const Quatf &)fn_8040C3EC(Tilt_(fields), &fields->field_0x1D4, rate));\n")],
    "it_dot": [(F, HT + F), (DOT, "fn_8040CF90(&fields->field_0x17C, GroundUp_(fields))")],
    "it_both": [(F, HT + F), (DOT, "fn_8040CF90(&fields->field_0x17C, GroundUp_(fields))"),
                (S8B, "    fn_8007A34C(Tilt_(fields),\n                &(const Quatf &)fn_8040C3EC(&fields->field_0x188, &fields->field_0x1D4, rate));\n")],
})
