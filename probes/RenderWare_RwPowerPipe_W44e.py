"""Wave 44 (w5): fn_8049B674 (RxPipelineExecute): the context's address formed behind the heap
reset, in retail's store order, and the node's zero result stored itself; declaration orders."""
import itertools
SCORE = ["fn_8049B674"]
OLD = """    RwDlExecution *exec;
    void **params;
    exec = &sExecution;
    params = &exec->dataParam;
    if (heapReset && *(RwInt32 *)((u8 *)lbl_805F169C + 0x18) != 0) fn_8049ECFC(lbl_805F169C);
    exec->result = 1;
    exec->pipeline = pipeline;
    exec->dataParam = data;
    exec->heap = lbl_805F169C;
    pipeline->embeddedPacketState = 0;
    if (((RwDlNodeBody)pipeline->nodes->nodeDef->nodeMethods[0])(pipeline->nodes, params) == NULL) {
        exec->result = 0;
    }
"""
RESET = "    if (heapReset && *(RwInt32 *)((u8 *)lbl_805F169C + 0x18) != 0) fn_8049ECFC(lbl_805F169C);\n"
SET = {"a": "    exec = &sExecution;\n    exec->result = 1;\n    params = &exec->dataParam;\n    exec->pipeline = pipeline;\n    exec->dataParam = data;\n    exec->heap = lbl_805F169C;\n",
       "b": "    exec = &sExecution;\n    params = &exec->dataParam;\n    exec->result = 1;\n    exec->pipeline = pipeline;\n    exec->dataParam = data;\n    exec->heap = lbl_805F169C;\n",
       "c": "    exec = &sExecution;\n    exec->result = 1;\n    params = &exec->dataParam;\n    exec->pipeline = pipeline;\n    *params = data;\n    exec->heap = lbl_805F169C;\n",
       "d": "    sExecution.result = 1;\n    exec = &sExecution;\n    params = &exec->dataParam;\n    exec->pipeline = pipeline;\n    exec->dataParam = data;\n    exec->heap = lbl_805F169C;\n"}
CALL = {"0": "    if (((RwDlNodeBody)pipeline->nodes->nodeDef->nodeMethods[0])(pipeline->nodes, params) == NULL) {\n        exec->result = 0;\n    }\n",
        "r": "    ret = ((RwDlNodeBody)pipeline->nodes->nodeDef->nodeMethods[0])(pipeline->nodes, params);\n    if (ret == NULL) {\n        exec->result = (RwBool)ret;\n    }\n",
        "n": "    if (!((RwDlNodeBody)pipeline->nodes->nodeDef->nodeMethods[0])(pipeline->nodes, params)) {\n        exec->result = 0;\n    }\n",
        "f": "    if (((RwDlNodeBody)pipeline->nodes->nodeDef->nodeMethods[0])(pipeline->nodes, params) == NULL) {\n        exec->result = FALSE;\n    }\n"}
D = {"e": "    RwDlExecution *exec;\n", "p": "    void **params;\n", "r": "    void *ret;\n"}
REPL = {}
for dk in ("ep", "pe"):
    for sk, sv in SET.items():
        for ck, cv in CALL.items():
            decl = "".join(D[c] for c in dk) + (D["r"] if ck == "r" else "")
            REPL["%s_%s_%s" % (dk, sk, ck)] = [(OLD, decl + RESET + sv + "    pipeline->embeddedPacketState = 0;\n" + cv)]
