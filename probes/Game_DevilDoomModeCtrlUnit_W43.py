"""Wave 43: BELOW_HALF's constructor (retail: moveCamera r31, this r30; GC/2.7 swaps them, as in
DEATH's matching constructor). GadgetModelInfo's update took retail's order once one of its
named locals was read through an inline function (a compiler temporary): values reached through
inline helpers in the parts that BELOW_HALF has and DEATH has not."""
SCORE = ["__ct__32DevilDoomModeCtrlUnit_BELOW_HALFFP17DevilDoomVarParam"]
SIG = [("this", r"^mr\s+(r\d+),r3$"), ("move", r"^li\s+(r\d+),1$")]
C = "class DevilDoomModeCtrlUnit_EDIT : public DevilDoomCtrlUnit {\n"
ACT = "        m_owner->m_active = 0;\n"
SIDE = (ACT + "        if (m_owner->m_eyeOpen[0]) {\n            m_side = 0;\n        } else {\n            m_side = 1;\n"
        "        }\n        m_count = 0;\n")
EYE1 = ("        if (m_owner->m_eyeOpen[1]) {\n            fn_80416F28(m_owner->m_motion, 0, 7, 0);\n"
        "            moveCamera = true;\n        }\n        m_owner->m_stopped = 1;\n        m_owner->m_fixed = 1;\n"
        "        m_owner->m_eyeClosing = 0;\n")
DOOM = "        fn_803358D0(m_owner, new DevilDoomCtrlUnit_DoomsEye(m_owner, m_owner->m_motionBase + 0x19));\n"
START = ("        bool moveCamera = false;\n        fn_804165D8(m_owner->m_motion, 0, -1, -1);\n"
         "        fn_80416148(m_owner->m_motion, 0, 30.0f);\n")
HELP = ("static inline bool EyeOpen(const DevilDoomVarParam *owner, int eye) {\n    return owner->m_eyeOpen[eye];\n}\n"
        "static inline _stMtnPlayWork *MotionOf(DevilDoomVarParam *owner) {\n    return owner->m_motion;\n}\n"
        "static inline s32 SideOf(const DevilDoomVarParam *owner) {\n    return owner->m_eyeOpen[0] ? 0 : 1;\n}\n"
        "static inline bool SetTrue(bool *b) {\n    *b = true;\n    return true;\n}\n")
REPL = {
    "side_ternary": [(SIDE, ACT + "        m_side = m_owner->m_eyeOpen[0] ? 0 : 1;\n        m_count = 0;\n")],
    "side_inline": [(C, HELP + C), (SIDE, ACT + "        m_side = SideOf(m_owner);\n        m_count = 0;\n")],
    "side_not": [(SIDE, ACT + "        m_side = !m_owner->m_eyeOpen[0];\n        m_count = 0;\n")],
    "eye1_inline": [(C, HELP + C), (EYE1, EYE1.replace("m_owner->m_eyeOpen[1]", "EyeOpen(m_owner, 1)"))],
    "eye0_inline": [(C, HELP + C), (SIDE, SIDE.replace("m_owner->m_eyeOpen[0]", "EyeOpen(m_owner, 0)"))],
    "both_inline": [(C, HELP + C), (SIDE, SIDE.replace("m_owner->m_eyeOpen[0]", "EyeOpen(m_owner, 0)")),
                    (EYE1, EYE1.replace("m_owner->m_eyeOpen[1]", "EyeOpen(m_owner, 1)"))],
    "motion_inline": [(C, HELP + C), (START, START.replace("m_owner->m_motion", "MotionOf(m_owner)"))],
    "doom_local": [(DOOM, "        DevilDoomCtrlUnit_DoomsEye *eye = new DevilDoomCtrlUnit_DoomsEye(m_owner, m_owner->m_motionBase + 0x19);\n        fn_803358D0(m_owner, eye);\n")],
    "doom_base_local": [(DOOM, "        BossCtrlUnit *eye = new DevilDoomCtrlUnit_DoomsEye(m_owner, m_owner->m_motionBase + 0x19);\n        fn_803358D0(m_owner, eye);\n")],
    "move_inline_set": [(C, HELP + C), (EYE1, EYE1.replace("moveCamera = true;", "SetTrue(&moveCamera);"))],
}
