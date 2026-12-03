"""Wave 50 (L6): HitRim's store back to p.z has height 31 from the later load of m_cylinder.m_radius
(may alias), so it beats py's fnmsubs (30) in the first scheduling pass; move that load above it."""
SYM = "HitRim__Q412SonicteamUSA6System5Range13RangeCylinderFPC18UnkSphere_8004E6CCP5Vec3fPC5Vec3fPC5Vec3fP24UnkColliContact_8001FF00f"
SCORE = [SYM]
BASE = """    p.z = pz;
    float inv = 1.0f / (k2 * k2);
    float q = py * py + p.x * p.x;
    float r2 = m_cylinder.m_radius * m_cylinder.m_radius;
"""
REPL = {
    "r2first": [(BASE, """    float r2 = m_cylinder.m_radius * m_cylinder.m_radius;
    p.z = pz;
    float inv = 1.0f / (k2 * k2);
    float q = py * py + p.x * p.x;
""")],
    "r2_q_first": [(BASE, """    float q = py * py + p.x * p.x;
    float r2 = m_cylinder.m_radius * m_cylinder.m_radius;
    p.z = pz;
    float inv = 1.0f / (k2 * k2);
""")],
    "r2_inv_first": [(BASE, """    float inv = 1.0f / (k2 * k2);
    float q = py * py + p.x * p.x;
    float r2 = m_cylinder.m_radius * m_cylinder.m_radius;
    p.z = pz;
""")],
    "radius_local": [(BASE, """    float radius = m_cylinder.m_radius;
    p.z = pz;
    float inv = 1.0f / (k2 * k2);
    float q = py * py + p.x * p.x;
    float r2 = radius * radius;
""")],
    "radius_top": [("    float k = d.y / d.z;\n", "    float radius = m_cylinder.m_radius;\n    float k = d.y / d.z;\n"),
                   ("    float r2 = m_cylinder.m_radius * m_cylinder.m_radius;\n", "    float r2 = radius * radius;\n")],
}
R2 = "    float r2 = m_cylinder.m_radius * m_cylinder.m_radius;\n"
REPL.update({
    "r2_constcast": [(R2, "    float r2 = static_cast<const RangeCylinder *>(this)->m_cylinder.m_radius *\n               static_cast<const RangeCylinder *>(this)->m_cylinder.m_radius;\n")],
    "r2_constself": [(R2, "    const RangeCylinder *self = this;\n    float r2 = self->m_cylinder.m_radius * self->m_cylinder.m_radius;\n")],
    "r2_constself_top": [("    float angleA;\n", "    const RangeCylinder *self = this;\n    float angleA;\n"),
                         (R2, "    float r2 = self->m_cylinder.m_radius * self->m_cylinder.m_radius;\n")],
    "r2_cref": [(R2, "    const float &radius = m_cylinder.m_radius;\n    float r2 = radius * radius;\n")],
})
HDRANCH = "bool RangeCylinder::HitRim("
HELP = "static inline float RadiusOf(const UnkCylinder_80034854 &c) {\n    return c.m_radius;\n}\n\nstatic inline float RadiusSqOf(const UnkCylinder_80034854 &c) {\n    return c.m_radius * c.m_radius;\n}\n\nstatic inline float RadiusP(const RangeCylinder *c) {\n    return c->m_cylinder.m_radius;\n}\n\n"
REPL.update({
    "h_radiusof": [(HDRANCH, HELP + HDRANCH), (R2, "    float r2 = RadiusOf(m_cylinder) * RadiusOf(m_cylinder);\n")],
    "h_radiusof1": [(HDRANCH, HELP + HDRANCH), (R2, "    float radius = RadiusOf(m_cylinder);\n    float r2 = radius * radius;\n")],
    "h_radiussq": [(HDRANCH, HELP + HDRANCH), (R2, "    float r2 = RadiusSqOf(m_cylinder);\n")],
    "h_radiusp": [(HDRANCH, HELP + HDRANCH), (R2, "    float r2 = RadiusP(this) * RadiusP(this);\n")],
    "self_noprop": [(HDRANCH, "#pragma opt_propagation off\n" + HDRANCH), ("bool RangeCylinder::HitTop(", "#pragma opt_propagation reset\nbool RangeCylinder::HitTop("),
                    (R2, "    const RangeCylinder *self = this;\n    float r2 = self->m_cylinder.m_radius * self->m_cylinder.m_radius;\n")],
    "cylref": [(R2, "    const UnkCylinder_80034854 &cyl = m_cylinder;\n    float r2 = cyl.m_radius * cyl.m_radius;\n")],
})
# mechanism tests only (not semantic)
REPL.update({
    "mt_sphere": [(R2, "    float r2 = sphere->m_radius * sphere->m_radius;\n")],
    "mt_sphere60": [(R2, "    float r2 = reinterpret_cast<const float *>(sphere)[15] * reinterpret_cast<const float *>(sphere)[15];\n")],
    "mt_sphere60nc": [(R2, "    float r2 = reinterpret_cast<float *>(const_cast<UnkSphere_8004E6CC *>(sphere))[15] * reinterpret_cast<float *>(const_cast<UnkSphere_8004E6CC *>(sphere))[15];\n")],
    "mt_start": [(R2, "    float r2 = start->x * start->x;\n")],
})
REPL.update({
    "mt_move": [(R2, "    float r2 = move->x * move->x;\n")],
    "mt_result": [(R2, "    float r2 = reinterpret_cast<float *>(result)[3] * reinterpret_cast<float *>(result)[3];\n")],
})
END = "bool RangeCylinder::HitTop("
def pragma(on, off):
    return [(HDRANCH, on + HDRANCH), (END, off + END)]
