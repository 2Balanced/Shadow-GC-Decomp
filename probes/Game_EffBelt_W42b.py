"""Wave 42: EffBelt::Impl::Update - count declared in a nested block gives retail's registers."""
import importlib.util, os
spec = importlib.util.spec_from_file_location("w42", os.path.join("probes", "Game_EffBelt_W42.py"))
w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
SCORE = w.SCORE
OLD, L1, L2, HEAD, P0 = w.OLD, w.L1, w.L2, w.HEAD, w.P0
REPL = {
 "blk_cnt": [(OLD, "    {\n" + HEAD + P0 + "    int i;\n" + L1 + "    int fade = 0;\n" + L2 + "    }\n    return true;\n}\n")],
 "blk_cnt_nofinal": [(OLD, "    {\n" + HEAD + P0 + "    int i;\n" + L1 + "    int fade = 0;\n" + L2 + "    return true;\n    }\n}\n")],
 "if_blk_cnt_ret": [(OLD, "    if (m_ring.m_count == 0) {\n        return true;\n    }\n    {\n    s32 count = m_ring.m_count;\n" + P0 + "    int i;\n" + L1 + "    int fade = 0;\n" + L2 + "    }\n    return true;\n}\n")],
 "if_ne_cnt_in_ret_in": [(OLD, "    if (m_ring.m_count != 0) {\n    s32 count = m_ring.m_count;\n" + P0 + "    int i;\n" + L1 + "    int fade = 0;\n" + L2 + "    return true;\n    }\n    return true;\n}\n")],
 "if_eq_ret_then_blk": [(OLD, "    if (m_ring.m_count == 0) {\n        return true;\n    }\n    s32 count = m_ring.m_count;\n" + P0 + "    int i;\n" + L1 + "    int fade = 0;\n" + L2 + "    return true;\n}\n")],
}
