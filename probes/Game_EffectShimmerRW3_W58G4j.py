"""Wave 58 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) on the W58G4i 'ct1_u_v' shape (retail's @N
count in the parse and optimizer gaps, 170 rows): the GPRs. Retail colours camera r31, the point
index r30, alpha r29, this r28, raster r27; this shape gives raster r30, index r29, alpha r27 (alpha
is propagated into its load's temporary, case 1's column into the if/else's). Declaration forms
only (no new names): alpha as int, raster / alpha / index declared C style at the top in several
places, the raster's manager fields as a local of their own."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
_i = {"__file__": os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W58G4i.py")}
exec(open(os.path.join(os.path.dirname(__file__), "Game_EffectShimmerRW3_W58G4i.py")).read(), _i)
DRAW = _i["DRAW"]
SCORE = _i["SCORE"]
CU = _i["ctop"](["uRange", "screenWidth", "screenHeight", "vRange", "nearZ", "scale", "z", "twoPi",
                 "limit", "distance", "freq", "phase", "uEnd", "vEnd", "farPlane", "nearPlane"])

AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
RA = "    RwRaster *raster = ManagerFields(dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n"
IX = "    int index;\n    int q = 0;\n"
INTS = "    int row;\n    int col;\n    int i;\n    int count;\n    int vertex;\n"
assert AL in CU and RA in CU and IX in CU and INTS in CU


def top(d, decl, where):
    """Insert `decl` among the top ints: 0 = before row, 5 = after vertex, 'f' = after the floats."""
    if where == "f":
        k = d.index("    if (!(m_flags & 1)")
        return d[:k] + decl + d[k:]
    lines = INTS.splitlines(True)
    return d.replace(INTS, "".join(lines[:where]) + decl + "".join(lines[where:]), 1)


def a_int(d):
    return d.replace(AL, AL.replace("u8 alpha", "int alpha"), 1)


def a_top(d, where, t="u8"):
    d = d.replace(AL, "    alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n", 1)
    return top(d, "    %s alpha;\n" % t, where)


def r_top(d, where):
    d = d.replace(RA, RA.replace("    RwRaster *raster = ", "    raster = "), 1)
    return top(d, "    RwRaster *raster;\n", where)


def i_top(d, where):
    d = d.replace(IX, "    int q = 0;\n", 1)
    return top(d, "    int index;\n", where)


R_FIELDS = ("    UnkManagerRW3Fields_804329C4 *fields = ManagerFields(dynamic_cast<EffectManagerRW3 *>(m_manager));\n"
            "    RwRaster *raster = fields->m_raster;\n")

REPL = {"cu": [(DRAW, CU)]}
REPL["a_int"] = [(DRAW, a_int(CU))]
for w in (0, 5, "f"):
    REPL["a_top%s" % w] = [(DRAW, a_top(CU, w))]
    REPL["ai_top%s" % w] = [(DRAW, a_top(CU, w, "int"))]
    REPL["r_top%s" % w] = [(DRAW, r_top(CU, w))]
    REPL["i_top%s" % w] = [(DRAW, i_top(CU, w))]
    REPL["ai_r_top%s" % w] = [(DRAW, r_top(a_top(CU, w, "int"), w))]
REPL["r_fields"] = [(DRAW, CU.replace(RA, R_FIELDS, 1))]
REPL["r_fields_ai"] = [(DRAW, a_int(CU.replace(RA, R_FIELDS, 1)))]
