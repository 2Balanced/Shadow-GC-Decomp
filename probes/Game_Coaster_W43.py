"""Wave 43: Coaster::Behave, the running-back call. Model of the list scheduler: retail's lbz wins the
tie against m_backward's load at the cycle both are ready, so its chain is one instruction longer
(the u8 parameter's zero extension, removed later), while the float argument still wins cycle 0
over the record's load (so it comes first in the original order: the step computed after the
manager's call and before the record)."""
SCORE = ["Behave__7CoasterFf"]
DECL = "bool fn_8001C91C(UnkPathManager_8001B494 *manager, PathCtrl *path, int backward,\n                 GadgetCharInfo *charInfo, Vec3f *rotation, int arg5, float distance);"
CALL = """            bool end = fn_8001C91C(fn_8001B494(), m_path.get(), m_backward, m_chara.get(), &m_rotation,
                                   lbl_805EEEC0->returnLoops, m_params.moveSpeed * dt);
"""


def prm(t):
    return (DECL, DECL.replace("int arg5", t + " arg5"))


MGR = "            UnkPathManager_8001B494 *manager = fn_8001B494();\n"
STEP = "            float step = m_params.moveSpeed * dt;\n"
C_MS = CALL.replace("fn_8001B494()", "manager").replace("m_params.moveSpeed * dt", "step")
C_M = CALL.replace("fn_8001B494()", "manager")
C_S = CALL.replace("m_params.moveSpeed * dt", "step")
REPL = {
    "base": [],
    "u8_mgr_step": [prm("u8"), (CALL, MGR + STEP + C_MS)],
    "bool_mgr_step": [prm("bool"), (CALL, MGR + STEP + C_MS)],
    "int_mgr_step": [(CALL, MGR + STEP + C_MS)],
    "u8_step_mgr": [prm("u8"), (CALL, STEP + MGR + C_MS)],
    "u8_mgr": [prm("u8"), (CALL, MGR + C_M)],
    "u8_step": [prm("u8"), (CALL, STEP + C_S)],
    "uchar_mgr_step": [prm("unsigned char"), (CALL, MGR + STEP + C_MS)],
    "u8_mgr_step_loops": [prm("u8"), (CALL, MGR + STEP + "            u8 loops = lbl_805EEEC0->returnLoops;\n"
                                      + C_MS.replace("lbl_805EEEC0->returnLoops", "loops"))],
    "u8_mgr_step_rec": [prm("u8"), (CALL, MGR + STEP + "            const CoasterStageConfig *record = lbl_805EEEC0;\n"
                                    + C_MS.replace("lbl_805EEEC0->returnLoops", "record->returnLoops"))],
    "u8_mgr_rec_step": [prm("u8"), (CALL, MGR + "            const CoasterStageConfig *record = lbl_805EEEC0;\n" + STEP
                                    + C_MS.replace("lbl_805EEEC0->returnLoops", "record->returnLoops"))],
}
FB = "void Coaster::Behave(float dt) {"
EB = "void Coaster::ReloadPlacement(UnkPlacement_800C9CD0 *owner) {"
SO = [(FB, "#pragma scheduling off\n" + FB), (EB, "#pragma scheduling reset\n" + EB)]
REPL["so_base"] = SO
REPL["so_u8"] = SO + [prm("u8")]
REPL["so_u8_mgr_step"] = SO + [prm("u8"), (CALL, MGR + STEP + C_MS)]
# The step as a compiler temporary computed ahead of the arguments: an inline function's result.
HS = ("inline float CoasterStep_(const Coaster *c, float dt) { return c->m_params.moveSpeed * dt; }\n"
      "inline float CoasterSpeed_(const Coaster *c) { return c->m_params.moveSpeed; }\n")
