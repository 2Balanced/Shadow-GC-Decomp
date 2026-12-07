"""Wave 54 (agent G4): fn_80024AC8: the first result position as a temporary without an
out-of-line constructor."""
SCORE = ["fn_80024AC8"]
CT = """    UnkResultIter_8001EDFC(CollisionResult *node) {
        fn_8001EDFC(this, node);
    }
"""
FOR = "for (it = ResultIter(fn_8001EE04(results));"
BEGIN = """
/* Room for a position that fn_8001EDFC constructs. */
struct UnkResultIterStorage_8001EDFC {
    CollisionResult *m_node;
};

/* The position of node (fn_8001EDFC constructs it in place). */
inline ResultIter ResultAt(CollisionResult *node) {
    UnkResultIterStorage_8001EDFC at;
    fn_8001EDFC(reinterpret_cast<ResultIter *>(&at), node);
    return reinterpret_cast<ResultIter &>(at);
}
"""
TD = "typedef UnkResultIter_8001EDFC ResultIter;\n"
REPL = {"cur": [],
        "begin": [(CT, ""), (TD, TD + BEGIN), (FOR, "for (it = ResultAt(fn_8001EE04(results));")],
        "ctinl": [(CT, "    inline UnkResultIter_8001EDFC(CollisionResult *node) {\n        fn_8001EDFC(this, node);\n    }\n")],
}
