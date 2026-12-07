"""Wave 56 (agent G1): fn_800221A8. The colouring replay wants the corners' saved contact (px/py/pz)
numbered above the function's own locals (wave 47) and mx/my/mz coloured ahead of 0.001f + radius:
the saved contact as a struct (its fields are optimizer temporaries, between the declared locals
and the inline locals).
Each table is written against the source as it stood before the table's best variant was applied
(the last table's is the source's state after wave 56)."""
SCORE = ["fn_800221A8"]
DECL = "            float px;\n            float py;\n            float pz;\n"
SAVE = "                    px = point->x;\n                    py = point->y;\n                    pz = point->z;\n"
def uses(k, typ, nm="sv"):
    r = []
    for i in range(3):
        r.append((DECL, "            %s %s;\n" % (typ, nm)))
        r.append((SAVE, "                    %s.x = point->x;\n                    %s.y = point->y;\n                    %s.z = point->z;\n" % (nm, nm, nm)))
    for c in ("0", "2", "1"):
        for a in "xyz":
            r.append(("point->%s = p%s + v[%s]->%s;" % (a, a, c, a), "point->%s = %s.%s + v[%s]->%s;" % (a, nm, a, c, a)))
    return r
REPL = {"cur": []}
REPL["vec"] = uses(0, "Vec3f")
REPL["rw"] = uses(0, "RwV3d")

# mx/my/mz as a struct too (colsim: they must be coloured ahead of 0.001f + radius and the corners)
MD = "    float mx;\n    float my;\n    float mz;\n"
MS = "        mx = move->x * scale;\n        my = move->y * scale;\n        mz = move->z * scale;\n"
MQ = "        q2.x = d.x + mx + (o.x - ox);\n        q2.y = d.y + my + (o.y - oy);\n        q2.z = d.z + mz + (o.z - oz);\n"
MM = "                move->x = mx;\n                move->y = my;\n                move->z = mz;\n"
def mstruct(typ, where):
    r = [(MS, MS.replace("mx", "m.x").replace("my", "m.y").replace("mz", "m.z")),
         (MQ, MQ.replace("mx", "m.x").replace("my", "m.y").replace("mz", "m.z")),
         (MM, MM.replace("mx", "m.x").replace("my", "m.y").replace("mz", "m.z"))]
    if where == "top":
        r.append((MD, "    %s m;\n" % typ))
    elif where == "first":
        r += [(MD, ""), ("    Vec3f d;\n    Vec3f e1;\n", "    %s m;\n    Vec3f d;\n    Vec3f e1;\n" % typ)]
    elif where == "else":
        r += [(MD, ""), ("        float f = (a - radius) / a;\n", "        %s m;\n        float f = (a - radius) / a;\n" % typ)]
    elif where == "late":
        r += [(MD, ""), (MS, "        %s m;\n" % typ + MS)]
    return r
for typ in ("RwV3d", "Vec3f"):
    for where in ("top", "first", "else", "late"):
        REPL["rw_m%s_%s" % (typ[0], where)] = REPL["rw"] + mstruct(typ, where)
        REPL["m%s_%s" % (typ[0], where)] = mstruct(typ, where)

# applied in the source from here (corners' saved contact a Vec3f, m an RwV3d: 155 rows); block
# lo/hi: hi coloured first in retail's second block (hi declared ahead of lo)
REPL = {"cur": []}
def lohi(axes, mode):
    r = []
    for ax in axes:
        LO = "        float lo = center->%s - (0.001f + radius);\n" % ax
        HI = "        float hi = center->%s + (0.001f + radius);\n" % ax
        if mode == "decl":
            r.append((LO + HI, "        float hi;\n" + LO + "        hi = center->%s + (0.001f + radius);\n" % ax))
        elif mode == "swap":
            r.append((LO + HI, HI + LO))
    return r
for axes in ("x", "xyz"):
    for mode in ("decl", "swap"):
        REPL["lohi_%s_%s" % (axes, mode)] = lohi(axes, mode)

# the planes' tests: retail colours the normal's three loads ahead of the point's
LH = lohi("xyz", "decl")
PL = []
for i in range(3):
    PL.append(("plane->m_normal.x * (v[%d]->x - plane->m_point.x) + plane->m_normal.y * (v[%d]->y - plane->m_point.y) +\n"
               "                        plane->m_normal.z * (v[%d]->z - plane->m_point.z) <\n"
               "                    0.0001f" % (i, i, i)))
def planes(fmt):
    return [(PL[i], fmt % {"i": i}) for i in range(3)]
