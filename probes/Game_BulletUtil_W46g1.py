"""Wave 46 (g1): fn_8005B2F0. alloctrace: retail's order needs the object above the two hoisted
addresses (a back-end temporary rather than a declared local) and the contacts below the node."""
import importlib.util, os
spec = importlib.util.spec_from_file_location("w41", os.path.join(os.path.dirname(__file__), "Game_BulletUtil_W41.py"))
w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
SCORE = w.SCORE
N = w.N
NOOBJ = [(N, "            UnkColliContactNode_800587A0 *node = it.m_node;\n"),
         ("*fn_8001E9BC(object)", "*fn_8001E9BC(node->m_object)"), ("*fn_800266D4(object)", "*fn_800266D4(node->m_object)")]
REPL = {}
for k in ("ccp_tf_inl", "ccp_tf", "ccp_ft_inl", "prag_inl", "prag_cp_tf_inl"):
    REPL[k + "_noobj"] = w.REPL[k] + NOOBJ
REPL["noobj"] = NOOBJ
REPL["inl_noobj"] = [(w.A, w.INL + w.A), (w.C, w.C2)] + NOOBJ
