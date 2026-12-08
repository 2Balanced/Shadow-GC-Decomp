"""Wave 59 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) from the wave 59 source (the raster
through the ManagerRaster helper defined at the top of the file, alpha an int: 152 rows, 10 blind).

Rows and @N signatures (retail number: ours minus retail, from that number on) as measured:
  w59 source           152  10 blind  914  195:-25 879:-23 939:-28
  w58                  170  10 blind  914  195:-28 879:-26 939:-31   (the wave 58 source)
  w58_alint            247  10 blind  914  195:-28 879:-26 939:-31   (int alpha alone)
  u8_alpha             233  10 blind  914  195:-25 879:-23 939:-28   (helper, alpha u8)
  helper_before_draw   152  10 blind  914  195:-28 540:-25 879:-23 939:-28
  dao                  141  12 blind  914  195:-25 871:-22 879:-20 939:-25
  dao_mulmul/addadd/negd 157 11 blind 915  as dao                    (dead ops on distance)
  dao_phase_d          157  11 blind  915  195:-25 871:-21 879:-19 939:-24
  u_in_place           161  15 blind  914  195:-25 871:-17 879:-15 939:-20
  u_in_place_vfirst    171  15 blind  914  as u_in_place
  u_in_place_vff       171  15 blind  914  as u_in_place
dao (opt_dead_assignments off for Draw) puts 3 names into Draw's own parse gap, whose count is
retail's (117), so it is not applied; the dead operations on distance after the loop are one
instruction more (the multiply is not deleted) and do not keep distance's node.
"""

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]

HELP = ("static inline RwRaster *ManagerRaster(EffectManagerRW3 *manager) {\n"
        "    return reinterpret_cast<UnkManagerRW3Fields_804329C4 *>(manager)->m_raster;\n"
        "}\n")
RAI = "    RwRaster *raster = ManagerRaster(dynamic_cast<EffectManagerRW3 *>(m_manager));\n"
RA = "    RwRaster *raster = ManagerFields(dynamic_cast<EffectManagerRW3 *>(m_manager))->m_raster;\n"
ALI = "    int alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
AL = "    u8 alpha = reinterpret_cast<const u8 *>(m_desc)[0x30];\n"
DRAWANCH = "#pragma pool_data on\nvoid EffectShimmerRW3::vf_0x10() {"
DAO = [(DRAWANCH, "#pragma opt_dead_assignments off\n" + DRAWANCH)]
ENDED = "        if (ended) {\n"
DECL = "colouring (case 0 keeps uEnd/vEnd of its own: shared, they add a name). */\n"
UIN = [("    float px;\n    float uRange;\n", "    float px;\n"), ("    uRange = u[1] - u[0];\n", ""),
       ("m_vertices[vertex].u = uRange * ", "m_vertices[vertex].u = (u[1] - u[0]) * "),
       ("m_vertices[vertex].u = uRange * ", "m_vertices[vertex].u = (u[1] - u[0]) * "),
       ("m_quad[q].u = uRange * ", "m_quad[q].u = (u[1] - u[0]) * ")]

REPL = {
    "w58": [(HELP, ""), (RAI, RA), (ALI, AL)],
    "w58_alint": [(HELP, ""), (RAI, RA)],
    "u8_alpha": [(ALI, AL)],
    "helper_before_draw": [(HELP, ""), (DRAWANCH, HELP + "\n" + DRAWANCH)],
    "dao": DAO,
    "dao_mulmul": DAO + [(ENDED, "        distance *= distance;\n" + ENDED)],
    "dao_addadd": DAO + [(ENDED, "        distance += distance;\n" + ENDED)],
    "dao_negd": DAO + [(ENDED, "        distance = -distance;\n" + ENDED)],
    "dao_phase_d": DAO + [(ENDED, "        phase = distance * distance;\n" + ENDED)],
    "u_in_place": UIN,
    "u_in_place_vfirst": UIN + [("    float screenHeight;\n    float vRange;\n", "    float screenHeight;\n"),
                                (DECL, DECL + "    float vRange;\n")],
    "u_in_place_vff": UIN + [("    float screenHeight;\n    float vRange;\n", "    float screenHeight;\n"),
                             ("    int vertex;\n    float px;\n", "    int vertex;\n    float vRange;\n    float px;\n")],
}
