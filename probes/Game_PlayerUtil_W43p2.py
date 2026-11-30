"""Wave 43 pragma sweep, round 2: fn_8009339C's best recorded shape (the fields pointer read through
inline get() calls in the dot product and the slerp, 11 rows; probes/Game_PlayerUtil_W43.py) with
each pragma and pairs around the function."""
import os
ns = {"__file__": __file__}
exec(open(os.path.join(os.path.dirname(__file__), "Game_PlayerUtil_W43.py"), encoding="utf-8").read(), ns)
SCORE = ["fn_8009339C"]
F = "extern \"C\" void fn_8009339C(boost::shared_ptr<PlayerBase> *player, const Vec3f *up) {\n"
END = "/* Whether the player is on ground no steeper than s_maxSlope. */\n"
P = {"cse": "opt_common_subs off", "licm": "opt_loop_invariants off", "life": "opt_lifetimes off",
     "ptr": "opt_pointer_analysis on", "prop": "opt_propagation off", "sr": "opt_strength_reduction off",
     "dead": "opt_dead_assignments off", "sched": "scheduling off"}
def prag(keys):
    return [(F, "".join("#pragma " + P[k] + "\n" for k in keys) + F),
            (END, "".join("#pragma " + P[k].split()[0] + " reset\n" for k in keys) + END)]
REPL = {}
for shape in ("A_get_all", "B_px_get", "C_noloc"):
    REPL[shape] = ns["REPL"][shape]
    for keys in (["cse"], ["licm"], ["life"], ["ptr"], ["prop"], ["sr"], ["dead"], ["sched"],
                 ["dead", "prop"], ["cse", "prop"], ["cse", "dead"], ["life", "prop"], ["life", "dead"]):
        REPL[shape + "_" + "+".join(keys)] = ns["REPL"][shape] + prag(keys)
# The player parameter as a pointer to const (the lever of the four other readers in this unit).
FC = F.replace("(boost::shared_ptr<PlayerBase> *player", "(const boost::shared_ptr<PlayerBase> *player")
DC = ("extern \"C\" void fn_8009339C(boost::shared_ptr<PlayerBase> *player, const Vec3f *up);\n",
      "extern \"C\" void fn_8009339C(const boost::shared_ptr<PlayerBase> *player, const Vec3f *up);\n")
REPL2 = {"const_base": [(F, FC)]}
for shape in ("A_get_all", "B_px_get", "C_noloc", "D_get_decl_only"):
    REPL2["const_" + shape] = ns["REPL"][shape] + [(F, FC)]
    for keys in (["cse"], ["dead"], ["prop"], ["ptr"], ["life"]):
        REPL2["const_" + shape + "_" + "+".join(keys)] = ns["REPL"][shape] + prag(keys) + [(F, FC)]
REPL.update(REPL2)
# Round 3: the last statements, with the const player, the get() shape and dead assignments off.
L = ("    fn_800091D0(&Fields(player->px)->field_0x17C,\n"
     "                &(const Vec3f &)fn_8040B67C(&Fields(player->px)->field_0x198,\n"
     "                                            &(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)));\n")
