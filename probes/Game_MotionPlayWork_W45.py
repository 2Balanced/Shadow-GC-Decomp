"""Wave 45 (t1): fn_8041CFB0 (3 rows: retail colours the scaled index after the base)."""
B = """        weightScale = &model->m_weightScales[index];
        weightScale->m_newScale = scale;
        weightScale->m_newOffset = offset;
        weightScale->m_pending = 1;
"""
ALTS = {
    "addr": (B, ["""        model->m_weightScales[index].m_newScale = scale;
        model->m_weightScales[index].m_newOffset = offset;
        model->m_weightScales[index].m_pending = 1;
""", """        weightScale = model->m_weightScales + index;
        weightScale->m_newScale = scale;
        weightScale->m_newOffset = offset;
        weightScale->m_pending = 1;
""", """        weightScale = &model->m_weightScales[index];
        weightScale->m_pending = 1;
        weightScale->m_newScale = scale;
        weightScale->m_newOffset = offset;
""", """        weightScale = &model->m_weightScales[index];
        weightScale->m_newOffset = offset;
        weightScale->m_newScale = scale;
        weightScale->m_pending = 1;
""", """        MotionWeightScale &ws = model->m_weightScales[index];
        ws.m_newScale = scale;
        ws.m_newOffset = offset;
        ws.m_pending = 1;
"""]),
}
