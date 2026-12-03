"""Wave 50 (agent L4), second table: colsim on the traced graph says one coalesced copy fewer at
the node (v41: rit.m_node loaded, copied to node and to r4) or at the found loop's first result
(v110), plus j declared ahead of moved, gives retail's registers."""
SCORE = ["fn_800C6C80"]
MV = "            bool moved = false;\n"
J = "            int j = i;\n"
ND = "                        CollisionResult *node = rit.m_node;\n                        boost::shared_ptr<CharaColliBase> known = fn_800587A0(node).lock();\n"
TOPW = "            boost::weak_ptr<CharaColliBase> colliderRef = *it;\n"
JV = {
    "j0": [],
    "jmv": [(MV, "            int j;\n            bool moved = false;\n"), (J, "            j = i;\n")],
    "jtop": [("        s32 kind = i;\n", "        s32 kind = i;\n        int j;\n"), (J, "            j = i;\n")],
    "jref": [(TOPW, "            int j;\n" + TOPW), (J, "            j = i;\n")],
    "mvlate": [(MV, ""), (J, "            int j = i;\n            bool moved = false;\n")],
}
NV = {
    "n0": [],
    "ndecl": [(ND, "                        CollisionResult *node;\n                        node = rit.m_node;\n                        boost::shared_ptr<CharaColliBase> known = fn_800587A0(node).lock();\n")],
    "nassign": [(ND, "                        CollisionResult *node;\n                        boost::shared_ptr<CharaColliBase> known = fn_800587A0(node = rit.m_node).lock();\n")],
    "nweak": [(ND, "                        CollisionResult *node = rit.m_node;\n                        boost::weak_ptr<CharaColliBase> knownRef = fn_800587A0(node);\n                        boost::shared_ptr<CharaColliBase> known = knownRef.lock();\n")],
    "nctor": [(ND, "                        CollisionResult *node = rit.m_node;\n                        boost::shared_ptr<CharaColliBase> known(fn_800587A0(node));\n")],
    "nconst": [(ND, "                        CollisionResult *const node = rit.m_node;\n                        boost::shared_ptr<CharaColliBase> known = fn_800587A0(node).lock();\n")],
}
REPL = {}
for a, ra in JV.items():
    for b, rb in NV.items():
        REPL[a + "+" + b] = ra + rb
