"""Wave 51 (agent M6): fn_80024AC8 under opt_common_subs off - the loop's node and the normal's
components held in named locals so that the variant does not reload them."""
SCORE = ["fn_80024AC8"]
LOOP = "        for (it = fn_80023AF0(planes); it.m_node != fn_80023AA0(planes).m_node; fn_80023ADC(&it, 0)) {\n            PlaneNode *plane = it.m_node;\n"
LOOPV = "        PlaneNode *plane;\n        for (it = fn_80023AF0(planes); (plane = it.m_node) != fn_80023AA0(planes).m_node; fn_80023ADC(&it, 0)) {\n"
DN = "    float dn = dx * normal.x + dy * normal.y + dz * normal.z;\n"
NN = "    float nn = normal.x * normal.x + normal.y * normal.y + normal.z * normal.z;\n"
NL = "    float nx = normal.x;\n    float ny = normal.y;\n    float nz = normal.z;\n"
REPL = {
    "cur": [],
    "loopvar": [(LOOP, LOOPV)],
    "nlocals": [(DN, NL + "    float dn = dx * nx + dy * ny + dz * nz;\n"), (NN, "    float nn = nx * nx + ny * ny + nz * nz;\n")],
}
REPL["both"] = REPL["loopvar"] + REPL["nlocals"]
