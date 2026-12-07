"""Wave 54 (agent G4): fn_80024AC8: the plane test through Above()."""
SCORE = ["fn_80024AC8"]
OLD = """                if (plane->m_normal.x * (v[0]->x - plane->m_point.x) + plane->m_normal.y * (v[0]->y - plane->m_point.y) +
                            plane->m_normal.z * (v[0]->z - plane->m_point.z) <
                        0.0001f &&
                    plane->m_normal.x * (v[1]->x - plane->m_point.x) + plane->m_normal.y * (v[1]->y - plane->m_point.y) +
                            plane->m_normal.z * (v[1]->z - plane->m_point.z) <
                        0.0001f &&
                    plane->m_normal.x * (v[2]->x - plane->m_point.x) + plane->m_normal.y * (v[2]->y - plane->m_point.y) +
                            plane->m_normal.z * (v[2]->z - plane->m_point.z) <
                        0.0001f) {"""
REPL = {"cur": [],
 "above": [(OLD, """                if (Above(*v[0], plane->m_point, plane->m_normal) < 0.0001f &&
                    Above(*v[1], plane->m_point, plane->m_normal) < 0.0001f &&
                    Above(*v[2], plane->m_point, plane->m_normal) < 0.0001f) {""")],
 "locs": [(OLD, """                const Vec3f *pp = &plane->m_point;
                const Vec3f *pn = &plane->m_normal;
                if (pn->x * (v[0]->x - pp->x) + pn->y * (v[0]->y - pp->y) + pn->z * (v[0]->z - pp->z) < 0.0001f &&
                    pn->x * (v[1]->x - pp->x) + pn->y * (v[1]->y - pp->y) + pn->z * (v[1]->z - pp->z) < 0.0001f &&
                    pn->x * (v[2]->x - pp->x) + pn->y * (v[2]->y - pp->y) + pn->z * (v[2]->z - pp->z) < 0.0001f) {""")],
}
