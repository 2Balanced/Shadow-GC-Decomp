"""Wave 43: BkChibiChaos::Update case 1, the subtraction's argument set-up (retail r5, r3, r4).
The difference as an operator on the core position's type or a free operator, the position's
reference bound to a named local first, and the subtraction's result through a named local."""
SCORE = ["Update__Q27BkChaos12BkChibiChaosFf"]
F = "void BkChibiChaos::Update(float dt) {"
HELP = """inline Vec3f operator-(const Fn8040CopyVector3 &a, const Vec3f &b) {
    return ((VectorSubtractFn)fn_8040CD74)(reinterpret_cast<const Vec3f *>(&a), &b);
}
inline Vec3f SubVal_(Fn8040CopyVector3 a, const Vec3f &b) {
    return ((VectorSubtractFn)fn_8040CD74)(reinterpret_cast<const Vec3f *>(&a), &b);
}
"""
H = (F, HELP + F)
C1 = """        fn_800091EC(&toCore, &(const Vec3f &)Subtract(
                                 reinterpret_cast<const Vec3f &>(m_owner->GetCorePosition()),
                                 m_info->m_position));
"""
CORE = "m_owner->GetCorePosition()"
REPL = {
    "op_minus": [H, (C1, "        fn_800091EC(&toCore, &(const Vec3f &)(" + CORE + " - m_info->m_position));\n")],
    "pos_ref": [(C1, "        const Vec3f &position = m_info->m_position;\n" + C1.replace("m_info->m_position));", "position));"))],
    "core_ref": [(C1, "        const Vec3f &core = reinterpret_cast<const Vec3f &>(m_owner->GetCorePosition());\n"
                       "        fn_800091EC(&toCore, &(const Vec3f &)Subtract(core, m_info->m_position));\n")],
    "res_ref": [(C1, "        const Vec3f &diff = Subtract(reinterpret_cast<const Vec3f &>(m_owner->GetCorePosition()),\n"
                      "                                     m_info->m_position);\n        fn_800091EC(&toCore, &diff);\n")],
    "direct_ref": [(C1, "        const Vec3f &diff = ((VectorSubtractFn)fn_8040CD74)(\n"
                         "            &reinterpret_cast<const Vec3f &>(m_owner->GetCorePosition()), &m_info->m_position);\n"
                         "        fn_800091EC(&toCore, &diff);\n")],
}