L_get = L.replace("player->px", "player->get()")
L_named = ("    Vec3f worldUp(0.0f, 1.0f, 0.0f);\n" + L.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&worldUp"))
L_named_top = L.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&worldUp")
T = "    fn_8040C958(&Fields(player->px)->field_0x188);\n    fn_8040C958(&Fields(player->px)->field_0x1D4);\n"
base_s = ns["REPL"]["A_get_all"] + prag(["dead"]) + [(F, FC)]
REPL.update({
    "c_dead": base_s,
    "c_dead_Lget": base_s + [(L, L_get)],
    "c_dead_Lget_Tget": base_s + [(L, L_get), (T, T.replace("player->px", "player->get()"))],
    "c_dead_Lnamed": base_s + [(L, L_named)],
    "c_dead_Lnamed_top": base_s + [(L, L_named_top), (FC, FC + "    Vec3f worldUp(0.0f, 1.0f, 0.0f);\n")],
    "c_dead_Lop": base_s + [(L, L.replace("player->px", "player->operator->()"))],
    "c_dead_Lmixed": base_s + [(L, L.replace("&Fields(player->px)->field_0x198", "&Fields(player->get())->field_0x198"))],
    "c_dead_Lmixed2": base_s + [(L, L.replace("&Fields(player->px)->field_0x17C", "&Fields(player->get())->field_0x17C"))],
})
# Round 4: the up vector of the last statement built in other ways.
UPF = ("inline Vec3f UpVector43() {\n    return Vec3f(0.0f, 1.0f, 0.0f);\n}\n\n")
REPL.update({
    "c_dead": base_s,
    "d_upfn": base_s + [(F, UPF + F), (L, L.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&(const Vec3f &)UpVector43()"))],
    "d_named_floats": base_s + [(L, "    float zero = 0.0f;\n    float one = 1.0f;\n" + L.replace("Vec3f(0.0f, 1.0f, 0.0f)", "Vec3f(zero, one, zero)"))],
    "d_one_named": base_s + [(L, "    float one = 1.0f;\n" + L.replace("Vec3f(0.0f, 1.0f, 0.0f)", "Vec3f(0.0f, one, 0.0f)"))],
    "d_zero_named": base_s + [(L, "    float zero = 0.0f;\n" + L.replace("Vec3f(0.0f, 1.0f, 0.0f)", "Vec3f(zero, 1.0f, zero)"))],
    "d_tmp_first": base_s + [(L, "    UnkPlayerFields_800930AC *last = Fields(player->px);\n" + L.replace("&Fields(player->px)->field_0x198", "&last->field_0x198"))],
})
REPL.update({
    "d_upfn": base_s + [("#pragma opt_dead_assignments off\n" + FC, UPF + "#pragma opt_dead_assignments off\n" + FC), (L, L.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&(const Vec3f &)UpVector43()"))],
    "d_cref": base_s + [(L, "    const Vec3f &worldUp = Vec3f(0.0f, 1.0f, 0.0f);\n" + L.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&worldUp"))],
    "d_xyz": base_s + [(L, "    Vec3f worldUp;\n    worldUp.x = 0.0f;\n    worldUp.y = 1.0f;\n    worldUp.z = 0.0f;\n" + L.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&worldUp"))],
    "d_ctor_fn": base_s + [(L, L.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&(const Vec3f &)Vec3f(0.0f, 1.0f, -0.0f + 0.0f)"))],
})
AV = ("inline void AssignVector43(Vec3f &dst, const Vec3f &src) {\n    fn_800091D0(&dst, &src);\n}\n\n"
      "inline void AssignVectorP43(Vec3f *dst, const Vec3f &src) {\n    fn_800091D0(dst, &src);\n}\n\n")
PF = "#pragma opt_dead_assignments off\n" + FC
LA = ("    AssignVector43(Fields(player->px)->field_0x17C,\n"
      "                   fn_8040B67C(&Fields(player->px)->field_0x198, &(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)));\n")
LB = ("    AssignVectorP43(&Fields(player->px)->field_0x17C,\n"
      "                    fn_8040B67C(&Fields(player->px)->field_0x198, &(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)));\n")
REPL.update({
    "e_av": base_s + [(PF, AV + PF), (L, LA)],
    "e_avp": base_s + [(PF, AV + PF), (L, LB)],
    "e_av_named": base_s + [(PF, AV + PF), (L, "    Vec3f worldUp(0.0f, 1.0f, 0.0f);\n" + LA.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&worldUp"))],
})
# (next round)
for keys in (["dead", "life"], ["dead", "cse"], ["dead", "licm"], ["dead", "ptr"], ["dead", "sr"], ["dead", "sched"], ["dead", "life", "cse"]):
    REPL["f_" + "+".join(keys)] = ns["REPL"]["A_get_all"] + prag(keys) + [(F, FC)]
    REPL["f_B_" + "+".join(keys)] = ns["REPL"]["B_px_get"] + prag(keys) + [(F, FC)]
REPL.update({"c_dead_Lnamed": base_s + [(L, L_named)], "c_dead_Lcref": base_s + [(L, "    const Vec3f &worldUp = Vec3f(0.0f, 1.0f, 0.0f);\n" + L.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&worldUp"))]})
REPL.update({"g_block": base_s + [(L, "    {\n        Vec3f worldUp(0.0f, 1.0f, 0.0f);\n" + L.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&worldUp").replace("    fn_800091D0", "        fn_800091D0") + "    }\n")],
        "g_block_all_tail": base_s + [(L + T, "    {\n        Vec3f worldUp(0.0f, 1.0f, 0.0f);\n" + L.replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "&worldUp") + T + "    }\n")],
        })
NSD = ("namespace PlayerUtilRef43 {\nextern \"C\" Vec3f fn_8040B67C(const Mtx34f *matrix, const Vec3f &point);\n}\n\n")
NSD2 = ("namespace PlayerUtilRef43 {\nextern \"C\" Vec3f fn_8040B67C(const UnkPlayerMtx_800930AC *matrix, const Vec3f *point);\n}\n\n")
NSD3 = ("namespace PlayerUtilRef43 {\nextern \"C\" Vec3f fn_8040B67C(const Mtx34f &matrix, const Vec3f &point);\n}\n\n")
REPL.update({
    "h_refpt": base_s + [(PF, NSD + PF), (L, L.replace("fn_8040B67C(", "PlayerUtilRef43::fn_8040B67C(").replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "Vec3f(0.0f, 1.0f, 0.0f)"))],
    "h_mtxtype": base_s + [(PF, NSD2 + PF), (L, L.replace("fn_8040B67C(", "PlayerUtilRef43::fn_8040B67C("))],
    "h_refboth": base_s + [(PF, NSD3 + PF), (L, L.replace("fn_8040B67C(&", "PlayerUtilRef43::fn_8040B67C(").replace("&(const Vec3f &)Vec3f(0.0f, 1.0f, 0.0f)", "Vec3f(0.0f, 1.0f, 0.0f)"))],
})
