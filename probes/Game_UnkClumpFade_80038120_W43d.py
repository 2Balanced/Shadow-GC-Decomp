"""Wave 43: fn_80038D24 (retail: id r4, node frame r5, offset r6 in the inlined loop)."""
SCORE = ["fn_80038D24"]
D24 = """extern "C" RwFrame *fn_80038D24(RpClump *clump, s32 id) {
    UnkNodeSearch_80038D24 search;
    RwFrame *root = fn_804872D8(clump->frame);
    search.m_id = id;
    search.m_frame = 0;
    FindNodeFrame(root, &search);
    return search.m_frame;
}
"""
REPL = {
    "base": [],
    "agg": [(D24, D24.replace("    UnkNodeSearch_80038D24 search;\n    RwFrame *root = fn_804872D8(clump->frame);\n    search.m_id = id;\n    search.m_frame = 0;\n",
                               "    RwFrame *root = fn_804872D8(clump->frame);\n    UnkNodeSearch_80038D24 search = {id, 0};\n"))],
    "root_first": [(D24, D24.replace("    UnkNodeSearch_80038D24 search;\n    RwFrame *root = fn_804872D8(clump->frame);\n",
                                      "    RwFrame *root = fn_804872D8(clump->frame);\n    UnkNodeSearch_80038D24 search;\n"))],
    "ptr": [(D24, D24.replace("    FindNodeFrame(root, &search);\n", "    UnkNodeSearch_80038D24 *p = &search;\n    FindNodeFrame(root, p);\n"))],
    "ret_frame": [(D24, D24.replace("    FindNodeFrame(root, &search);\n", "    root = FindNodeFrame(root, &search);\n"))],
    "prop": [(D24, "#pragma push\n#pragma opt_propagation off\n" + D24 + "#pragma pop\n")],
    "licm": [(D24, "#pragma push\n#pragma opt_loop_invariants off\n" + D24 + "#pragma pop\n")],
    "sr": [(D24, "#pragma push\n#pragma opt_strength_reduction off\n" + D24 + "#pragma pop\n")],
}
