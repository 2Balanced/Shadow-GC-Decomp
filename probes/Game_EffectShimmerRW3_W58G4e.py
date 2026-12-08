"""Wave 58 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) on the macro source (RenderWare's render
states as macros; @N gaps parse +1, optimizer +3, conversions +2, after -5): wave 57's register
shapes (counters declared at the top and shared by both cases, alpha as int, the raster through an
inline) measured again for rows and @N."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
TOP = "    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {\n"
QUAD = "    for (int i = 0; i < 4; i++) {\n"
AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
ALI = "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
RA = "    RwRaster *raster = ManagerFields(dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n"
RINL2 = ("/* The manager's raster copy. */\n"
         "static inline RwRaster *ManagerRaster(EffectManagerRW3 *manager) {\n"
         "    return reinterpret_cast<UnkManagerRW3Fields_804329C4 *>(manager)->m_raster;\n"
         "}\n\n")
HEAD = "#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {"


def top_vars(d, names=("row", "col", "i", "count", "vertex")):
    for v in ("row", "col", "i"):
        if v in names:
            d = d.replace("for (int %s = 0;" % v, "for (%s = 0;" % v)
    if "count" in names:
        d = d.replace("int count = m_counts[0] + 1;", "count = m_counts[0] + 1;")
    if "vertex" in names:
        d = d.replace("int vertex = row *", "vertex = row *")
    d = d.replace("    for (i = 0; i < 4; i++) {\n", QUAD)
    return d.replace(TOP, "".join("    int %s;\n" % n for n in names) + TOP, 1)


def R(d, pre=""):
    out = [(DRAW, d)]
    if pre:
        out.append((HEAD, pre + HEAD))
    return out


T = top_vars(DRAW)
REPL = {
    "base": R(DRAW + " "),
    "top": R(T),
    "top_ai": R(T.replace(AL, ALI)),
    "top_ai_rinl": R(T.replace(AL, ALI).replace(RA, "    RwRaster *raster = ManagerRaster(dynamic_cast<EffectManagerRW3 *>(m_manager));\n"), RINL2),
    "ai": R(DRAW.replace(AL, ALI)),
}
for n in ("row", "col", "i", "count", "vertex"):
    REPL["top_" + n] = R(top_vars(DRAW, (n,)))
