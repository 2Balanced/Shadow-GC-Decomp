"""Wave 44: RangeCylinder.cpp's fn_800315C4 after the named product: retail loads the two half
heights and radii between the stores of the last column (loads above stack stores), copies ha
before negating it at the first cap, and keeps d0 in f26."""
S4 = "        float ha = a->m_cylinder.m_halfHeight;\n        float ra = a->m_cylinder.m_radius;\n        float hb = b->m_capsule.m_halfHeight;\n        float rb = b->m_capsule.m_radius;\n"
C2 = "        Vec3f c2(rotation.m.values[0][2], rotation.m.values[1][2], rotation.m.values[2][2]);\n"
ALTS = {
    "sizes": (S4, [
        "        float ha = static_cast<const RangeCylinder *>(a)->m_cylinder.m_halfHeight;\n        float ra = static_cast<const RangeCylinder *>(a)->m_cylinder.m_radius;\n        float hb = static_cast<const RangeCapsule *>(b)->m_capsule.m_halfHeight;\n        float rb = static_cast<const RangeCapsule *>(b)->m_capsule.m_radius;\n",
        "        const RangeCylinder *ca = a;\n        const RangeCapsule *cb = b;\n        float ha = ca->m_cylinder.m_halfHeight;\n        float ra = ca->m_cylinder.m_radius;\n        float hb = cb->m_capsule.m_halfHeight;\n        float rb = cb->m_capsule.m_radius;\n",
        "        const float ha = a->m_cylinder.m_halfHeight;\n        const float ra = a->m_cylinder.m_radius;\n        const float hb = b->m_capsule.m_halfHeight;\n        const float rb = b->m_capsule.m_radius;\n",
    ]),
    "c2": (C2 + S4, [S4 + C2,
        "        float ha = a->m_cylinder.m_halfHeight;\n" + C2 + S4.replace("        float ha = a->m_cylinder.m_halfHeight;\n", ""),
    ]),
    "neg": ("        Fn8040CopyVector3 cap(fn_8040CDA8(reinterpret_cast<const Vec3f *>(&a->m_axis), dot > 0.0f ? ha : -ha));\n", [
        "        float h = ha;\n        Fn8040CopyVector3 cap(fn_8040CDA8(reinterpret_cast<const Vec3f *>(&a->m_axis), dot > 0.0f ? ha : -h));\n",
        "        float h;\n        if (dot > 0.0f) {\n            h = ha;\n        } else {\n            h = -ha;\n        }\n        Fn8040CopyVector3 cap(fn_8040CDA8(reinterpret_cast<const Vec3f *>(&a->m_axis), h));\n",
        "        float h = dot > 0.0f ? ha : -ha;\n        Fn8040CopyVector3 cap(fn_8040CDA8(reinterpret_cast<const Vec3f *>(&a->m_axis), h));\n",
        "        Fn8040CopyVector3 cap(fn_8040CDA8(reinterpret_cast<const Vec3f *>(&a->m_axis), dot > 0.0f ? ha : ha * -1.0f));\n",
    ]),
}
ALTS_MODE = "greedy"
