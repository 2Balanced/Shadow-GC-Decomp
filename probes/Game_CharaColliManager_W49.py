"""Wave 49 (agent g2): fn_800C6C80. A colouring simulator on the traced graph says `found` must be
numbered above the collider (a cleanup statement's value), and then `moved` one use cheaper or
`kind` one dearer."""
SCORE = ["fn_800C6C80"]
TOP = "    UnkResultIter_8001EDFC rnext;\n    for (int i = 0; i < manager->m_count; i++) {\n"
FD = "                    bool found = false;\n"
CL = "            CharaColliBase *collider = colliderRef.lock().get();\n"
OT = "                    CharaColliBase *other = otherRef.lock().get();\n"
REPL = {
    "base": [],
    "found_top": [(TOP, "    UnkResultIter_8001EDFC rnext;\n    bool found;\n    for (int i = 0; i < manager->m_count; i++) {\n"), (FD, "                    found = false;\n")],
    "found_first": [("    ColliList::iterator it;\n", "    bool found;\n    ColliList::iterator it;\n", ), (FD, "                    found = false;\n")],
    "coll_decl": [(CL, "            CharaColliBase *collider;\n            collider = colliderRef.lock().get();\n")],
    "other_decl": [(OT, "                    CharaColliBase *other;\n                    other = otherRef.lock().get();\n")],
    "both_decl": [(CL, "            CharaColliBase *collider;\n            collider = colliderRef.lock().get();\n"), (OT, "                    CharaColliBase *other;\n                    other = otherRef.lock().get();\n")],
    "found_top_both": [(TOP, "    UnkResultIter_8001EDFC rnext;\n    bool found;\n    for (int i = 0; i < manager->m_count; i++) {\n"), (FD, "                    found = false;\n"), (CL, "            CharaColliBase *collider;\n            collider = colliderRef.lock().get();\n"), (OT, "                    CharaColliBase *other;\n                    other = otherRef.lock().get();\n")],
    "found_int": [(FD, "                    int found = 0;\n")],
    "found_u8": [(FD, "                    u8 found = 0;\n")],
}
