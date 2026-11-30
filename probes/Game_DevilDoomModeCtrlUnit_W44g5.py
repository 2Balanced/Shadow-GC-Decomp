"""Wave 44 (g5): BELOW_HALF's constructor (this r30, moveCamera r31 in retail). By the colouring
rule both are set aside in retail (19 or more neighbours each, the local numbered later and so
coloured first); under GC/2.7 the flag has fewer. Variants add values inside the flag's range."""
SCORE = ["__ct__32DevilDoomModeCtrlUnit_BELOW_HALFFP17DevilDoomVarParam"]
C = "class DevilDoomModeCtrlUnit_EDIT : public DevilDoomCtrlUnit {" + chr(10)
HELP = ("static inline _stMtnPlayWork *MotionOf(DevilDoomVarParam *owner) {\n    return owner->m_motion;\n}\n"
        "static inline bool EyeOpen(const DevilDoomVarParam *owner, int eye) {\n    return owner->m_eyeOpen[eye];\n}\n"
        "static inline s32 MotionBaseOf(const DevilDoomVarParam *owner) {\n    return owner->m_motionBase;\n}\n")
L1 = "        bool moveCamera = false;\n        fn_804165D8(m_owner->m_motion, 0, -1, -1);\n"
L2 = "        fn_80416148(m_owner->m_motion, 0, 30.0f);\n        fn_80417568(m_owner->m_motion, m_owner->m_motionBase + 0xD);\n"
L3 = "        if (m_owner->m_eyeOpen[1]) {\n            fn_80416F28(m_owner->m_motion, 0, 7, 0);\n            moveCamera = true;\n        }\n        m_owner->m_stopped = 1;\n        m_owner->m_fixed = 1;\n        m_owner->m_eyeClosing = 0;\n"
M = lambda s, n=99: s.replace("m_owner->m_motion,", "MotionOf(m_owner),", n)
A = L1 + L2 + L3
E = lambda s: s.replace("m_owner->m_eyeOpen[1]", "EyeOpen(m_owner, 1)")
B = lambda s: s.replace("m_owner->m_motionBase", "MotionBaseOf(m_owner)")
REPL = {
    "m1": [(C, HELP + C), (A, M(A, 1))],
    "m2": [(C, HELP + C), (A, M(A, 2))],
    "m3": [(C, HELP + C), (A, M(A, 3))],
    "m4": [(C, HELP + C), (A, M(A, 4))],
    "m4e": [(C, HELP + C), (A, E(M(A, 4)))],
    "m4eb": [(C, HELP + C), (A, B(E(M(A, 4))))],
    "e": [(C, HELP + C), (A, E(A))],
    "eb": [(C, HELP + C), (A, B(E(A)))],
}
