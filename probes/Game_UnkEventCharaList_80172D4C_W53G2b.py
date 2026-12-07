"""Wave 53 (G2): Find's GetPart row, on the CopyCharaName source."""
SCORE = ["Find__26UnkEventCharaList_80172D4CFPCc"]
GP = "    model->m_part = GetPart(copy);\n"
GC = "    model->m_chara = GetEventChara(copy);\n"
REPL = {
    "base": [],
    "lhs_part": [(GP, "    m_models[free].m_part = GetPart(copy);\n")],
    "lhs_both": [(GP, "    m_models[free].m_part = GetPart(copy);\n"), (GC, "    m_models[free].m_chara = GetEventChara(copy);\n")],
    "lhs_chara": [(GC, "    m_models[free].m_chara = GetEventChara(copy);\n")],
    "lhs_name": [("    strcpy(model->m_name, copy);\n", "    strcpy(m_models[free].m_name, copy);\n")],
}
