"""Wave 57 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) on the later-webs source (W57G4b
'top_rcicv': row, col, i, count, vertex declared at the top and shared by both cases, 207 rows).
colsim on its graph: every saved GPR is retail's when alpha keeps a declared node numbered below
`index` (declared after it; ours is propagated into the load's temporary) and the raster is
numbered above case 1's hoisted parity (an inline's or optimizer's number, not a declared local).
Variants for both."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]
SW = "    switch (*static_cast<const s32 *>(m_params)) {\n"
TOP = "    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {\n"
QUAD = "    for (int i = 0; i < 4; i++) {\n"
HEAD = "#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {"
AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
RA = "    RwRaster *raster = ManagerFields(dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n"


def top_rcicv(d):
    for v in ("row", "col", "i"):
        d = d.replace("for (int %s = 0;" % v, "for (%s = 0;" % v)
    d = d.replace("int count = m_counts[0] + 1;", "count = m_counts[0] + 1;")
    d = d.replace("int vertex = row *", "vertex = row *")
    d = d.replace("    for (i = 0; i < 4; i++) {\n", QUAD)
    return d.replace(TOP, "    int row;\n    int col;\n    int i;\n    int count;\n    int vertex;\n" + TOP, 1)


BASE = top_rcicv(DRAW)


def mk(*reps, pre=""):
    d = BASE
    for o, n in reps:
        assert o in d, o
        d = d.replace(o, n)
    out = [(DRAW, d)]
    if pre:
        out.append(("#pragma pool_data on\n" + DRAW[:40], pre + "#pragma pool_data on\n" + DRAW[:40]))
    return out


RINL = ("/* The manager's raster copy (an inline so the value keeps the inline's number). */\n"
        "static inline RwRaster *ShimmerRaster(EffectManager *manager) {\n"
        "    return ManagerFields(dynamic_cast<EffectManagerRW3 *>(manager))->m_raster;\n"
        "}\n\n")

REPL = {
    "top": mk(),
    "al_int": mk((AL, "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")),
    "al_split": mk((AL, "    u8 alpha;\n    alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")),
    "al_ptr": mk((AL, "    const u8 *desc = reinterpret_cast<const u8 *>(m_desc);\n    u8 alpha = desc[0x30];\n")),
    "al_u32": mk((AL, "    u32 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")),
    "ra_inl": mk((RA, "    RwRaster *raster = ShimmerRaster(m_manager);\n"), pre=RINL),
    "ra_mgr": mk((RA, "    EffectManagerRW3 *manager = dynamic_cast<EffectManagerRW3 *>(m_manager);\n"
                      "    RwRaster *raster = ManagerFields(manager)->m_raster;\n")),
}
REPL["prop_off"] = mk(pre="#pragma opt_propagation off\n")
REPL["prop_off_ra"] = mk((RA, "    RwRaster *raster = ShimmerRaster(m_manager);\n"), pre=RINL + "#pragma opt_propagation off\n")
REPL["dead_off"] = mk(pre="#pragma opt_dead_assignments off\n")
REPL["lt_off"] = mk(pre="#pragma opt_lifetimes off\n")

ALI = (AL, "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n")
RINL2 = ("/* The manager's raster copy. */\n"
         "static inline RwRaster *ManagerRaster(EffectManagerRW3 *manager) {\n"
         "    return reinterpret_cast<UnkManagerRW3Fields_804329C4 *>(manager)->m_raster;\n"
         "}\n\n")
REPL["ai_rinl2"] = mk(ALI, (RA, "    RwRaster *raster = ManagerRaster(dynamic_cast<EffectManagerRW3 *>(m_manager));\n"), pre=RINL2)
REPL["ai_rsplit"] = mk(ALI, (RA, "    RwRaster *raster;\n    raster = ManagerFields(dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n"))
REPL["ai_rvoid"] = mk(ALI, (RA, "    RwRaster *raster = (RwRaster *)(void *)ManagerFields(dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n"))