REPL = {"lh": LH}
REPL["lh_above"] = LH + planes("Above(*v[%(i)d], plane->m_point, plane->m_normal) < 0.0001f")
REPL["lh_rev"] = LH + planes("(v[%(i)d]->x - plane->m_point.x) * plane->m_normal.x + (v[%(i)d]->y - plane->m_point.y) * plane->m_normal.y +\n"
                             "                        (v[%(i)d]->z - plane->m_point.z) * plane->m_normal.z <\n                    0.0001f")
REPL["lh_nloc"] = LH + planes("Above(*v[%(i)d], plane->m_point, plane->m_normal) < 0.0001f") + [
    ("            PlaneNode *plane = it.m_node;\n", "            PlaneNode *plane = it.m_node;\n            const Vec3f &pn = plane->m_normal;\n")]

# applied: lh_above (141 rows). The planes' loads: retail gives the normal's three loads f0-f2 and
# the point's f3-f5 (ours interleaves them pair by pair)
AB = "Above(*v[%d], plane->m_point, plane->m_normal) < 0.0001f"
ANCH = "/* The squared length of a move, summed without fusing. */\n"
def pfun(body, call="PlaneAbove(plane, *v[%d]) < 0.0001f", sig="inline float PlaneAbove(const PlaneNode *pl, const Vec3f &v) {\n"):
    r = [(ANCH, sig + body + "}\n\n" + ANCH)]
    for i in range(3):
        r.append((AB % i, call % i))
    return r
REPL = {"cur": []}
REPL["pm_n"] = pfun("    return pl->m_normal.x * (v.x - pl->m_point.x) + pl->m_normal.y * (v.y - pl->m_point.y) + pl->m_normal.z * (v.z - pl->m_point.z);\n")
REPL["pm_v"] = pfun("    return (v.x - pl->m_point.x) * pl->m_normal.x + (v.y - pl->m_point.y) * pl->m_normal.y + (v.z - pl->m_point.z) * pl->m_normal.z;\n")
REPL["pm_loc"] = pfun("    float dx = v.x - pl->m_point.x;\n    float dy = v.y - pl->m_point.y;\n    float dz = v.z - pl->m_point.z;\n    return pl->m_normal.x * dx + pl->m_normal.y * dy + pl->m_normal.z * dz;\n")
REPL["ab_loc"] = pfun("    float dx = v.x - p.x;\n    float dy = v.y - p.y;\n    float dz = v.z - p.z;\n    return n.x * dx + n.y * dy + n.z * dz;\n",
                      "Above2(*v[%d], plane->m_point, plane->m_normal) < 0.0001f", "inline float Above2(const Vec3f &v, const Vec3f &p, const Vec3f &n) {\n")
REPL["ab_nfirst"] = pfun("    return n.x * (v.x - p.x) + n.y * (v.y - p.y) + n.z * (v.z - p.z);\n",
                      "Above2(plane->m_normal, *v[%d], plane->m_point) < 0.0001f", "inline float Above2(const Vec3f &n, const Vec3f &v, const Vec3f &p) {\n")
REPL["ab_pfirst"] = pfun("    return n.x * (v.x - p.x) + n.y * (v.y - p.y) + n.z * (v.z - p.z);\n",
                      "Above2(plane->m_point, plane->m_normal, *v[%d]) < 0.0001f", "inline float Above2(const Vec3f &p, const Vec3f &n, const Vec3f &v) {\n")
REPL["ab_ptr"] = pfun("    return n->x * (v->x - p->x) + n->y * (v->y - p->y) + n->z * (v->z - p->z);\n",
                      "Above2(v[%d], &plane->m_point, &plane->m_normal) < 0.0001f", "inline float Above2(const Vec3f *v, const Vec3f *p, const Vec3f *n) {\n")
REPL["ab_val"] = pfun("    return n.x * (v.x - p.x) + n.y * (v.y - p.y) + n.z * (v.z - p.z);\n",
                      "Above2(*v[%d], plane->m_point, plane->m_normal) < 0.0001f", "inline float Above2(Vec3f v, Vec3f p, Vec3f n) {\n")
REPL["ab_neg"] = pfun("    return -(n.x * (p.x - v.x) + n.y * (p.y - v.y) + n.z * (p.z - v.z));\n",
                      "Above2(*v[%d], plane->m_point, plane->m_normal) < 0.0001f", "inline float Above2(const Vec3f &v, const Vec3f &p, const Vec3f &n) {\n")

# colsim: the six loads come right only with the normal's numbered above the point's, in the order
# n.y > n.x > n.z > p.y > p.x > p.z (high to low)
COND = ("            if (Above(*v[0], plane->m_point, plane->m_normal) < 0.0001f &&\n"
        "                Above(*v[1], plane->m_point, plane->m_normal) < 0.0001f &&\n"
        "                Above(*v[2], plane->m_point, plane->m_normal) < 0.0001f) {\n"
        "                return false;\n"
        "            }\n")
