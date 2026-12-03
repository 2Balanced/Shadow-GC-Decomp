"""Wave 52 (G2): HitRim. The radius loaded into a variable the fnmsubs and the store back to p.z
read before (pz itself, or another reused float): the load then has anti edges from both in the
first pass, so the store no longer frees it and py's fnmsubs (frees 1) wins the cycle."""
SYM = "HitRim__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f"
SCORE = [SYM]
R2 = "    float r2 = m_cylinder.m_radius * m_cylinder.m_radius;"
REPL = {
    "base": [],
    "pz_reuse": [(R2, "    pz = m_cylinder.m_radius;\n    float r2 = pz * pz;")],
    "pz_reuse2": [(R2, "    float r2 = (pz = m_cylinder.m_radius) * pz;")],
    "pz_reuse3": [(R2, "    pz = m_cylinder.m_radius;\n    float r2 = pz;\n    r2 *= pz;")],
}
DEF = "bool RangeCylinder::HitRim("
LTOFF = "#pragma opt_lifetimes off\n" + DEF
REPL.update({
    "lt_base": [(DEF, LTOFF)],
    "lt_pz_reuse": [(DEF, LTOFF), (R2, "    pz = m_cylinder.m_radius;\n    float r2 = pz * pz;")],
    "lt_pz_reuse2": [(DEF, LTOFF), (R2, "    float r2 = (pz = m_cylinder.m_radius) * pz;")],
})
REUSE = [(DEF, LTOFF), (R2, "    pz = m_cylinder.m_radius;\n    float r2 = pz * pz;")]
INV = "    float inv = 1.0f / (k2 * k2);"
PYL = "    float py = p.y - k * pz;"
K2L = "    float k2 = k * k + 1.0f;"
REPL.update({
    "k4_a": REUSE + [(INV, "    float k4 = k2 * k2;\n    float inv = 1.0f / k4;")],
    "k4_b": REUSE + [(INV, "    float inv = k2 * k2;\n    inv = 1.0f / inv;")],
    "k4_c": REUSE + [(K2L, K2L + "\n    float k4;"), (INV, "    k4 = k2 * k2;\n    float inv = 1.0f / k4;")],
    "k4_d": REUSE + [(K2L, "    float k4;\n" + K2L), (INV, "    k4 = k2 * k2;\n    float inv = 1.0f / k4;")],
    "k4_e": REUSE + [("    float k = d.y / d.z;", "    float k4;\n    float k = d.y / d.z;"), (INV, "    k4 = k2 * k2;\n    float inv = 1.0f / k4;")],
    "k4_f": REUSE + [(PYL, PYL + "\n    float k4;"), (INV, "    k4 = k2 * k2;\n    float inv = 1.0f / k4;")],
})
LTP = "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + DEF
REUSEP = [(DEF, LTP), (R2, "    pz = m_cylinder.m_radius;\n    float r2 = pz * pz;")]
REPL.update({
    "p_base": REUSEP,
    "p_k4_a": REUSEP + [(INV, "    float k4 = k2 * k2;\n    float inv = 1.0f / k4;")],
    "p_k4_f": REUSEP + [(PYL, PYL + "\n    float k4;"), (INV, "    k4 = k2 * k2;\n    float inv = 1.0f / k4;")],
    "p_k4_g": REUSEP + [("    float roots[4];", "    float k4;\n    float roots[4];"), (INV, "    k4 = k2 * k2;\n    float inv = 1.0f / k4;")],
})
R4L = "    float r4 = 4.0f * r2;"
EL = "    float e = r2 + q - sphere->m_radius * sphere->m_radius;"
REPL.update({
    "r4_a": REUSE + [(INV, "    float r4 = k2 * k2;\n    float inv = 1.0f / r4;"), (R4L, "    r4 = 4.0f * r2;")],
    "r4_b": REUSE + [(K2L, K2L + "\n    float r4;"), (INV, "    r4 = k2 * k2;\n    float inv = 1.0f / r4;"), (R4L, "    r4 = 4.0f * r2;")],
    "r4_c": REUSE + [(INV, "    float inv;\n    float q;\n    float r2;\n    float e;\n    float r4 = k2 * k2;\n    inv = 1.0f / r4;"),
                     ("    float q = ", "    q = "), ("    float r2 = pz", "    r2 = pz"), ("    float e = ", "    e = "), (R4L, "    r4 = 4.0f * r2;")],
})
KL = "    float k = d.y / d.z;"
REPL.update({
    "g2_a": REUSE + [(KL, "    float inv;\n" + KL), (K2L, K2L + "\n    float r4;"),
                     (INV, "    r4 = k2 * k2;\n    inv = 1.0f / r4;"), (R4L, "    r4 = 4.0f * r2;")],
    "g2_b": REUSE + [(KL, "    float inv;\n" + KL), (INV, "    float r4 = k2 * k2;\n    inv = 1.0f / r4;"), (R4L, "    r4 = 4.0f * r2;")],
})
G2A = REUSE + [(KL, "    float inv;\n" + KL), (K2L, K2L + "\n    float r4;"),
               (INV, "    r4 = k2 * k2;\n    inv = 1.0f / r4;"), (R4L, "    r4 = 4.0f * r2;")]
