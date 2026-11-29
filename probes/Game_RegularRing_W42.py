"""Wave 42: Ring::LayoutRings, the liner step in f30 (GC/2.7: f31): floats declared at function
level in other orders and sharings than wave 40's."""
SCORE = ["LayoutRings__Q211RegularRing4RingFPCQ211RegularRing10RingParams"]
SW = "    switch (params->type) {\n    case 0:\n"
C1 = "    case 1: {\n        float step = params->param0 / m_count;\n"
C2 = "        float angleStep = (360.0f / m_count) * (lbl_805FAD38 / 180.0f);\n        float radius = params->param0;\n"
C3 = "        float angleStep;\n        float step = params->param0 / m_count;\n        angleStep = (180.0f / m_count) * (lbl_805FAD38 / 180.0f);\n        float height = params->param1;\n"
c1 = "    case 1: {\n        step = params->param0 / m_count;\n"
def mk(top, c1=None, c2=None, c3=None):
    p = [(SW, "".join("    float %s;\n" % t for t in top) + SW)]
    if c1: p.append((C1, c1))
    if c2: p.append((C2, c2))
    if c3: p.append((C3, c3))
    return p
c2a = "        angleStep = (360.0f / m_count) * (lbl_805FAD38 / 180.0f);\n        float radius = params->param0;\n"
c2ar = "        angleStep = (360.0f / m_count) * (lbl_805FAD38 / 180.0f);\n        radius = params->param0;\n"
c2r = "        float angleStep = (360.0f / m_count) * (lbl_805FAD38 / 180.0f);\n        radius = params->param0;\n"
c3a = "        float step = params->param0 / m_count;\n        angleStep = (180.0f / m_count) * (lbl_805FAD38 / 180.0f);\n        float height = params->param1;\n"
c3as = "        step = params->param0 / m_count;\n        angleStep = (180.0f / m_count) * (lbl_805FAD38 / 180.0f);\n        float height = params->param1;\n"
c3all = "        step = params->param0 / m_count;\n        angleStep = (180.0f / m_count) * (lbl_805FAD38 / 180.0f);\n        height = params->param1;\n"
c3h = "        float angleStep;\n        float step = params->param0 / m_count;\n        angleStep = (180.0f / m_count) * (lbl_805FAD38 / 180.0f);\n        height = params->param1;\n"
REPL = {
  "t_a": mk(["angleStep"], None, c2a, c3a),
  "t_as": mk(["angleStep", "step"], c1, c2a, c3as),
  "t_sa": mk(["step", "angleStep"], c1, c2a, c3as),
  "t_r": mk(["radius"], None, c2r, None),
  "t_h": mk(["height"], None, None, c3h),
  "t_arhs": mk(["angleStep", "radius", "height", "step"], c1, c2ar, c3all),
  "t_hars": mk(["height", "angleStep", "radius", "step"], c1, c2ar, c3all),
  "t_s": mk(["step"], c1, None, None),
  "t_sarh": mk(["step", "angleStep", "radius", "height"], c1, c2ar, c3all),
  "t_ha": mk(["height", "angleStep"], None, c2a, c3a.replace("        float height = params->param1;\n", "        height = params->param1;\n")),
  "t_ra": mk(["radius", "angleStep"], None, c2ar, c3a),
  "t_ar": mk(["angleStep", "radius"], None, c2ar, c3a),
  "t_rs": mk(["radius", "step"], c1, c2r, c3a.replace("        float step", "        step").replace("        angleStep =", "        float angleStep;\n        angleStep =") if False else None),
}
Z = "                offset.z = -step * i;"
RA = mk(["radius", "angleStep"], None, c2ar, c3a)
RA2 = mk(["radius", "angleStep"], None, c2ar, None)
REPL.update({
  "ra_c2only": RA2,
  "ra_back": RA + [(C1, C1 + "        float back = -step;\n"), (Z, "                offset.z = back * i;")],
  "ra_neg_self": RA + [(C1, C1 + "        step = -step;\n"), (Z, "                offset.z = step * i;")],
  "ra_negdiv": RA + [(C1, "    case 1: {\n        float step = -(params->param0 / m_count);\n"), (Z, "                offset.z = step * i;")],
  "ra_i_neg": RA + [(Z, "                offset.z = i * -step;")],
  "ra_paren": RA + [(Z, "                offset.z = -(step * i);")],
  "ras": mk(["radius", "angleStep", "step"], c1, c2ar, c3a.replace("        float step", "        step")),
  "rsa": mk(["radius", "step", "angleStep"], c1, c2ar, c3a.replace("        float step", "        step")),
  "sra": mk(["step", "radius", "angleStep"], c1, c2ar, c3a.replace("        float step", "        step")),
  "rah": mk(["radius", "angleStep", "height"], None, c2ar, c3a.replace("        float height = params->param1;\n", "        height = params->param1;\n")),
  "ra_minus0": RA + [(Z, "                offset.z = 0.0f - step * i;")],
})
L1 = "        fn_8040B80C(&matrix, m_chara->m_rotation.z);\n        Vec3f offset(0.0f, 0.0f, 0.0f);\n        for (int i = 0; i < m_count; i++) {\n            if (m_elements[i].m_flags.Test(1)) {\n                offset.z = -step * i;"
REPL.update({
  "ra_back_late": RA + [(L1, "        fn_8040B80C(&matrix, m_chara->m_rotation.z);\n        Vec3f offset(0.0f, 0.0f, 0.0f);\n        float back = -step;\n        for (int i = 0; i < m_count; i++) {\n            if (m_elements[i].m_flags.Test(1)) {\n                offset.z = back * i;")],
  "ra_back_late2": RA + [(L1, "        fn_8040B80C(&matrix, m_chara->m_rotation.z);\n        float back = -step;\n        Vec3f offset(0.0f, 0.0f, 0.0f);\n        for (int i = 0; i < m_count; i++) {\n            if (m_elements[i].m_flags.Test(1)) {\n                offset.z = back * i;")],
  "ra_self_late": RA + [(L1, "        fn_8040B80C(&matrix, m_chara->m_rotation.z);\n        Vec3f offset(0.0f, 0.0f, 0.0f);\n        step = -step;\n        for (int i = 0; i < m_count; i++) {\n            if (m_elements[i].m_flags.Test(1)) {\n                offset.z = step * i;")],
  "ra_self_late2": RA + [(L1, "        fn_8040B80C(&matrix, m_chara->m_rotation.z);\n        step = -step;\n        Vec3f offset(0.0f, 0.0f, 0.0f);\n        for (int i = 0; i < m_count; i++) {\n            if (m_elements[i].m_flags.Test(1)) {\n                offset.z = step * i;")],
  "base_self_late": [(L1, "        fn_8040B80C(&matrix, m_chara->m_rotation.z);\n        Vec3f offset(0.0f, 0.0f, 0.0f);\n        step = -step;\n        for (int i = 0; i < m_count; i++) {\n            if (m_elements[i].m_flags.Test(1)) {\n                offset.z = step * i;")],
  "base_back_late": [(L1, "        fn_8040B80C(&matrix, m_chara->m_rotation.z);\n        Vec3f offset(0.0f, 0.0f, 0.0f);\n        float back = -step;\n        for (int i = 0; i < m_count; i++) {\n            if (m_elements[i].m_flags.Test(1)) {\n                offset.z = back * i;")],
})
