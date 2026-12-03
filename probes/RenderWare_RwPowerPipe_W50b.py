"""Wave 50 (R1): fn_8049B350 with propagation on (li/li offsets) and ways to keep the index copy."""
SCORE = ["fn_8049B350"]
P = ("#pragma opt_propagation off\nRwDlPipelineNode *fn_8049B350(", "RwDlPipelineNode *fn_8049B350(")
IDX = "        diff = node - pipeline->nodes;\n        index = diff;\n"
REPL = {
 "on": [P],
 "on_cast": [P, (IDX, "        index = (RwUInt32)(node - pipeline->nodes);\n")],
 "on_vol": [P, (IDX, "        diff = node - pipeline->nodes;\n        index = (RwUInt32)diff;\n")],
 "on_cse": [P, ("#pragma opt_propagation reset\n", "#pragma opt_common_subs reset\n"), ("RwDlPipelineNode *fn_8049B350(RwDlPipelineNode *node, RwDlPipeline *pipeline) {", "#pragma opt_common_subs off\nRwDlPipelineNode *fn_8049B350(RwDlPipelineNode *node, RwDlPipeline *pipeline) {")],
 "on_lt": [P, ("#pragma opt_propagation reset\n", "#pragma opt_lifetimes reset\n"), ("RwDlPipelineNode *fn_8049B350(RwDlPipelineNode *node, RwDlPipeline *pipeline) {", "#pragma opt_lifetimes off\nRwDlPipelineNode *fn_8049B350(RwDlPipelineNode *node, RwDlPipeline *pipeline) {")],
 "on_da": [P, ("#pragma opt_propagation reset\n", "#pragma opt_dead_assignments reset\n"), ("RwDlPipelineNode *fn_8049B350(RwDlPipelineNode *node, RwDlPipeline *pipeline) {", "#pragma opt_dead_assignments off\nRwDlPipelineNode *fn_8049B350(RwDlPipelineNode *node, RwDlPipeline *pipeline) {")],
}
