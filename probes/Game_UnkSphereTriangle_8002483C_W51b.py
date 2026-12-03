"""Wave 51 (agent M6): fn_80024AC8 - the plane node's point and normal as one sub-object (retail
forms &normal as &point + 12)."""
SCORE = ["fn_80024AC8"]
CALL = "fn_8002483C(v[0], &normal, &plane->m_point, &plane->m_normal)"
ST = "    /* 0x08 */ Vec3f m_point;\n    /* 0x14 */ Vec3f m_normal;\n};"
NEW = "    /* 0x08 */ UnkPlane_80023AA0 m_plane;\n};"
PRE = "struct UnkPlane_80023AA0 {\n    Vec3f m_point;\n    Vec3f m_normal;\n};\n\n/* A plane touched before"
REPL = {"cur": [],
  "plus1": [(CALL, "fn_8002483C(v[0], &normal, &plane->m_point, &plane->m_point + 1)")],
  "sub_local": [(ST, NEW), ("/* A plane touched before", PRE),
                ("PlaneNode *plane = it.m_node;", "UnkPlane_80023AA0 *plane = &it.m_node->m_plane;")],
  "sub_node": [(ST, NEW), ("/* A plane touched before", PRE),
               ("PlaneNode *plane = it.m_node;", "PlaneNode *node = it.m_node;")]
              + [("plane->m_" + f, "node->m_plane.m_" + f) for f in ("point", "normal")],
}
REPL["sub_node"] = [(ST, NEW), ("/* A plane touched before", PRE)] + [("plane->m_point", "plane->m_plane.m_point")] * 10 + [("plane->m_normal", "plane->m_plane.m_normal")] * 10
REPL["plus1_d"] = REPL["plus1"]
SRC = open("src/Game/UnkSphereTriangle_8002483C.cpp").read().replace("\r\n", "\n")
import re as _re
def sq_all(src, decl, use):
    src = src.replace("    float radiusSq = radius * radius;\n", decl, 1)
    return src
A0 = "    float radiusSq = radius * radius;\n"
REPL["rmul"] = [(A0, "    radius *= radius;\n")] + [("0.001f + radiusSq", "0.001f + radius")] * 7
HB = "/* ---- The tests ---- */"
HELP = "inline bool Beyond(float d, float r) {\n    return 0.001f + r < d;\n}\n\n" + HB
def helper(srcname):
    out = [(HB, HELP)]
    for m in _re.finditer(r"if \(0\.001f \+ radiusSq < ([^{]*)\) \{", SRC):
        out.append((m.group(0), "if (Beyond(%s, %s)) {" % (m.group(1), srcname)))
    return out
REPL["rmul_help"] = [(A0, "    radius *= radius;\n")] + helper("radius")
REPL["sq_help"] = helper("radiusSq")
def helper2(srcname, segtmp):
    out = [(HB, HELP)]
    for m in _re.finditer(r"( *)if \(0\.001f \+ radiusSq < ([^{]*)\) \{", SRC):
        ind, expr = m.group(1), m.group(2)
        if "SegmentDistanceSq" in expr and segtmp:
            out.append((m.group(0), "%sfloat seg = %s;\n%sif (Beyond(seg, %s)) {" % (ind, expr, ind, srcname)))
        else:
            out.append((m.group(0), "%sif (Beyond(%s, %s)) {" % (ind, expr, srcname)))
    return out
REPL["rmul_help2"] = [(A0, "    radius *= radius;\n")] + helper2("radius", True)
REPL["sq_help2"] = helper2("radiusSq", True)
F2 = 'extern "C" bool fn_80024AC8('
E2 = "/* The plane test's vectors"
for nm, base in (("cur", []), ("rmul", REPL["rmul"])):
    for p in ("opt_common_subs off", "opt_propagation off", "opt_lifetimes off", "opt_dead_assignments off", "opt_loop_invariants off"):
        REPL[nm + "_" + p.split()[0]] = base + [(F2, "#pragma %s\n" % p + F2), ("\n}\n\n/* ", "\n}\n#pragma %s reset\n\n/* " % p.split()[0])]
FIRST = "    if (0.001f + radiusSq < projection) {"
REPL["first_swap"] = REPL["rmul"] [:1] + [(FIRST, "    if (radius + 0.001f < projection) {")] + [("0.001f + radiusSq", "0.001f + radius")] * 6
REPL["rest_swap"] = REPL["rmul"][:1] + [(FIRST, "    if (0.001f + radius < projection) {")] + [("0.001f + radiusSq", "radius + 0.001f")] * 6
REPL["first_swap_sq"] = [(FIRST, "    if (radiusSq + 0.001f < projection) {")]
REPL["first_tmp"] = REPL["rmul"][:1] + [(FIRST, "    float limit = 0.001f + radius;\n    if (limit < projection) {")] + [("0.001f + radiusSq", "0.001f + radius")] * 6
REPL["cur"]=[]
HELPP = "inline bool OnPlane(const Vec3f *point, const Vec3f *normal, const UnkPlane_80023AA0 *plane) {\n    return fn_8002483C(point, normal, &plane->m_point, &plane->m_normal);\n}\n\n" + HB
REPL["sub_inl"] = [(ST, NEW), ("/* A plane touched before", PRE), (HB, HELPP)] + [("plane->m_point", "plane->m_plane.m_point")] * 9 + [("plane->m_normal", "plane->m_plane.m_normal")] * 9 + [(CALL, "OnPlane(v[0], &normal, &plane->m_plane)")]
HELPV = "inline bool OnPlaneV(const Vec3f *point, const Vec3f *normal, const Vec3f *plane) {\n    return fn_8002483C(point, normal, plane, plane + 1);\n}\n\n" + HB
REPL["vec_inl"] = [(HB, HELPV), (CALL, "OnPlaneV(v[0], &normal, &plane->m_point)")]
HELPP = "inline bool OnPlane(const Vec3f *point, const Vec3f *normal, const UnkPlane_80023AA0 *pl) {\n    return fn_8002483C(point, normal, &pl->m_point, &pl->m_normal);\n}\n\n" + HB
REPL["sub_inl"] = [(ST, NEW), ("/* A plane touched before", PRE), (HB, HELPP), (CALL, "OnPlane(v[0], &normal, &plane->m_plane)")] + [("plane->m_point", "plane->m_plane.m_point")] * 9 + [("plane->m_normal", "plane->m_plane.m_normal")] * 9
SRC2 = open("src/Game/UnkSphereTriangle_8002483C.cpp").read().replace("\r\n", "\n")
FIRST2 = "    if (0.001f + radius < projection) {"
REPL["help_first"] = [(HB, HELP), (FIRST2, "    if (Beyond(projection, radius)) {")]
def help_rest(src):
    out = [(HB, HELP)]
    for m in _re.finditer(r"( *)if \(0\.001f \+ radius < ([^{]*)\) \{", src):
        if m.group(0).strip() == FIRST2.strip():
            continue
        ind, expr = m.group(1), m.group(2)
        if "SegmentDistanceSq" in expr:
            out.append((m.group(0), "%sfloat seg = %s;\n%sif (Beyond(seg, radius)) {" % (ind, expr, ind)))
        else:
            out.append((m.group(0), "%sif (Beyond(%s, radius)) {" % (ind, expr)))
    return out
REPL["help_rest"] = help_rest(SRC2)
REPL["first_neg"] = [(FIRST2, "    if (!(projection <= 0.001f + radius)) {")]