C_MI = CALL.replace("fn_8001B494()", "manager").replace("m_params.moveSpeed * dt", "CoasterStep_(this, dt)")
C_MG = CALL.replace("fn_8001B494()", "manager").replace("m_params.moveSpeed * dt", "CoasterSpeed_(this) * dt")
C_I = CALL.replace("m_params.moveSpeed * dt", "CoasterStep_(this, dt)")
C_G = CALL.replace("m_params.moveSpeed * dt", "CoasterSpeed_(this) * dt")
for t in ("u8", "int", "bool"):
    REPL[t + "_mgr_istep"] = [prm(t), (FB, HS + FB), (CALL, MGR + C_MI)]
    REPL[t + "_mgr_ispeed"] = [prm(t), (FB, HS + FB), (CALL, MGR + C_MG)]
    REPL[t + "_istep"] = [prm(t), (FB, HS + FB), (CALL, C_I)]
    REPL[t + "_ispeed"] = [prm(t), (FB, HS + FB), (CALL, C_G)]
PB = [(FB, "#pragma opt_propagation off\n" + FB), (EB, "#pragma opt_propagation reset\n" + EB)]
REPL["u8_prop_mgr_step"] = PB + [prm("u8"), (CALL, MGR + STEP + C_MS)]
REPL["u8_prop"] = PB + [prm("u8")]
PSO = [(FB, "#pragma opt_propagation off\n#pragma scheduling off\n" + FB), (EB, "#pragma opt_propagation reset\n#pragma scheduling reset\n" + EB)]
REPL["so_u8_prop_mgr_step"] = PSO + [prm("u8"), (CALL, MGR + STEP + C_MS)]
REPL["so_u8_mgr_istep"] = SO + [prm("u8"), (FB, HS + FB), (CALL, MGR + C_MI)]
# Model (pre-RA list order by height, post-RA cycle schedule): retail needs the lbz one longer (u8
# parameter) and the path's value one instruction longer too, so the path ties with the lbz ahead
# of it. Spellings of the path argument under the u8 parameter:
def pth(expr):
    return (CALL, CALL.replace("m_path.get()", expr))
for t in ("u8", "bool"):
    REPL[t + "_p_arrow"] = [prm(t), pth("m_path.operator->()")]
    REPL[t + "_p_deref"] = [prm(t), pth("&*m_path")]
    REPL[t + "_p_cast"] = [prm(t), pth("(PathCtrl *)m_path.get()")]
    REPL[t + "_p_local"] = [prm(t), (CALL, "            PathCtrl *path = m_path.get();\n" + CALL.replace("m_path.get()", "path"))]
    REPL[t + "_p_mgr_local"] = [prm(t), (CALL, MGR + "            PathCtrl *path = m_path.get();\n" + CALL.replace("m_path.get()", "path").replace("fn_8001B494()", "manager"))]
    REPL[t + "_pc_arrow"] = [prm(t), (CALL, CALL.replace("m_path.get()", "m_path.operator->()").replace("m_chara.get()", "m_chara.operator->()"))]
NC = [("static const CoasterStageConfig *lbl_805EEEC0;", "static CoasterStageConfig *lbl_805EEEC0;"),
      ("            lbl_805EEEC0 = &lbl_804BED6C[i];", "            lbl_805EEEC0 = (CoasterStageConfig *)&lbl_804BED6C[i];")]
REPL["u8_nonconst"] = [prm("u8")] + NC
REPL["int_nonconst"] = NC
REPL["bool_nonconst"] = [prm("bool")] + NC
REPL["u8_nonconst_istep_mgr"] = [prm("u8"), (FB, HS + FB), (CALL, MGR + C_MI)] + NC
# const u8 -> u8 adds a no-op conversion to the lbz chain (u8_nonconst behaves like int). Look for
# the same on the float (cycle model: lfs must still win cycle 0) or on the path (height model).
def fl(expr):
    return (CALL, CALL.replace("m_params.moveSpeed * dt", expr))
