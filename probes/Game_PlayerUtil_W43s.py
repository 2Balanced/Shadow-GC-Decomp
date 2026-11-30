"""Wave 43: fn_8009339C - the dot product and the slerp as inline members of the fields struct (their
`this` is a const copy of the fields pointer, which GC/2.7 does not merge back), or as helpers
taking the pointer as a const parameter; plain and with opt_dead_assignments / opt_propagation off."""
SCORE = ["fn_8009339C"]
S = "    /* 0x278 */ UnkShadow_8009368C *m_shadow;\n"
MEM = (S + "\n    float GroundDot43() {\n        return fn_8040CF90(&field_0x17C, &m_groundUp);\n    }\n"
       "    void TiltTowards43(float rate) {\n        fn_8007A34C(&field_0x188, &(const Quatf &)fn_8040C3EC(&field_0x188, &field_0x1D4, rate));\n    }\n")
D = "    float rate = 15.0f * (lbl_805FAD38 / 180.0f) /\n                 fn_80015D68(fn_8040CF90(&fields->field_0x17C, &fields->m_groundUp));\n"
SL = "    fn_8007A34C(&fields->field_0x188,\n                &(const Quatf &)fn_8040C3EC(&fields->field_0x188, &fields->field_0x1D4, rate));\n"
FN = 'extern "C" void fn_8009339C(boost::shared_ptr<PlayerBase> *player, const Vec3f *up) {\n'
HC = ("inline float GroundDotC43(UnkPlayerFields_800930AC *const f) {\n    return fn_8040CF90(&f->field_0x17C, &f->m_groundUp);\n}\n\n"
      "inline void TiltTowardsC43(UnkPlayerFields_800930AC *const f, float rate) {\n"
      "    fn_8007A34C(&f->field_0x188, &(const Quatf &)fn_8040C3EC(&f->field_0x188, &f->field_0x1D4, rate));\n}\n\n")
END = "/* Whether the player is on ground no steeper than s_maxSlope. */\n"
def prag(keys):
    names = {"dead": "opt_dead_assignments", "prop": "opt_propagation", "cse": "opt_common_subs", "life": "opt_lifetimes"}
    return [(FN, "".join(f"#pragma {names[k]} off\n" for k in keys) + FN),
            (END, "".join(f"#pragma {names[k]} reset\n" for k in keys) + END)]
SH = {
    "mem_both": [(S, MEM), (D, "    float rate = 15.0f * (lbl_805FAD38 / 180.0f) / fn_80015D68(fields->GroundDot43());\n"), (SL, "    fields->TiltTowards43(rate);\n")],
    "mem_dot": [(S, MEM), (D, "    float rate = 15.0f * (lbl_805FAD38 / 180.0f) / fn_80015D68(fields->GroundDot43());\n")],
    "mem_slerp": [(S, MEM), (SL, "    fields->TiltTowards43(rate);\n")],
    "cparam_both": [(FN, HC + FN), (D, "    float rate = 15.0f * (lbl_805FAD38 / 180.0f) / fn_80015D68(GroundDotC43(fields));\n"), (SL, "    TiltTowardsC43(fields, rate);\n")],
}
REPL = {}
for n, p in SH.items():
    REPL[n] = p
    for keys in (["dead"], ["prop"], ["dead", "prop"]):
        REPL[n + "_" + "_".join(keys)] = p + prag(keys)