EL2 = "    float e = r2 + q - s * s;"
REPL.update({
    "s_1": G2A + [(EL, "    float s = sphere->m_radius;\n" + EL2)],
    "s_2": G2A + [(KL, KL + "\n    float s;"), (EL, "    s = sphere->m_radius;\n" + EL2)],
    "s_3": G2A + [(PYL, PYL + "\n    float s;"), (EL, "    s = sphere->m_radius;\n" + EL2)],
    "s_4": G2A + [("    float roots[4];", "    float s;\n    float roots[4];"), (EL, "    s = sphere->m_radius;\n" + EL2)],
    "s_5": G2A + [(INV, "    r4 = k2 * k2;"), (EL, "    inv = sphere->m_radius;\n    float e = r2 + q - inv * inv;\n    inv = 1.0f / r4;")],
})
REPL.update({
    "s_5": G2A + [("    r4 = k2 * k2;\n    inv = 1.0f / r4;", "    r4 = k2 * k2;"), (EL, "    inv = sphere->m_radius;\n    float e = r2 + q - inv * inv;\n    inv = 1.0f / r4;")],
    "s_6": G2A + [("    r4 = k2 * k2;\n    inv = 1.0f / r4;", "    r4 = k2 * k2;"), (EL, "    float e = r2 + q - sphere->m_radius * sphere->m_radius;\n    inv = 1.0f / r4;")],
})
EL3 = "    float s2 = s * s;\n    float e = r2 + q - s2;"
EL4 = "    float e = r2 + q - (s * s);"
REPL.update({
    "s_7": G2A + [(KL, KL + "\n    float s;"), (EL, "    s = sphere->m_radius;\n" + EL3)],
    "s_8": G2A + [(PYL, PYL + "\n    float s;"), (EL, "    s = sphere->m_radius;\n" + EL3)],
    "s_9": G2A + [(EL, "    float s = sphere->m_radius;\n" + EL3)],
    "s_10": G2A + [(KL, KL + "\n    float s;"), (EL, "    s = sphere->m_radius;\n    s *= s;\n    float e = r2 + q - s;")],
    "s_11": G2A + [(PYL, PYL + "\n    float s;"), (EL, "    s = sphere->m_radius;\n    s *= s;\n    float e = r2 + q - s;")],
    "s_12": G2A + [(EL, "    float s = sphere->m_radius;\n    s *= s;\n    float e = r2 + q - s;")],
})
G2AP = [(DEF, "#pragma opt_propagation off\n" + DEF)] + G2A
REPL.update({
    "t_1": G2AP,
    "t_2": G2AP + [(KL, KL + "\n    float s;"), (EL, "    s = sphere->m_radius;\n" + EL3)],
    "t_3": G2AP + [(EL, "    float s = sphere->m_radius;\n" + EL3)],
    "t_4": G2A + [(EL, "    float e = sphere->m_radius;\n    float s2 = e * e;\n    e = r2 + q - s2;")],
    "t_5": G2A + [(EL, "    float e = sphere->m_radius;\n    e = r2 + q - e * e;")],
    "t_6": G2A + [(EL, "    float e = sphere->m_radius * sphere->m_radius;\n    e = r2 + q - e;")],
})
G2B = REUSE + [(KL, "    float inv;\n" + KL), (K2L, K2L + "\n    float r4;"),
               (INV, "    r4 = k2 * k2;"), (R4L, "    r4 = 4.0f * r2;")]
REPL.update({
    "u_1": G2B + [(EL, "    inv = sphere->m_radius;\n    float s2 = inv * inv;\n    float e = r2 + q - s2;\n    inv = 1.0f / r4;")],
    "u_2": G2B + [(EL, "    inv = sphere->m_radius * sphere->m_radius;\n    float e = r2 + q - inv;\n    inv = 1.0f / r4;")],
    "u_3": G2B + [(EL, "    inv = sphere->m_radius;\n    inv *= inv;\n    float e = r2 + q - inv;\n    inv = 1.0f / r4;")],
    "u_4": G2B + [("    float q = py", "    inv = 1.0f / r4;\n    float q = py"), (EL, "    float e = r2 + q - sphere->m_radius * sphere->m_radius;")],
})
U1 = G2B + [(EL, "    inv = sphere->m_radius;\n    float s2 = inv * inv;\n    float e = r2 + q - s2;\n    inv = 1.0f / r4;")]
BL = "    float b = 2.0f * k * py;"
PZL = "    float pz = p.z;"
REPL.update({
    "v_1": U1 + [(PZL, PZL + "\n    float b;"), (BL, "    b = 2.0f * k * py;")],
    "v_2": U1 + [(PZL, PZL + "\n    float py;"), (PYL, "    py = p.y - k * pz;")],
})
