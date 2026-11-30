"""Wave 44 (g5): StageRouteDisplay's constructor, the cursor position's stack slot. The frame is
sorted by size and, inside one size, by kind: the function's named locals highest, then its
expression temporaries, then the locals of expanded inline functions (docs/research-notes.md,
"How GC/2.7 colours saved registers"). Retail's position sits below the render temporary, so it
is tried here as an inline function's local."""
SCORE = ["__ct__17StageRouteDisplayFi"]
H = "StageRouteDisplay::StageRouteDisplay(int stageId) : StageBase::Base(0), m_project(0) {"
P = ("            UnkCsdPosition_8036AE98 position = fn_8036AE98(node.Get());\n"
     "            fn_8036AE70(cursor.Get(), &position);\n")
REPL = {
    "inl_written_out": [
        (H, "inline void CopyPosition(const RCPtr<CNode> &to, const RCPtr<CNode> &from) {\n"
            "    UnkCsdPosition_8036AE98 position =\n"
            "        fn_8036AE98(from.m_object != 0 ? from.m_object->m_object : 0);\n"
            "    fn_8036AE70(to.m_object != 0 ? to.m_object->m_object : 0, &position);\n}\n\n" + H),
        (P, "            CopyPosition(cursor, node);\n")],
    "inl_from_local": [
        (H, "inline void CopyPosition(const RCPtr<CNode> &to, CNode *from) {\n"
            "    UnkCsdPosition_8036AE98 position = fn_8036AE98(from);\n"
            "    fn_8036AE70(to.m_object != 0 ? to.m_object->m_object : 0, &position);\n}\n\n" + H),
        (P, "            CNode *from = node.Get();\n            CopyPosition(cursor, from);\n")],
    "inl_both_local": [
        (H, "inline void CopyPosition(CNode *to, CNode *from) {\n"
            "    UnkCsdPosition_8036AE98 position = fn_8036AE98(from);\n"
            "    fn_8036AE70(to, &position);\n}\n\n" + H),
        (P, "            CNode *from = node.Get();\n            CNode *to = cursor.Get();\n            CopyPosition(to, from);\n")],
    "inl_get_pos": [
        (H, "inline void SetPosition(const RCPtr<CNode> &to, UnkCsdPosition_8036AE98 position) {\n"
            "    fn_8036AE70(to.m_object != 0 ? to.m_object->m_object : 0, &position);\n}\n\n" + H),
        (P, "            SetPosition(cursor, fn_8036AE98(node.Get()));\n")],
}
