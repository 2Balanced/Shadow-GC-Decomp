"""Wave 43: the three contact loops. In fn_8005AFE4 retail gives the object r23 and the node r22 (the
register `kind` had), GC/2.7 the other way round: the node is the value the loop condition loaded
(it.m_node, forwarded into the body), so it is coloured before the named object. A node read
through an inline function is a compiler temporary (coloured apart from named locals, see
SaveRecord), in the condition, in the body or both."""
SCORE = ["fn_8005A9D0", "fn_8005AFE4", "fn_8005B2F0"]
IT = "    UnkColliContactIter_8001EDFC(UnkColliContactNode_800587A0 *node) : m_node(node) {}\n"
IT2 = IT + "    UnkColliContactNode_800587A0 *Node() const {\n        return m_node;\n    }\n"
COND = "it.m_node != fn_8001EDEC(contacts)"
BODY = "            UnkColliContactNode_800587A0 *node = it.m_node;\n"
REPL = {
    "base": [],
    "cond_inl": [(IT, IT2)] + [(COND, "it.Node() != fn_8001EDEC(contacts)")] * 3,
    "body_inl": [(IT, IT2)] + [(BODY, BODY.replace("it.m_node", "it.Node()"))] * 3,
    "both_inl": [(IT, IT2)] + [(COND, "it.Node() != fn_8001EDEC(contacts)")] * 3 + [(BODY, BODY.replace("it.m_node", "it.Node()"))] * 3,
}