REPL.update({
    "u8_f_cref": [prm("u8"), fl("((const CoasterParams &)m_params).moveSpeed * dt")],
    "u8_f_cast": [prm("u8"), fl("(float)(m_params.moveSpeed * dt)")],
    "u8_f_constlocal": [prm("u8"), (CALL, MGR + "            const float speed = m_params.moveSpeed;\n" + C_M.replace("m_params.moveSpeed * dt", "speed * dt"))],
    "u8_p_cref": [prm("u8"), pth("((const boost::shared_ptr<PathCtrl> &)m_path).get()")],
    "u8_p_constcast": [prm("u8"), pth("const_cast<PathCtrl *>(m_path.get())")],
    "u8_p_cpath": [prm("u8"), (CALL, MGR + "            PathCtrl *const path = m_path.get();\n" + C_M.replace("m_path.get()", "path"))],
})
def proto(**kw):
    d = DECL.replace("int arg5", kw.get("a5", "u8") + " arg5")
    if kw.get("p"):
        d = d.replace("PathCtrl *path", "const PathCtrl *path")
    if kw.get("c"):
        d = d.replace("GadgetCharInfo *charInfo", "const GadgetCharInfo *charInfo")
    if kw.get("r"):
        d = d.replace("Vec3f *rotation", "const Vec3f *rotation")
    if kw.get("m"):
        d = d.replace("UnkPathManager_8001B494 *manager", "const UnkPathManager_8001B494 *manager")
    return (DECL, d)
REPL.update({
    "pr_p": [proto(p=1)],
    "pr_c": [proto(c=1)],
    "pr_pc": [proto(p=1, c=1)],
    "pr_r": [proto(r=1)],
    "pr_m": [proto(m=1)],
    "pr_int_p": [proto(a5="int", p=1)],
})
D2 = DECL.replace("int arg5", "u8 arg5")
CALL1 = """            bool end = fn_8001C91C(fn_8001B494(), m_path.get(), m_backward, m_chara.get(), &m_rotation, 1,
"""
REPL.update({
    "ref_path": [(DECL, D2 + "\ninline bool fn_8001C91C_(UnkPathManager_8001B494 *m, PathCtrl &p, int b, GadgetCharInfo *c, Vec3f *r, u8 l, float d) { return fn_8001C91C(m, &p, b, c, r, l, d); }"),
                 (CALL, CALL.replace("fn_8001C91C(", "fn_8001C91C_(").replace("m_path.get()", "*m_path"))],
    "u8_backward_u32": [prm("u8"), (CALL, CALL.replace("m_backward,", "(u32)m_backward,"))],
    "u8_path_u32": [prm("u8"), (CALL, CALL.replace("m_path.get()", "(PathCtrl *)(u32)m_path.get()"))],
    "u8_case1_too": [prm("u8")],
})
# BossSonicDesireMove's lever: an inline function's arguments are evaluated before its body and a
# loaded argument stays a temporary (not forwarded). The speed loaded through an inline multiply.
HM = "inline float MulF_(float a, float b) { return a * b; }\n"
def ml(expr, mgr=True, t="u8"):
    c = CALL.replace("m_params.moveSpeed * dt", expr)
    if mgr:
        c = MGR + c.replace("fn_8001B494()", "manager")
    return [prm(t), (FB, HM + FB), (CALL, c)]
REPL.update({
    "mul_mgr": ml("MulF_(m_params.moveSpeed, dt)"),
    "mul_mgr_dtfirst": ml("MulF_(dt, m_params.moveSpeed)"),
    "mul_nomgr": ml("MulF_(m_params.moveSpeed, dt)", mgr=False),
    "mul_mgr_int": ml("MulF_(m_params.moveSpeed, dt)", t="int"),
    "mul_mgr_bool": ml("MulF_(m_params.moveSpeed, dt)", t="bool"),
})
# The float argument ahead of the byte in the prototype: under the EABI the float still goes in f1
# and the byte in r8, but the arguments are generated in the prototype's order, so the float's
# load comes before the record's and wins the tie of the cycle-0 pick.
def swapped(t):
    d = "bool fn_8001C91C(UnkPathManager_8001B494 *manager, PathCtrl *path, int backward,\n                 GadgetCharInfo *charInfo, Vec3f *rotation, float distance, %s arg5);" % t
    c2 = CALL.replace("lbl_805EEEC0->returnLoops, m_params.moveSpeed * dt", "m_params.moveSpeed * dt, lbl_805EEEC0->returnLoops")
    c1 = CALL1 + "                                   m_params.moveSpeed * dt);\n"
    c1n = CALL1.replace("&m_rotation, 1,\n", "&m_rotation,\n") + "                                   m_params.moveSpeed * dt, 1);\n"
    return [(DECL, d), (CALL, c2), (c1, c1n)]
REPL.update({
    "sw_u8": swapped("u8"),
    "sw_bool": swapped("bool"),
    "sw_int": swapped("int"),
})
