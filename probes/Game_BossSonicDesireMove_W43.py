"""Wave 43: KeepAway and Approach. In `target + Normalize(npc - target) * 10` GC/2.7 keeps the
target's pointer in a saved register across the vector calls, retail reloads it from the stack
after them: the outer call's first argument (an inline operator->) is evaluated ahead of the
nested calls under GC/2.7. Spellings of the target's position without an inline call."""
SCORE = ["KeepAway__Q56Player3Npc9BossSonic6Desire4MoveFv", "Approach__Q56Player3Npc9BossSonic6Desire4MoveFv"]
ST = """                        &(const Vec3f &)fn_8040CDD0(&target->m_position,
                                                    &(const Vec3f &)fn_8040CDA8(&(const Vec3f &)fn_8040CEE8(&(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&npc->m_position, &target->m_position)), 10.0f)));
"""


def st(outer, inner="&target->m_position", npc="&npc->m_position"):
    return ST.replace("fn_8040CDD0(&target->m_position", "fn_8040CDD0(" + outer).replace(
        "(&npc->m_position, &target->m_position)", "(" + npc + ", " + inner + ")")


def both(new):
    # the statement stands in both functions
    return [(ST, new), (ST, new)]


REPL = {
    "base": [],
    "px": both(st("&target.px->m_position")),
    "get": both(st("&target.get()->m_position")),
    "deref": both(st("&(*target).m_position")),
    "px_both": both(st("&target.px->m_position", "&target.px->m_position")),
    "px_all": both(st("&target.px->m_position", "&target.px->m_position", "&npc.px->m_position")),
}
# Approach: retail reads the circle speed into f31 ahead of the Normalize call.
CS = "            fn_800091D0(&AS_VEC(side), &(const Vec3f &)fn_8040CDA8(&(const Vec3f &)fn_8040CEE8(&AS_VEC(side)), m_work->m_params->m_circleSpeed));\n"
CSL = CS.replace("m_work->m_params->m_circleSpeed", "speed")
PX = both(st("&target.px->m_position"))
REPL.update({
    "px_speed_before": PX + [(CS, "            float speed = m_work->m_params->m_circleSpeed;\n" + CSL)],
    "px_speed_side": PX + [("            UnkCopyVector3_800091EC side;\n", "            float speed = m_work->m_params->m_circleSpeed;\n            UnkCopyVector3_800091EC side;\n"), (CS, CSL)],
    "px_speed_else": PX + [("            int count = 0;\n            fn_800091D0(&center,", "            float speed = m_work->m_params->m_circleSpeed;\n            int count = 0;\n            fn_800091D0(&center,"), (CS, CSL)],
    "px_speed_inl": PX + [(CS, CS.replace("m_work->m_params->m_circleSpeed", "CircleSpeed_(m_work)")),
                          ("class Move : public BossSonicDesireBase {", "inline float CircleSpeed_(const shared_ptr<BossSonicWork> &work) { return work->m_params->m_circleSpeed; }\n\nclass Move : public BossSonicDesireBase {")],
})
INLP = "inline float CircleSpeedP_(const BossSonicWork *work) { return work->m_params->m_circleSpeed; }\n\nclass Move : public BossSonicDesireBase {"
INLPX = "inline float CircleSpeedX_(const shared_ptr<BossSonicWork> &work) { return work.px->m_params->m_circleSpeed; }\n\nclass Move : public BossSonicDesireBase {"
CLS = "class Move : public BossSonicDesireBase {"
REPL.update({
    "px_speed_inl_get": PX + [(CS, CS.replace("m_work->m_params->m_circleSpeed", "CircleSpeedP_(m_work.get())")), (CLS, INLP)],
    "px_speed_inl_px": PX + [(CS, CS.replace("m_work->m_params->m_circleSpeed", "CircleSpeedP_(m_work.px)")), (CLS, INLP)],
    "px_speed_inl_ref_px": PX + [(CS, CS.replace("m_work->m_params->m_circleSpeed", "CircleSpeedX_(m_work)")), (CLS, INLPX)],
    "px_speed_px_direct": PX + [(CS, CS.replace("m_work->m_params->m_circleSpeed", "m_work.px->m_params->m_circleSpeed"))],
})
def sp(expr):
    return PX + [(CS, CS.replace("m_work->m_params->m_circleSpeed", expr))]
WM = ("    void UpdateTarget();\n", "    void UpdateTarget();\n    float CircleSpeed_() const { return m_params->m_circleSpeed; }\n    BossSonicParams *Params_() const { return m_params; }\n")
MM = ("    void UpdateDestination();\n", "    void UpdateDestination();\n    float CircleSpeedM_() { return m_work.px->m_params->m_circleSpeed; }\n    BossSonicParams *ParamsM_() { return m_work.px->m_params; }\n")
REPL.update({
    "sp_get": sp("m_work.get()->m_params->m_circleSpeed"),
    "sp_star": sp("(*m_work).m_params->m_circleSpeed"),
    "sp_wmember": sp("m_work->CircleSpeed_()"),
    "sp_wparams": sp("m_work->Params_()->m_circleSpeed"),
    "sp_mmember": sp("CircleSpeedM_()") + [MM],
    "sp_mparams": sp("ParamsM_()->m_circleSpeed") + [MM],
})
HDR = {"sp_wmember": {"Game/BossSonic.h": [WM]}, "sp_wparams": {"Game/BossSonic.h": [WM]}}
SCALE = ("inline Vec3f ScaleVector_(const Vec3f &v, float s) { return fn_8040CDA8(&v, s); }\n"
         "inline Vec3f ScaleVectorP_(const Vec3f *v, float s) { return fn_8040CDA8(v, s); }\n\nclass Move : public BossSonicDesireBase {")
REPL.update({
    "sc_ref": PX + [(CLS, SCALE), (CS, "            fn_800091D0(&AS_VEC(side), &(const Vec3f &)ScaleVector_(fn_8040CEE8(&AS_VEC(side)), m_work->m_params->m_circleSpeed));\n")],
    "sc_ptr": PX + [(CLS, SCALE), (CS, "            fn_800091D0(&AS_VEC(side), &(const Vec3f &)ScaleVectorP_(&(const Vec3f &)fn_8040CEE8(&AS_VEC(side)), m_work->m_params->m_circleSpeed));\n")],
})
STS = """                        &(const Vec3f &)fn_8040CDD0(&target->m_position,
                                                    &(const Vec3f &)ScaleVector_(fn_8040CEE8(&(const Vec3f &)((VectorSubtractFn)fn_8040CD74)(&npc->m_position, &target->m_position)), 10.0f)));
"""
SCR = (CS, "            fn_800091D0(&AS_VEC(side), &(const Vec3f &)ScaleVector_(fn_8040CEE8(&AS_VEC(side)), m_work->m_params->m_circleSpeed));\n")
REPL.update({
    "sc_all": [(CLS, SCALE), (ST, STS), (ST, STS), SCR],
    "sc_all_px": [(CLS, SCALE), (ST, STS.replace("fn_8040CDD0(&target->m_position", "fn_8040CDD0(&target.px->m_position")), (ST, STS.replace("fn_8040CDD0(&target->m_position", "fn_8040CDD0(&target.px->m_position")), SCR],
})
