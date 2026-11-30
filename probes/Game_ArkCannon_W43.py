"""Wave 43: ArkCannon::Aim with fn_8040F8FC returning float (retail's unrounded store) and the
step spelled through helpers, names and other groupings, to move the rounded angle to f4 and the
step to f0."""
SCORE = ["Aim__9ArkCannonFQ25boost21shared_ptr<8CharInfo>f"]
_F = ("double fn_8040F8FC(const Vec3f *a, const Vec3f *b);", "float fn_8040F8FC(const Vec3f *a, const Vec3f *b);")
FD = "bool ArkCannon::Aim(boost::shared_ptr<CharInfo> enemy, float dt) {"
A = "    float angle = fn_8040F8FC(&front, &direction);\n    float step = 45.0f * dt * (lbl_805FAD38 / 180.0f);\n"
T = "    if (angle < step) {\n        aimed = true;\n    }\n"
H1 = "inline float AimDegToRad_(float d) {\n    return d * (lbl_805FAD38 / 180.0f);\n}\n"
H2 = "inline float AimRadPerDeg_() {\n    return lbl_805FAD38 / 180.0f;\n}\n"
H3 = "inline float AimTurn_(float dt) {\n    return 45.0f * dt * (lbl_805FAD38 / 180.0f);\n}\n"
STEPS = {
    "rate_first": "    float step = (lbl_805FAD38 / 180.0f) * (45.0f * dt);\n",
    "rate_named": "    float rate = lbl_805FAD38 / 180.0f;\n    float step = 45.0f * dt * rate;\n",
    "rate_named2": "    float rate = lbl_805FAD38 / 180.0f;\n    float step = rate * (45.0f * dt);\n",
    "deg_named": "    float deg = 45.0f * dt;\n    float step = deg * (lbl_805FAD38 / 180.0f);\n",
    "speed_named": "    float speed = 45.0f;\n    float step = speed * dt * (lbl_805FAD38 / 180.0f);\n",
    "h_deg2rad": "    float step = AimDegToRad_(45.0f * dt);\n",
    "h_rate": "    float step = 45.0f * dt * AimRadPerDeg_();\n",
    "h_turn": "    float step = AimTurn_(dt);\n",
    "div_last": "    float step = 45.0f * dt * lbl_805FAD38 / 180.0f;\n",
    "dt_first": "    float step = dt * 45.0f * (lbl_805FAD38 / 180.0f);\n",
}
REPL = {}
for k, s in STEPS.items():
    for ret in ("f", "d"):
        pairs = ([_F] if ret == "f" else []) + [(FD, H1 + H2 + H3 + FD),
                                                (A, "    float angle = fn_8040F8FC(&front, &direction);\n" + s)]
        REPL[ret + "_" + k] = pairs
        pairs2 = ([_F] if ret == "f" else []) + [(FD, H1 + H2 + H3 + FD),
                                                 (A, s + "    float angle = fn_8040F8FC(&front, &direction);\n")]
        REPL[ret + "_" + k + "_sfirst"] = pairs2
import itertools
ND = "void ArkCannon::Fire(u32 index, boost::shared_ptr<CharInfo> enemy) {"
DBL = "    double result = fn_8040F8FC(&front, &direction);\n    float angle = result;\n    float step = 45.0f * dt * (lbl_805FAD38 / 180.0f);\n    if ((float)result < step) {\n        aimed = true;\n    }\n"
PRS = ["opt_common_subs", "opt_propagation", "opt_dead_assignments", "opt_lifetimes"]
for n in (1, 2):
    for combo in itertools.combinations(PRS, n):
        pre = "".join("#pragma %s off\n" % p for p in combo)
        post = "".join("#pragma %s reset\n" % p for p in combo)
        nm = "_".join(p.replace("opt_", "")[:4] for p in combo)
        REPL["P_" + nm] = [(FD, pre + FD), (ND, post + ND)]
        REPL["Pf_" + nm] = [_F, (FD, pre + FD), (ND, post + ND)]
        REPL["Pdbl_" + nm] = [(FD, pre + FD), (ND, post + ND), (A + T, DBL)]
TV = {
    "gt": "    if (step > angle) {\n        aimed = true;\n    }\n",
    "notge": "    if (!(angle >= step)) {\n        aimed = true;\n    }\n",
    "boollocal": "    bool close = angle < step;\n    if (close) {\n        aimed = true;\n    }\n",
    "assign": "    aimed = angle < step;\n",
    "cmpcopy": "    float a = angle;\n    if (a < step) {\n        aimed = true;\n    }\n",
}
for k, t in TV.items():
    REPL["fT_" + k] = [_F, (T, t)]
    REPL["fT_" + k + "_p"] = [_F, (T, t), (FD, "#pragma opt_propagation off\n" + FD), (ND, "#pragma opt_propagation reset\n" + ND)]
# the angle assigned after the step
REPL["f_angle_after"] = [_F, (A, "    float angle;\n    float step = 45.0f * dt * (lbl_805FAD38 / 180.0f);\n    angle = fn_8040F8FC(&front, &direction);\n")]
REPL["f_angle_decl_first"] = [_F, (A, "    float angle;\n    angle = fn_8040F8FC(&front, &direction);\n    float step = 45.0f * dt * (lbl_805FAD38 / 180.0f);\n")]
CALL = "    angle = fn_800704AC(angle, (float)step);\n"
CC = "    float a = angle;\n    if (a < step) {\n        aimed = true;\n    }\n"
def cc(prs, call=None, t=CC):
    pre = "".join("#pragma %s off\n" % p for p in prs)
    post = "".join("#pragma %s reset\n" % p for p in prs)
    out = [_F, (T, t), (FD, pre + FD), (ND, post + ND)]
    if call is not None:
        out.append((CALL, call))
    return out
CALLS = {
    "limit": "    float limit = step;\n    angle = fn_800704AC(angle, limit);\n",
    "cref": "    angle = fn_800704AC(angle, (const float &)step);\n",
    "refres": "    const float &clamped = fn_800704AC(angle, (float)step);\n    angle = clamped;\n",
    "fcast2": "    angle = fn_800704AC((float)angle, (float)step);\n",
    "angref": "    float &ar = angle;\n    ar = fn_800704AC(ar, (float)step);\n",
}
for k, c in CALLS.items():
    REPL["CC_p_" + k] = cc(["opt_propagation"], c)
REPL["CC_d"] = cc(["opt_dead_assignments"])
REPL["CC_l"] = cc(["opt_lifetimes"])
REPL["CC_c"] = cc(["opt_common_subs"])
REPL["CC_pc"] = cc(["opt_propagation", "opt_common_subs"])
REPL["CC_pl"] = cc(["opt_propagation", "opt_lifetimes"])
REPL["CC_pd"] = cc(["opt_propagation", "opt_dead_assignments"])
REPL["CC_ps"] = cc(["opt_propagation", "opt_strength_reduction"])
REPL["CC_pli"] = cc(["opt_propagation", "opt_loop_invariants"])
CC2 = "    const float a = angle;\n    if (a < step) {\n        aimed = true;\n    }\n"
REPL["CC2"] = cc([], None, CC2)
REPL["CC2_p"] = cc(["opt_propagation"], None, CC2)