REPL = {"cur": []}
REPL["nested"] = [(COND, "            if (Above(*v[0], plane->m_point, plane->m_normal) < 0.0001f) {\n"
                         "                if (Above(*v[1], plane->m_point, plane->m_normal) < 0.0001f) {\n"
                         "                    if (Above(*v[2], plane->m_point, plane->m_normal) < 0.0001f) {\n"
                         "                        return false;\n                    }\n                }\n            }\n")]
REPL["dtemp"] = pfun("    Vec3f d;\n    d.x = v.x - p.x;\n    d.y = v.y - p.y;\n    d.z = v.z - p.z;\n    return n.x * d.x + n.y * d.y + n.z * d.z;\n",
                     "Above2(*v[%d], plane->m_point, plane->m_normal) < 0.0001f", "inline float Above2(const Vec3f &v, const Vec3f &p, const Vec3f &n) {\n")
REPL["nloads"] = [(COND, "            const Vec3f &pp = plane->m_point;\n            float ny = plane->m_normal.y;\n            float nx = plane->m_normal.x;\n            float nz = plane->m_normal.z;\n"
                         "            if (nx * (v[0]->x - pp.x) + ny * (v[0]->y - pp.y) + nz * (v[0]->z - pp.z) < 0.0001f &&\n"
                         "                nx * (v[1]->x - pp.x) + ny * (v[1]->y - pp.y) + nz * (v[1]->z - pp.z) < 0.0001f &&\n"
                         "                nx * (v[2]->x - pp.x) + ny * (v[2]->y - pp.y) + nz * (v[2]->z - pp.z) < 0.0001f) {\n"
                         "                return false;\n            }\n")]
REPL["loop"] = [(COND, "            int i;\n            for (i = 0; i < 3; i++) {\n                if (Above(*v[i], plane->m_point, plane->m_normal) >= 0.0001f) {\n                    break;\n                }\n            }\n"
                       "            if (i == 3) {\n                return false;\n            }\n")]
REPL = {"cur": []}
def ploads(order, nref=True):
    decl = "".join("            float p%s = plane->m_point.%s;\n" % (a, a) for a in order)
    nn = "            const Vec3f &pn = plane->m_normal;\n" if nref else ""
    N = "pn." if nref else "plane->m_normal."
    body = "".join(("            if (" if i == 0 else "                ") +
                   "%sx * (v[%d]->x - px) + %sy * (v[%d]->y - py) + %sz * (v[%d]->z - pz) < 0.0001f" % (N, i, N, i, N, i) +
                   (" &&\n" if i < 2 else ") {\n") for i in range(3))
    return [(COND, decl + nn + body + "                return false;\n            }\n")]
for order in ("yxz", "xyz", "zxy"):
    REPL["pl_" + order] = ploads(order)
    REPL["pl_" + order + "_nf"] = ploads(order, False)

# applied: pl_yxz_nf (125 rows). The planes loop's int registers: retail gives v[0] r3, the plane r4
PLD = "            PlaneNode *plane = it.m_node;\n"
REPL = {"cur": []}
REPL["noplane"] = [(PLD, ""), ("            float py = plane->m_point.y;\n            float px = plane->m_point.x;\n            float pz = plane->m_point.z;\n",
                    "            float py = it.m_node->m_point.y;\n            float px = it.m_node->m_point.x;\n            float pz = it.m_node->m_point.z;\n")] + \
                   [("plane->m_normal.", "it.m_node->m_normal.")] * 9
REPL["v0loc"] = [(PLD, PLD + "            const Vec3f *v0 = v[0];\n"), ("plane->m_normal.x * (v[0]->x - px) + plane->m_normal.y * (v[0]->y - py) + plane->m_normal.z * (v[0]->z - pz)",
                  "plane->m_normal.x * (v0->x - px) + plane->m_normal.y * (v0->y - py) + plane->m_normal.z * (v0->z - pz)")]
REPL["plane_after"] = [(PLD, ""), ("            float pz = plane->m_point.z;\n", "            float pz = plane->m_point.z;\n")]
REPL["pts_first"] = [(PLD + "            float py = plane->m_point.y;\n            float px = plane->m_point.x;\n            float pz = plane->m_point.z;\n",
                      "            float py = it.m_node->m_point.y;\n            float px = it.m_node->m_point.x;\n            float pz = it.m_node->m_point.z;\n" + PLD)]
del REPL["plane_after"]