REPL.update({
    "pa_on": pragma("#pragma opt_pointer_analysis on\n", "#pragma opt_pointer_analysis reset\n"),
})
HDR = {
    "mt_startnc": {"Game/RangeCylinder.h": [("bool HitRim(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start,", "bool HitRim(const UnkSphere_8004E6CC *sphere, Vec3f *move, Vec3f *start,")]},
    "mt_constfn": {"Game/RangeCylinder.h": [("bool HitRim(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *direction,\n", "bool HitRim(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start, const Vec3f *direction,\n")]},
}
REPL.update({
    "mt_startnc": [("bool RangeCylinder::HitRim(const UnkSphere_8004E6CC *sphere, Vec3f *move, const Vec3f *start,", "bool RangeCylinder::HitRim(const UnkSphere_8004E6CC *sphere, Vec3f *move, Vec3f *start,"),
                   (R2, "    float r2 = start->x * start->x;\n"),
                   ("            return HitRim(sphere, move, start, direction, result, m_cylinder.m_halfHeight);", "            return HitRim(sphere, move, const_cast<Vec3f *>(start), direction, result, m_cylinder.m_halfHeight);"),
                   ("            return HitRim(sphere, move, start, direction, result, -m_cylinder.m_halfHeight);", "            return HitRim(sphere, move, const_cast<Vec3f *>(start), direction, result, -m_cylinder.m_halfHeight);")],
})
# py's height: an inline whose parameter stays a copy (FMR deleted later) lifts fnmsubs above the store
Q = "    float q = py * py + p.x * p.x;\n"
INL = ("static inline float SumSq(float y, float x) {\n    return y * y + x * x;\n}\n\n"
       "static inline float SumSqW(float y, float x) {\n    x *= x;\n    return y * y + x;\n}\n\n"
       "static inline float SumSqY(float y, float x) {\n    y *= y;\n    return y + x * x;\n}\n\n"
       "static inline float SqPlus(float y, float xx) {\n    return y * y + xx;\n}\n\n")
REPL.update({
    "q_sumsq": [(HDRANCH, INL + HDRANCH), (Q, "    float q = SumSq(py, p.x);\n")],
    "q_sumsqw": [(HDRANCH, INL + HDRANCH), (Q, "    float q = SumSqW(py, p.x);\n")],
    "q_sqplus": [(HDRANCH, INL + HDRANCH), (Q, "    float q = SqPlus(py, p.x * p.x);\n")],
})
HDR["constfn"] = {"Game/RangeCylinder.h": [("                UnkColliContact_8001FF00 *result, float height);", "                UnkColliContact_8001FF00 *result, float height) const;")]}
REPL["constfn"] = [("                           UnkColliContact_8001FF00 *result, float height) {", "                           UnkColliContact_8001FF00 *result, float height) const {")]
# a copy of pz in front of the store (FMR deleted after allocation) makes the store ready 3 cycles later
SETS = ("static inline void SetZw(Fn8040CopyVector3 *v, float z) {\n    v->z = z;\n    z = 0.0f;\n}\n\n"
        "static inline void SetZr(Fn8040CopyVector3 &v, float z) {\n    v.z = z;\n    z = 0.0f;\n}\n\n"
        "static inline float Lowered(float z, float h) {\n    z -= h;\n    return z;\n}\n\n"
        "static inline void SetZp(Fn8040CopyVector3 *v, float z) {\n    v->z = z;\n}\n\n")
PZ = "    p.z = pz;\n"
REPL.update({
    "setzw": [(HDRANCH, SETS + HDRANCH), (PZ, "    SetZw(&p, pz);\n")],
    "setzr": [(HDRANCH, SETS + HDRANCH), (PZ, "    SetZr(p, pz);\n")],
    "setzp": [(HDRANCH, SETS + HDRANCH), (PZ, "    SetZp(&p, pz);\n")],
    "lowered": [(HDRANCH, SETS + HDRANCH), ("    float pz = p.z;\n    pz -= height;\n", "    float pz = Lowered(p.z, height);\n")],
})
REPL.update({
    "sched_once": pragma("#pragma scheduling once\n", "#pragma scheduling reset\n"),
    "sched_off": pragma("#pragma scheduling off\n", "#pragma scheduling reset\n"),
    "sched_once_r2first": pragma("#pragma scheduling once\n", "#pragma scheduling reset\n") + REPL["r2first"],
})
PO = pragma("#pragma opt_propagation off\n", "#pragma opt_propagation reset\n")
DA = pragma("#pragma opt_dead_assignments off\n", "#pragma opt_dead_assignments reset\n")
REPL.update({
    "po": PO,
    "da": DA,
})
CP1 = [(PZ, "    float z = pz;\n    p.z = z;\n")]
CP2 = [("    float pz = p.z;\n    pz -= height;\n", "    float z = p.z;\n    float pz = z - height;\n    z = pz;\n"), (PZ, "    p.z = z;\n")]
REPL.update({
    "po_cp1": PO + CP1, "da_cp1": DA + CP1, "po_cp2": PO + CP2, "da_cp2": DA + CP2,
})
