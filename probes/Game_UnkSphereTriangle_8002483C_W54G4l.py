"""Wave 54 (agent G4): fn_80024AC8: the two edge cases as one inline function (its locals are
numbered above the CSE temporaries, which gives retail's volatile registers)."""
SCORE = ["fn_80024AC8"]
C1 = """            float fx = e1.x - e2.x;
            float fy = e1.y - e2.y;
            float fz = e1.z - e2.z;
            if (e2.x * fx + e2.y * fy + e2.z * fz > 0.0f) {
                float wx = dx - e2.x;
                float wy = dy - e2.y;
                float wz = dz - e2.z;
                if (e2.x * wx + e2.y * wy + e2.z * wz < 0.0f) {
                    region = 4;
                } else if (fx * wx + fy * wy + fz * wz > 0.0f) {
                    region = 8;
                } else {
                    region = 0x40;
                }
            } else {
                region = 0x40;
            }"""
C2 = """            float fx = e2.x - e1.x;
            float fy = e2.y - e1.y;
            float fz = e2.z - e1.z;
            if (e1.x * fx + e1.y * fy + e1.z * fz > 0.0f) {
                float wx = dx - e1.x;
                float wy = dy - e1.y;
                float wz = dz - e1.z;
                if (e1.x * wx + e1.y * wy + e1.z * wz < 0.0f) {
                    region = 2;
                } else if (fx * wx + fy * wy + fz * wz > 0.0f) {
                    region = 8;
                } else {
                    region = 0x20;
                }
            } else {
                region = 0x20;
            }"""
HELP1 = """/* Which part of the triangle near the edge from the corner p to the corner q (p and q relative
 * to the first corner) the point d is nearest: the corner p, the edge between the far corners
 * (8), or the edge itself (meaning inferred). */
inline int EdgeRegion(const Vec3f &p, const Vec3f &q, float dx, float dy, float dz, int corner, int edge) {
    float fx = q.x - p.x;
    float fy = q.y - p.y;
    float fz = q.z - p.z;
    if (p.x * fx + p.y * fy + p.z * fz > 0.0f) {
        float wx = dx - p.x;
        float wy = dy - p.y;
        float wz = dz - p.z;
        if (p.x * wx + p.y * wy + p.z * wz < 0.0f) {
            return corner;
        }
        if (fx * wx + fy * wy + fz * wz > 0.0f) {
            return 8;
        }
    }
    return edge;
}

/* ---- The tests ---- */"""
HELP2 = HELP1.replace("""        if (p.x * wx + p.y * wy + p.z * wz < 0.0f) {
            return corner;
        }
        if (fx * wx + fy * wy + fz * wz > 0.0f) {
            return 8;
        }
    }
    return edge;""", """        if (p.x * wx + p.y * wy + p.z * wz < 0.0f) {
            return corner;
        } else if (fx * wx + fy * wy + fz * wz > 0.0f) {
            return 8;
        } else {
            return edge;
        }
    } else {
        return edge;
    }""")
HELP3 = HELP1.replace("""    if (p.x * fx + p.y * fy + p.z * fz > 0.0f) {
        float wx = dx - p.x;
        float wy = dy - p.y;
        float wz = dz - p.z;
        if (p.x * wx + p.y * wy + p.z * wz < 0.0f) {
            return corner;
        }
        if (fx * wx + fy * wy + fz * wz > 0.0f) {
            return 8;
        }
    }
    return edge;""", """    int region;
    if (p.x * fx + p.y * fy + p.z * fz > 0.0f) {
        float wx = dx - p.x;
        float wy = dy - p.y;
        float wz = dz - p.z;
        if (p.x * wx + p.y * wy + p.z * wz < 0.0f) {
            region = corner;
        } else if (fx * wx + fy * wy + fz * wz > 0.0f) {
            region = 8;
        } else {
            region = edge;
        }
    } else {
        region = edge;
    }
    return region;""")
T = "/* ---- The tests ---- */"
U = [(C1, "            region = EdgeRegion(e2, e1, dx, dy, dz, 4, 0x40);"), (C2, "            region = EdgeRegion(e1, e2, dx, dy, dz, 2, 0x20);")]
REPL = {"cur": [], "h1": [(T, HELP1)] + U, "h2": [(T, HELP2)] + U, "h3": [(T, HELP3)] + U}
def wfirst(h):
    h = h.replace("""        float wx = dx - p.x;
        float wy = dy - p.y;
        float wz = dz - p.z;
""", """        wx = dx - p.x;
        wy = dy - p.y;
        wz = dz - p.z;
""")
    return h.replace("""    float fx = q.x - p.x;""", """    float wx;
    float wy;
    float wz;
    float fx = q.x - p.x;""")
H4 = wfirst(HELP3)
H5 = wfirst(HELP2)
REPL["h4"] = [(T, H4)] + U
REPL["h5"] = [(T, H5)] + U
H6 = H5.replace("    float wx;\n    float wy;\n    float wz;\n", "    float wz;\n    float wy;\n    float wx;\n")
H7 = H4.replace("    float wx;\n    float wy;\n    float wz;\n", "    float wz;\n    float wy;\n    float wx;\n")
REPL["h6"] = [(T, H6)] + U
REPL["h7"] = [(T, H7)] + U
