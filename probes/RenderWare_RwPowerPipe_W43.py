"""Wave 43 (w5): fn_8049BDF0, the topological sort visit of RxLockedPipeUnlock."""
SCORE = ["fn_8049BDF0"]
INNER_OLD = """            RwDlPipelineNode *node = &sort->pipeline->nodes[i];
            RwUInt32 j;
"""
INNER_NEW = """            RwUInt32 j;
            RwDlPipelineNode *node = &sort->pipeline->nodes[i];
"""
SEC_OLD = """        RwDlPipelineNode *node = &sort->pipeline->nodes[sort->next++];
"""
SEC = {
    "s0": SEC_OLD,
    "s1": """        RwDlPipelineNode *node = &sort->pipeline->nodes[sort->next];
        sort->next++;
""",
    "s2": """        RwUInt32 n = sort->next++;
        RwDlPipelineNode *node = &sort->pipeline->nodes[n];
""",
    "s3": """        RwDlPipelineNode *node = sort->pipeline->nodes + sort->next++;
""",
    "s4": """        RwDlPipelineNode *node;
        sort->next++;
        node = &sort->pipeline->nodes[sort->next - 1];
""",
    "s5": """        RwDlPipelineNode *node;
        RwUInt32 n = sort->next;
        sort->next = n + 1;
        node = &sort->pipeline->nodes[n];
""",
    "s6": """        RwDlPipelineNode *node = &sort->pipeline->nodes[sort->next];
        sort->next = sort->next + 1;
""",
}
REPL = {}
for inner in ("a", "b"):
    for k, v in SEC.items():
        pairs = [(SEC_OLD, v)]
        if inner == "b":
            pairs.append((INNER_OLD, INNER_NEW))
        REPL[inner + k] = pairs
