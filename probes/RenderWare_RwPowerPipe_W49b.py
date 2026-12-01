"""Wave 49 (r1): fn_8049B350's output walk, node address spellings (ioff first in retail's add)."""
SCORE = ["fn_8049B350"]
N = "((RwDlPipelineNode *)((RwUInt8 *)pipeline->nodes + ioff))"
F = {"n4": "((RwDlPipelineNode *)((RwUInt32)pipeline->nodes + ioff))",
     "n5": "((RwDlPipelineNode *)(ioff + (RwUInt32)pipeline->nodes))",
     "n6": "((RwDlPipelineNode *)((RwUInt8 *)ioff + (RwUInt32)pipeline->nodes))",
     "n7": "((RwDlPipelineNode *)&((RwUInt8 *)ioff)[(RwUInt32)pipeline->nodes])"}
REPL = {k: [(N, v)] * 4 for k, v in F.items()}
